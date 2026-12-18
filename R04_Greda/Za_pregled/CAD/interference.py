"""DC-001 / R04 nominal, translation-only AABB + point-sampling screen.
Run next to check_parts.py: python interference.py [placements.json] [candidate_pairs.csv].
Inputs relative to placements file. Python 3.10+, NumPy, check_parts.py.
All positive-volume AABB intersections and zero-width contacts are grouped
by part filename + relative translation. Sampled candidates use nominal
reconstructions of the R04 layout; not a boolean solid interference proof.
Imported carriage and clamp: conservative catalogue boxes only, manual check.
No moving sweep, thread detail, tolerances, tools, guards, hoses or wiring.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json,csv,sys,math
import numpy as np
from check_parts import Step,refs
EPS=1.e-6

def inside(seg,x,y):
    # +x ray crossings for a closed 2-D contour. Axis lines at r=0 may be omitted.
    out=np.zeros(len(x),bool)
    for (a,b),(u,v) in seg:
        if abs(b-v)>1.e-9:
            out^=((b>y)!=(v>y))&(x<a+(y-b)*((u-a)/(v-b)))
    return out

class Body:
    def __init__(self,p):
        self.path=p;self.name=p.stem
        self.tag=p.stem.split('_')[0]
        self.vendor=p.stem.startswith(('12WN','HK1200'))
        db=Step(p)
        cloud=[db.vp(i) for i,(k,v) in db.db.items() if k=='VERTEX_POINT']
        lines=[]
        if not self.vendor:
            for i,(k,r) in db.db.items():
                if k=='EDGE_CURVE':lines.append(db.edge(i)[2])
            for v in db.extrema.values():cloud.extend(v)
        self.lo=np.min(cloud,axis=0); self.hi=np.max(cloud,axis=0)
        self.mean=(self.lo+self.hi)*.5
        if self.name.startswith('12WN'): # catalogue nominal length
            self.lo[0]=min(self.lo[0],-50-44.7/2);self.hi[0]=max(self.hi[0],-50+44.7/2)
        if self.name.startswith('HK1200'):
            self.lo=np.minimum(self.lo,[-9.5,4,-20]);self.hi=np.maximum(self.hi,[9.5,16.65,30])
        self.profile=[]
        if self.tag in {'01','02','03','05','U01','U03','U04','U05','U06','U08','U10','U11','U12','U13','U14'}:
            self.ax=1 if self.tag=='U03' else 2
            for pts in lines:
                if np.max(abs(pts[:,3-self.ax]-self.mean[3-self.ax]))<EPS and pts[:,0].min()>=self.mean[0]-EPS:
                    xy=pts[:,[0,self.ax]]-[self.mean[0],0.]
                    self.profile.extend(zip(xy,xy[1:]))
            assert self.profile,p
        if self.tag in ('G05','G03','G04','N01','N02','N03','G01','G02'):
            # Extract largest end-face outline. G05 section taken from rail end.
            self.ax={'G05':0,'G02':0,'G01':0,'N02':2,'N03':2}.get(self.tag,1)
            self.faces=[]
            self.holes=set()
            for k,r in db.db.values():
                if k=='CYLINDRICAL_SURFACE':
                    o,x,y,a=db.place(r[1]);rad=float(r[2])
                    if abs(a[1])>.999999:self.holes.add((o[0],o[2],rad))
                if k!='ADVANCED_FACE' or db.db[r[2]][0]!='PLANE':continue
                o,x,y,a=db.place(db.db[r[2]][1][1])
                if a[self.ax]<.999999 or abs(o[self.ax]-self.hi[self.ax])>EPS:continue
                for b in refs(r[1]):
                    if db.db[b][0]!='FACE_OUTER_BOUND' and self.tag!='G01':continue
                    contour=[]
                    for oe in refs(db.db[db.db[b][1][1]][1][1]):
                        e=db.db[oe][1][3];pts=db.edge(e)[2]
                        xy=np.delete(pts,self.ax,axis=1);contour.extend(zip(xy,xy[1:]))
                    self.faces.append(contour)
            assert self.faces,p

    def test(self,p):
        x,y,z=p.T;k=self.tag
        if self.vendor:return None
        if self.profile:
            return inside(self.profile,np.hypot(x-self.mean[0],p[:,3-self.ax]-self.mean[3-self.ax]),p[:,self.ax])
        if k in ('G05','G03','G04','N01','N02','N03','G01','G02'):
            if k in ('N02','N03'):
                q=x*x+(y-54)**2>16**2
            else:
                a,b=np.delete(p,self.ax,axis=1).T
                q=inside(self.faces[0],a,b)
                for face in self.faces[1:]:q^=inside(face,a,b)
            if k=='G05':
                # 4.5 bore, 8 counterbore, 0.5 x 45 deg mouth.
                r=np.where(y<4,2.25,np.maximum(4.,y-4.))
                for u,v in {(u,v) for u,v,w in self.holes}:
                    q&=(x-u)**2+(z-v)**2>r*r
            if k=='G02':
                for v in (-45,-15):
                    for w in (-32,32):q&=(y-v)**2+(z-w)**2>16
            if k in ('G03','G04','N01','N02','N03'):
                for u,v,w in self.holes:q&=(x-u)**2+(z-v)**2>w*w
            return q
        if k=='V':
            m=int(self.name.split('_')[1][1]); r=np.where((y<0) if 'M5x16' in self.name else (y>0),(self.hi[0]-self.lo[0])/2,m/2)
            return x*x+z*z<r*r # conservative full cap, socket not subtracted
        r=np.hypot(x,y)
        if k=='04':
            A=np.degrees(np.arctan2(y,x))%120
            return (r>3.1)&(r<14)&((r<5)|(r>12.5)|(A<15))
        if k=='U02':
            q=np.minimum(r,np.hypot(x,z-80)+(y<0)*100)
            return (q>14.5)&(q<16)
        if k=='U07':
            rib=(np.abs(y)<np.abs(x)*math.tan(math.radians(25)))
            bore=np.select([z<125,z<127,z<170],[18,5,18],default=15)
            return (r<24)&(r>bore)&((z<127)|(z>170)|rib)
        if k=='U09':
            return (np.abs(x)<8.5)&(.5*np.abs(x)+math.sqrt(.75)*np.abs(y)<8.5)&(r>np.where(z<self.lo[2]+2.5,3.5,7))
        return None

def main(src,dst):
    parts={};items=[]
    for fn,id_,off in json.loads(src.read_text(encoding='utf-8-sig')):
        if fn not in parts:parts[fn]=Body(src.parent/fn)
        items.append((fn,id_,np.array(off,float)))
    groups={}
    for u,v in combinations(items,2):
        (a,i,pa),(b,j,pb)=sorted((u,v),key=lambda q:q[:2])
        P,Q=parts[a],parts[b]; t=np.round(pb-pa,7)
        lo=np.maximum(P.lo,Q.lo+t); hi=np.minimum(P.hi,Q.hi+t); dif=hi-lo
        if np.min(dif)<-EPS:continue
        key=a,b,tuple(t)
        if key not in groups:groups[key]=[i,j,lo,hi,0,pa]
        groups[key][4]+=1
    # Repeatable 3-D quasi-random samples in each AABB intersection.
    seed=(np.arange(8192)[:,None]+.5)*np.sqrt([2.,3.,5.])%1.
    counts=Counter(); gcounts=Counter()
    with dst.open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f)
        out.writerow(['deo_A','deo_B','B_minus_A_X_mm','B_minus_A_Y_mm','B_minus_A_Z_mm','broj_parova','primer_A','primer_B','presek_X_mm','presek_Y_mm','presek_Z_mm','nalaz','uzoraka','pogodaka','primer_tacke_X_mm','primer_tacke_Y_mm','primer_tacke_Z_mm','opis_provere_R04'])
        for (a,b,t),(i,j,lo,hi,n,pa) in sorted(groups.items()):
            P,Q=parts[a],parts[b];dif=hi-lo; ntest=nhit=0;example=['']*3
            if np.min(dif)<=EPS:status='CONTACT_BOX'
            elif P.vendor or Q.vendor:status='VENDOR_REVIEW'
            else:
                pts=lo+seed*dif
                x=P.test(pts); y=Q.test(pts-t)
                if x is None or y is None:status='MANUAL_REVIEW'
                else:
                    common=x&y;ntest=len(seed);nhit=int(common.sum())
                    status='SAMPLE_REVIEW' if nhit else 'NO_SAMPLE_HIT'
                    if nhit:example=list(np.round(pts[common][0]+pa,5))
            counts[status]+=n;gcounts[status]+=1
            if status.endswith('REVIEW'):print(P.name,Q.name,tuple(float(v) for v in t),n,status,nhit,'/',ntest)
            comment={'SAMPLE_REVIEW':'Oba aproksimirana tela zauzimaju deo uzorka. Proveriti presek.','VENDOR_REVIEW':'Proveriti kupljeni deo u CAD-u.','MANUAL_REVIEW':'Geometrija nije uzorkovana. Proveriti u CAD-u.','CONTACT_BOX':'Gabariti se dodiruju u jednoj ravni ili na ivici.','NO_SAMPLE_HIT':'U uzorku nema zajedni\u010dkih ta\u010daka. Potrebna je CAD provera.'}[status]
            if status=='VENDOR_REVIEW':
                names=P.name+' '+Q.name
                if 'V_M3' in names:comment='Proveriti raster M3 i dubinu navoja. U R04 je predvi\u0111en zahvat 3 mm.'
                elif 'V_M4' in names:comment='Proveriti visinu glave M4 u upu\u0161tenju i prolaz pokretnog dela iznad nje.'
                elif 'N01' in names:comment='Proveriti zazor ru\u010dice stege i ivice plo\u010de u oba krajnja polo\u017eaja ru\u010dice.'
                elif 'G05' in names:comment='Funkcionalni spoj sa \u0161inom. Potvrditi profil, klizanje i radni zazor.'
            out.writerow([P.name,Q.name,*t,n,i,j,*np.round(np.maximum(dif,0),5),status,ntest,nhit,*example,comment])
    print(f'{len(items)} components, {len(parts)} source models, {len(items)*(len(items)-1)//2} pairs. {sum(counts.values())} candidate pairs in {len(groups)} groups.')
    for k in sorted(counts):print(k,gcounts[k],'groups',counts[k],'pairs')
if __name__=='__main__':
    main(Path(sys.argv[1] if len(sys.argv)>1 else 'placements.json'),Path(sys.argv[2] if len(sys.argv)>2 else 'candidate_pairs.csv'))
