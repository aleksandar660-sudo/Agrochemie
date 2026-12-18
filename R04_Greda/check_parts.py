"""Analytic and topological checks on STEP AP203/AP214 assemblies of DC-001.
Usage: python check_parts.py Parts [Other.stp ...]     Python 3.10+, NumPy
Directories are searched recursively. No output files are written.
Plain analytic solids: incidence, connectivity, edge/face geometry, volume in mm3.
Complex vendor solids (B-splines, pcurves, seam curves): topology and vertex span only.
Local XYZ spans use edge extrema or vertices, not assembly placements or interior extrema.
No substitute for schema validation, CAD import, interference or tolerance checks.
"""
import sys, re, math
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np
EPS=2e-6 # mm
def check(ok,msg):
    if not ok: raise ValueError(msg)
def fields(s):
    items=[]; dep=0; start=0; quoted=False
    for n,ch in enumerate(s):
        if ch=="'":quoted=not quoted
        if not quoted:
            if ch=='(':dep+=1
            elif ch==')':dep-=1
            elif ch==',' and dep==0:
                items.append(s[start:n].strip());start=n+1
    items.append(s[start:].strip())
    return items
def truth(b):
    check(b in ('.T.','.F.'),'Bad boolean '+b)
    return 1 if b=='.T.' else -1
def unit(v):
    n=np.linalg.norm(v)
    check(n>1e-12,'Zero direction')
    return v/n
