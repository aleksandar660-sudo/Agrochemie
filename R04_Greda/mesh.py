"""Facets for illustrations ONLY. Original analytic STEP definitions remain intact."""
from check_parts import *
import json,os
def strips(loops):
    ar=np.vstack([np.column_stack([p,np.roll(p,-1,axis=0)]) for p in loops])
    ar=ar[np.abs(ar[:,0]-ar[:,2])>1.e-8]
    if not len(ar):return
    xys=np.unique(np.round(ar[:,[0,2]],7))
    for i,j in zip(xys,xys[1:]):
        m=(i+j)/2
        sub=ar[((ar[:,0]<m)!=(ar[:,2]<m))]
        if not len(sub):continue
        a,b,c,d=sub.T; k=(d-b)/(c-a);lo=b+(i-a)*k; hi=b+(j-a)*k
        idx=np.argsort(lo+hi)
        for l,h in zip(idx[::2],idx[1::2]):
            yield [(i,lo[l]),(j,hi[l]),(j,hi[h]),(i,lo[h])]
def transform(path):
    obj=Step(path)
    db=obj.db
    txt=Path(path).read_text('latin1')
    for i,k,params in re.findall(r'(#\d+)\s*=\s*(B_SPLINE_CURVE_WITH_KNOTS|ELLIPSE|SURFACE_CURVE|SEAM_CURVE)\s*\(([^;]*)\)\s*;',txt):
        db[i]=k,fields(params)
    cache={}
    def edge(i):
        if i in cache:return cache[i]
        _,p,q,e,d=db[i][1];p,q=obj.vp(p),obj.vp(q)
        k,u=db[e]
        if k in ['SURFACE_CURVE','SEAM_CURVE']:k,u=db[u[1]]
        if k in ['CIRCLE','ELLIPSE']:
            o,x,y,a=obj.place(u[1]);r=float(u[2]);s=r if k=='CIRCLE' else float(u[3])
            val=lambda v:math.atan2(y@(v-o)/s,x@(v-o)/r)
            w=val(p);h=((val(q)-w)*truth(d))%math.tau
            if h<1e-7:h=math.tau
            t=np.linspace(w,w+truth(d)*h,1+max(4,math.ceil(h*(11 if r>2 else 6))))[:,None]
            pts=o+x*np.cos(t)*r+y*np.sin(t)*s
            pts[0]=p;pts[-1]=q
        elif k=='B_SPLINE_CURVE_WITH_KNOTS':
            arr=np.array([obj.point(ee) for ee in refs(u[2])])
            if np.linalg.norm(arr[0]-p)>np.linalg.norm(arr[-1]-p):arr=arr[::-1]
            pts=np.vstack([p,arr[1:-1:2],q])
        else:pts=np.array([p,q])
        cache[i]=pts
        return pts
    triangles=[]
    for f,(k,v) in db.items():
        if k!='ADVANCED_FACE':continue
        _,bounds,sid,sense=v
        loops=[]
        for b in refs(bounds):
            _,lid,ori=db[b][1];L=[]
            if db[lid][0]!='EDGE_LOOP':continue
            for e in refs(db[lid][1][1]):
                _,_,_,eid,d=db[e][1];L.extend(edge(eid)[::truth(d)][:-1])
            loops.append(np.array(L)[::truth(ori)])
        if not loops:continue
        K,U=db[sid]
        if K not in ('PLANE','CYLINDRICAL_SURFACE','CONICAL_SURFACE','TOROIDAL_SURFACE'):
            for curve in loops:
                ctr=curve.mean(axis=0)
                triangles.extend([[a,b,ctr] for a,b in zip(curve,np.roll(curve,-1,axis=0))])
            continue
        o,x,y,z=obj.place(U[1])
        uv=[]
        for V in loops:
            A,B,C=((V-o)@np.array([x,y,z]).T).T
            if K=='PLANE':points=np.column_stack([A,B])
            else:
                R=float(U[2]);a=np.unwrap(np.arctan2(B,A))
                b=C
                if K.startswith('TOROIDAL'):b=np.unwrap(np.arctan2(C,np.hypot(A,B)-R))
                points=np.column_stack([a,b])
            uv.append(points)
        if K=='TOROIDAL_SURFACE':
            pts=uv[0]
            a,b=pts.min(0);c,d=pts.max(0)
            grid=np.array(np.meshgrid(np.linspace(a,c,16),np.linspace(b,d,14))).transpose(1,2,0)
            quads=np.stack([grid[:-1,:-1],grid[:-1,1:],grid[1:,1:],grid[1:,:-1]],axis=2).reshape((-1,4,2))
        else:quads=np.array(list(strips(uv)))
        if not len(quads):continue
        u,v=quads.reshape(-1,2).T
        if K=='PLANE':pts=o+u[:,None]*x+v[:,None]*y
        else:
            R=float(U[2])
            if K=='CONICAL_SURFACE':R+=v*math.tan(float(U[3]))
            if K=='TOROIDAL_SURFACE':R+=float(U[3])*np.cos(v);v=float(U[3])*np.sin(v)
            pts=o+(R*np.cos(u))[:,None]*x+(R*np.sin(u))[:,None]*y+v[:,None]*z
        q=pts.reshape(-1,4,3)
        triangles.extend(q[:,[0,1,2]]);triangles.extend(q[:,[0,2,3]])
    t=np.asarray(triangles,'f')
    a,b,c=t.transpose(1,0,2);normals=np.cross(b-a,c-a)
    return t[np.linalg.norm(normals,axis=1)>1e-7]
if __name__=='__main__':
    data=json.load(open('placements.json'))
    for path in dict.fromkeys(x[0] for x in data):
        out=Path('meshes');out.mkdir(exist_ok=True)
        mesh=transform(path)
        print(path,len(mesh),mesh.min(axis=(0,1)).round(2),mesh.max(axis=(0,1)).round(2))
        mesh.astype('<f4').tofile(out/(Path(path).stem+'.bin'))

