"""Read-only engineering checks for analytic AP214 solids in DC-001. Python + NumPy.
This checks a restricted geometry subset, not a full STEP schema or CAD-import validator.
Use: python verify_step.py input.stp [more.stp ...]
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
        for i,s in re.findall(r'(#\d+)\s*=\s*([^;]+);',txt.split('DATA;',1)[1]):
            check(i not in self.db,'Duplicate id '+i)
            k,_,value=s.strip().partition('(')
            self.db[i]=(k.strip(), fields(value[:-1]))
        ids=set(refs(re.sub(r"'[^']*'","",txt.split('DATA;',1)[1])))
        check(not ids-set(self.db),f'Broken refs {ids-set(self.db)}')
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
        elif k=='CIRCLE':
            o,x,y,a=self.place(r[1]);R=float(r[2]);a=a*dr
            u=p-o;v=q-o
            check(R>0 and close(np.array([a@u,a@v,np.linalg.norm(u)-R,np.linalg.norm(v)-R]),0.),f'{i} point off circle')
            ang=math.atan2(a@np.cross(u,v),u@v)%(2*math.pi)
            check(0<ang<=math.pi+EPS,f'{i} arc outside (0,pi], {ang}')
            tt=np.linspace(0,ang,max(6,math.ceil(ang*16))+1)[:,None]
            pts=o+np.cos(tt)*u+np.sin(tt)*np.cross(a,u)
            check(close(q,pts[-1]),f'{i} arc endpoint')
            self.vecareas[i]=(np.cross(o,q-p)+a*R*R*ang)*0.5
            pts[-1]=q;pts[0]=p
        elif k=='ELLIPSE':
            o,x,y,a=self.place(r[1]);R=float(r[2]);R2=float(r[3])
            check(0<R2<R,'Invalid ellipse')
            u=p-o;v=q-o
            t0=math.atan2(u@y/R2,u@x/R);t1=math.atan2(v@y/R2,v@x/R)
            arc=((t1-t0)*dr)%(2*math.pi)
            check(0<arc<math.pi,'Invalid ellipse arc')
            tt=np.linspace(t0,t0+dr*arc,1025)[:,None]
            pts=o+np.cos(tt)*R*x+np.sin(tt)*R2*y
            check(close(p,pts[0]) and close(q,pts[-1]),'ellipse end')
            self.vecareas[i]=(np.cross(o,q-p)+a*R*R2*dr*arc)*.5
            pts[-1]=q;pts[0]=p
        else:raise ValueError('Unsupported edge '+k)
        self.edges[i]=s,t,pts
        return s,t,pts
    def volume(self,i,surface,P,sense,vecarea=None):
        # Boundary integral on each face for div(X/3)=1. Poles at a cone tip
        # have two limiting longitude values. Each arc covers <= 180 degrees.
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
        if k=='TOROIDAL_SURFACE':
            r=R+minor*np.cos(vv);z=minor*np.sin(vv)
            rp=-z;zp=r-R
        else:r=R+vv*slope;z=vv;rp=slope;zp=1
        val=(uv*(r*zp-(o@a+z)*rp)+zp*((o@x)*np.sin(uv)-(o@y)*np.cos(uv)))*r/3
        return dv@(val@gw)/2
    def solid(self,i):
        _,shell=self.get(i,'MANIFOLD_SOLID_BREP')
        faces=refs(self.get(shell,'CLOSED_SHELL')[1])
        check(len(set(faces))==len(faces)>1,'Repeated/absent faces '+shell)
        uses=defaultdict(list); verts=set(); vol=0.
        for f in faces:
            _,bounds,surf,sense=self.get(f,'ADVANCED_FACE')
            b,=refs(bounds); _,loop,ori=self.get(b,'FACE_OUTER_BOUND')
            handles=[];points=[];vecarea=np.zeros(3)
            for oe in refs(self.get(loop,'EDGE_LOOP')[1]):
                _,_,_,e,d=self.get(oe,'ORIENTED_EDGE')
                sign=truth(d);s,t,samples=self.edge(e)
                uses[e].append((f,sign*truth(ori))); verts.update([s,t])
                if sign<0:s,t,samples=t,s,samples[::-1]
                vecarea+=self.vecareas[e]*sign*truth(ori)
                handles.append((s,t));points.append(samples[:-1])
            check(handles and all(l[1]==r[0] for l,r in zip(handles,handles[1:]+handles[:1])),f'Loop not closed {f}')
            points.append(points[0][0:1]); P=np.vstack(points)[::truth(ori)]
            vol+=self.volume(f,surf,P,truth(sense),vecarea)
        adj=defaultdict(set)
        for edge,pair in uses.items():
            check(len(pair)==2 and pair[0][1]+pair[1][1]==0,f'Non-manifold edge {edge}: {pair}')
            l,r=pair[0][0],pair[1][0];adj[l].add(r);adj[r].add(l)
        remaining=set(faces);q=[faces[0]]
        while q:
            f=q.pop()
            if f in remaining:remaining.remove(f);q.extend(adj[f])
        check(not remaining,'Disconnected '+shell)
        n,m,h=len(verts),len(uses),len(faces);chi=n-m+h
        check(chi<=2 and chi%2==0,'Unexpected Euler number '+shell)
        check(vol>0,f'Non-positive volume {vol}')
        print(f'  PASS {i} {self.db[i][1][0]} V/E/F={n}/{m}/{h} genus={1-chi//2} volume={vol:.5f} mm3')
        return vol
    def run(self):
        solids=[i for i,(k,v) in self.db.items() if k=='MANIFOLD_SOLID_BREP']
        check(solids,'No solid entities')
        volumes=[self.solid(i) for i in solids]
        print(f'  PASS {len(solids)} solids, summed signed volume {sum(volumes):.5f} mm3; references, loops, incidence, orientation and sampled edge geometry')
if __name__=='__main__':
    fail=False
    if len(sys.argv)<2:sys.exit('Usage: python verify_step.py input.stp [other.stp ...]')
    for path in sys.argv[1:]:
        print(path)
        try: Step(path).run()
        except Exception as ex:
            print('  FAIL',type(ex).__name__,ex);fail=True
    sys.exit(int(fail))