def refs(s):return re.findall(r'#\d+',s)
def close(a,b):return np.max(np.abs(a-b))<=EPS
gx,gw=np.polynomial.legendre.leggauss(8)
class Step:
    def __init__(self,fn):
        txt=Path(fn).read_text(encoding='latin1')
        check('ISO-10303-21;' in txt and 'END-ISO-10303-21;' in txt and 'DATA;' in txt,'Bad Part 21 envelope')
        self.db={};self.edges={};self.vpts={};self.vecareas={}
        data=txt.split("DATA;",1)[1].split("ENDSEC;",1)[0]
        # Strings can contain semicolons and # signs that are not references.
        rec=re.compile(r"(#\d+)\s*=\s*((?:[^;']|'(?:[^']|'')*')+);")
        ids=set(); last=0; self.tags=Counter()
        for match in rec.finditer(data):
            i,s=match.groups()
            check(not data[last:match.start()].strip(),f'Unexpected text before {i}')
            last=match.end()
            check(i not in self.db,'Duplicate id '+i)
            if '#' in s:ids.update(refs(re.sub(r"'(?:[^']|'')*'",'',s)))
            k,_,value=s.strip().partition('(')
            k=k.strip()
            self.tags[k]+=1
            if k in {'MANIFOLD_SOLID_BREP','CLOSED_SHELL','ADVANCED_FACE','FACE_BOUND','FACE_OUTER_BOUND','EDGE_LOOP','ORIENTED_EDGE','EDGE_CURVE','VERTEX_POINT','VERTEX_LOOP','CARTESIAN_POINT','VECTOR','DIRECTION','AXIS2_PLACEMENT_3D','LINE','CIRCLE','ELLIPSE','PLANE','CYLINDRICAL_SURFACE','CONICAL_SURFACE','TOROIDAL_SURFACE','ITEM_DEFINED_TRANSFORMATION','ADVANCED_BREP_SHAPE_REPRESENTATION'}:
                args=fields(value[:-1])
            else:args=[]
            self.db[i]=(k,args)
        check(not data[last:].strip(),'Unparsed trailing entities')
        check(not ids-set(self.db),f'Broken refs {list(ids-set(self.db))[:5]}')
        self.extrema={}
    def get(self,i,k):
        got,params=self.db[i];check(got==k,f'{i} expected {k}, got {got}')
        return params
    def point(self,i,k='CARTESIAN_POINT'):
        a=self.get(i,k)[1];v=np.array(fields(a[1:-1]),float)
        check(v.shape==(3,) and np.isfinite(v).all(),'Bad coordinates '+i)
        return v
    def direction(self,i):return unit(self.point(i,'DIRECTION'))
    def place(self,i):
        _,o,n,r=self.get(i,'AXIS2_PLACEMENT_3D')
        a=self.direction(n) if n!='$' else np.array([0.,0.,1.])
        x=self.direction(r) if r!='$' else np.eye(3)[np.argmin(abs(a))]
        x=unit(x-a*(x@a))
        return self.point(o),x,np.cross(a,x),a
    def vp(self,i):
        if i not in self.vpts:self.vpts[i]=self.point(self.get(i,'VERTEX_POINT')[1])
        return self.vpts[i]
    def edge(self,i):
        if i in self.edges:return self.edges[i]
        _,s,t,c,d=self.get(i,'EDGE_CURVE'); dr=truth(d)
        p,q=self.vp(s),self.vp(t)
        k,r=self.db[c]
        if k=='LINE':
            o=self.point(r[1]);_,v,n=self.get(r[2],'VECTOR')
            v=self.direction(v)*dr
            check(float(n)>0 and (q-p)@v>EPS and close(np.cross([p-o,q-o],v),0.),f'{i} wrong line endpoint or direction')
            self.vecareas[i]=np.cross(p,q)*0.5
            pts=np.array([p,q])
        elif k in ('CIRCLE','ELLIPSE'):
            o,x,y,a=self.place(r[1]);R=float(r[2]);a=a*dr
            S=R if k=='CIRCLE' else float(r[3])
            x=x*R;y=y*S*dr
            uv=np.array([p-o,q-o])
            check(R>=S>0 and close(uv@a,0.),f'{i} point off arc plane')
            ax=uv@x/R**2;ay=uv@y/S**2
            check(close((np.hypot(ax,ay)-1)*S,0.),f'{i} arc radius mismatch')
            u=x*ax[0]+y*ay[0];w=y*ax[0]-x*ay[0]
            ang=math.atan2(ax[0]*ay[1]-ay[0]*ax[1],ax[0]*ax[1]+ay[0]*ay[1])%math.tau
            if s==t:ang=math.tau
            check(0<ang<=math.tau,f'{i} invalid arc {ang}')
            # Exact axis-aligned extrema for circular arcs between the vertices
            T=np.arctan2(w,u)
            T=np.r_[T,T+math.pi]%math.tau; T=T[T<=ang][:,None]
            self.extrema[i]=o+np.cos(T)*u+np.sin(T)*w
            tt=np.linspace(0,ang,max(6,math.ceil(ang*(600 if k=="ELLIPSE" else 16)))+1)[:,None]
            pts=o+np.cos(tt)*u+np.sin(tt)*w
            check(close(q,pts[-1]),f'{i} arc endpoint')
            self.vecareas[i]=(np.cross(o,q-p)+a*R*S*ang)*0.5
            pts[-1]=q;pts[0]=p
        else:raise ValueError('Unsupported edge '+k)
        self.edges[i]=s,t,pts
        return s,t,pts
    def volume(self,i,surface,P,sense,vecarea=None):
        # Boundary integral on each face for div(X/3)=1. Poles at a cone tip
        # have two limiting longitude values. The angular coordinate is unwrapped.
        k,d=self.db[surface];o,x,y,a=self.place(d[1])
        X,Y,Z=((P-o)@np.stack([x,y,a],axis=1)).T
        rho=np.hypot(X,Y)
        if k=='CONICAL_SURFACE' and np.min(rho)<EPS/4:
            unique=np.r_[True, (rho[:-1]+rho[1:])>EPS/4]
            X,Y,Z,rho=[v[unique] for v in (X,Y,Z,rho)]
            j=int(np.argmax(rho))
            X,Y,Z,rho=[np.r_[v[j:-1],v[:j+1]] for v in (X,Y,Z,rho)]
        def surface_check(err):
            check(close(err,0.),f'{i} edge off {k} {surface}: {max(abs(err)):.9g}mm')
        def orientation(area):
            check(area*sense>1.e-12,f'{i} {k} unexpected face orientation ({area:.8g}, sense {sense})')
        if k=='PLANE':
            surface_check(Z)
            area=(X[:-1]@Y[1:]-Y[:-1]@X[1:])/2
            if vecarea is not None:area=vecarea@a
            orientation(area)
            return area*(o@a)/3
        R=float(d[2])
        check(R>=0,'negative radius')
        if k in ('CONICAL_SURFACE','CYLINDRICAL_SURFACE'):
            slope=math.tan(float(d[3])) if k.startswith('CONICAL') else 0
            surface_check(rho-R-slope*Z)
            v=Z
        elif k=='TOROIDAL_SURFACE':
            minor=float(d[3]);check(0<minor<R,'Bad torus radii')
            surface_check(np.hypot(rho-R,Z)-minor)
            v=np.unwrap(np.arctan2(Z,rho-R))
        else:raise ValueError('Unsupported face '+k)
        u=np.arctan2(Y,X)
        a0=u[:-1].copy();a1=u[1:].copy()
        for j in np.where(rho[:-1]<EPS/4)[0]:a0[j]=a1[j]
        for j in np.where(rho[1:]<EPS/4)[0]:a1[j]=a0[j]
        u=np.unwrap(np.column_stack((a0,a1)).reshape(-1))
        v=np.column_stack((v[:-1],v[1:])).reshape(-1)
        if k=='CONICAL_SURFACE' and np.min(rho)<EPS/4:
            pole=int(np.argmin(rho))
            u[2*pole:]-=u[-1]-u[0]
        check(close(u[-1],u[0]) and close(v[-1],v[0]),f'{i} unresolved periodic boundary')
        dv=np.diff(v)
        orientation((u[:-1]+u[1:])@dv/2)
        uv=(u[:-1,None]+u[1:,None]+np.diff(u)[:,None]*gx)/2
        vv=(v[:-1,None]+v[1:,None]+dv[:,None]*gx)/2
        if k=='CYLINDRICAL_SURFACE' and len(P)>500:
            du=np.diff(u); ids=np.flatnonzero((abs(dv)>1.e-10)&(abs(du)>1.e-10))
            if len(ids):
                blocks=np.split(ids,np.flatnonzero(np.diff(ids)>2)+1)
                for ix in blocks:
                    if len(ix)<4:continue
                    j=np.r_[ix,ix[-1]+1];A=np.column_stack([np.ones(len(j)),np.cos(u[j]),np.sin(u[j])])
                    c=np.linalg.lstsq(A,v[j],rcond=None)[0]
                    if close(A@c,v[j]):
                        # Exact cylindrical height derivative dv/du for the quadrature.
                        vv[ix]=c[0]+c[1]*np.cos(uv[ix])+c[2]*np.sin(uv[ix])
                        # For a cylinder the integrand is independent of height.
                        # Evaluate dV directly by using -height * d(longitude).
                return -du@((vv*R*(R+(o@x)*np.cos(uv)+(o@y)*np.sin(uv)))@gw)/6
        if k=='TOROIDAL_SURFACE':
            r=R+minor*np.cos(vv);z=minor*np.sin(vv)
            rp=-z;zp=r-R
        else:r=R+vv*slope;z=vv;rp=slope;zp=1
        val=(uv*(r*zp-(o@a+z)*rp)+zp*((o@x)*np.sin(uv)-(o@y)*np.cos(uv)))*r/3
        return dv@(val@gw)/2
    def solid(self,i,brief=False):
        name,shell=self.get(i,'MANIFOLD_SOLID_BREP')
        faces=refs(self.get(shell,'CLOSED_SHELL')[1])
        check(len(set(faces))==len(faces)>1,'Repeated/absent faces '+shell)
        uses=defaultdict(list); verts=set(); loops=[]; extra=0
        analytic=True
        for f in faces:
            _,bounds,surf,sense=self.get(f,'ADVANCED_FACE')
            if self.db[surf][0] not in {'PLANE','CYLINDRICAL_SURFACE','CONICAL_SURFACE','TOROIDAL_SURFACE'}:analytic=False
            bs=refs(bounds)
            check(bs and len(bs)==len(set(bs)),f'No or duplicate bound {f}')
            extra+=len(bs)-1
            explicit=[b for b in bs if self.db[b][0]=='FACE_OUTER_BOUND']
            check(len(explicit)<=1,f'Multiple outer bounds {f}')
            for b in bs:
                k,r=self.db[b];check(k in ('FACE_BOUND','FACE_OUTER_BOUND'),f'Invalid bound {f} {b}')
                _,loop,ori=r
                walk=[];handles=[]
                for oe in refs(self.get(loop,'EDGE_LOOP')[1]):
                    _,_,_,e,d=self.get(oe,'ORIENTED_EDGE')
                    sign=truth(d)
                    _,s,t,curve,curve_ori=self.get(e,'EDGE_CURVE')
                    truth(curve_ori)
                    if self.db[curve][0] not in {'LINE','CIRCLE','ELLIPSE'}:analytic=False
                    uses[e].append((f,sign*truth(ori)));verts.update([s,t])
                    if sign<0:s,t=t,s
                    handles.append((s,t));walk.append((e,sign))
                check(handles and all(l[1]==r[0] for l,r in zip(handles,handles[1:]+handles[:1])),f'Loop not closed {f} {loop}')
                loops.append((f,surf,truth(sense),truth(ori),walk, b==(explicit or bs)[0]))
        adj=defaultdict(set)
        for edge,pair in uses.items():
            check(len(pair)==2 and pair[0][1]+pair[1][1]==0,f'Non-manifold edge {edge}: {pair}')
            l,r=pair[0][0],pair[1][0];adj[l].add(r);adj[r].add(l)
        remaining=set(faces);q=[faces[0]]
        while q:
            f=q.pop()
            if f in remaining:remaining.remove(f);q.extend(adj[f])
        check(not remaining,'Disconnected '+shell)
        n,m,h=len(verts),len(uses),len(faces);chi=n-m+h-extra
        check(chi<=2 and chi%2==0,f'Unexpected Euler number {chi} on {shell}')
        cloud=[self.vp(v) for v in verts]
        vol=None
        if analytic:
            vol=0.
            for f,surf,sense,ori,walk,outer in loops:
                points=[];vecarea=np.zeros(3)
                for e,sg in walk:
                    _,_,samples=self.edge(e)
                    if sg<0:samples=samples[::-1]
                    vecarea+=self.vecareas[e]*sg*ori
                    points.append(samples[:-1])
                points.append(points[0][0:1]); P=np.vstack(points)[::ori]
                vol+=self.volume(f,surf,P,sense if outer else -sense,vecarea)
            for e in uses:
                if e in self.extrema:cloud.extend(self.extrema[e])
            check(vol>0,f'Non-positive volume {vol}')
        dims='/'.join(f'{u:.5g}' for u in np.ptp(cloud,axis=0))
        if not brief:
            kind=f'analytic edge span {dims} mm, volume {vol:.5f} mm3' if analytic else f'topology only, vertex span {dims} mm'
            print(f'  PASS {i} {name} V/E/F={n}/{m}/{h}, extra loops={extra}, genus={1-chi//2}, {kind}')
        return vol,n,m,h
    def run(self,brief=False):
        solids=[i for i,(k,v) in self.db.items() if k=='MANIFOLD_SOLID_BREP']
        check(solids,'No solid entities')
        roots={b for i,(k,v) in self.db.items() if k=='ADVANCED_BREP_SHAPE_REPRESENTATION' for b in refs(v[1])}
        check(not set(solids)-roots,'B-rep missing from representation')
        results=[self.solid(i,brief) for i in solids]
        N=len(solids)
        V,E,F=[sum(v[j] for v in results) for j in (1,2,3)]
        for tag,n in [('VERTEX_POINT',V),('EDGE_CURVE',E),('ADVANCED_FACE',F),('CLOSED_SHELL',N)]:
            check(self.tags[tag]==n,f'Unused or shared {tag}: expected {n}, actual {self.tags[tag]}')
        nocc=self.tags['NEXT_ASSEMBLY_USAGE_OCCURRENCE']
        ntr=self.tags['ITEM_DEFINED_TRANSFORMATION']
        check(self.tags['CONTEXT_DEPENDENT_SHAPE_REPRESENTATION']==nocc==ntr,'Inconsistent occurrence counts')
        for i,(k,v) in self.db.items():
            if k=='ITEM_DEFINED_TRANSFORMATION':
                for ref in v[-2:]:self.place(ref)
        vols=[r[0] for r in results if r[0] is not None]
        volstr=f' volume sum={sum(vols):.5f} mm3 (definitions only)' if len(vols)==N else ''
        print(f'  PASS {N} solid definitions, {nocc} placement(s), {len(vols)} analytic, {N-len(vols)} topology only, V/E/F={V}/{E}/{F}.'+volstr)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths',nargs='+',type=Path)
    parser.add_argument('--brief',action='store_true')
    args=parser.parse_args()
    files=[];fail=False
    for p in args.paths:
        if p.is_dir():
            group=sorted(x for x in p.rglob('*') if x.is_file() and x.suffix.lower() in ('.step','.stp'))
            if not group:print(f'FAIL {p}: no STEP files');fail=True
            files.extend(group)
        else:files.append(p)
    for path in dict.fromkeys(files):
        print(path,flush=True)
        try: Step(path).run(args.brief)
        except Exception as ex:
            print('  FAIL',type(ex).__name__,ex);fail=True
    sys.exit(int(fail))
