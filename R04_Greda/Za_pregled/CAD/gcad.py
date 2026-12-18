"""DC001 R04. Analytic manifold BREP. Length in mm. Right handed placement."""
from step_dc import *
from model_dc import edge_path
def neg(a):return tuple(-v for v in a)
def addv(a,b):return tuple(i+j for i,j in zip(a,b))
def mul(a,t):return tuple(i*t for i in a)
def cross(a,b):
    x,y,z=a;u,v,w=b;return y*w-z*v,z*u-x*w,x*v-y*u
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def rev(edges):return [(a,not b) for a,b in edges[::-1]]
def flip(e):return (e[0],not e[1])
Y=(0,1,0)
class Solid(Step):
    def __init__(self,name):
        super().__init__(name)
        self.begin()
        self.lines=[s.replace('R03','R04') for s in self.lines]
    def finish(self,name):
        for e in self.ed.values():
            assert self.used[e,True]==self.used[e,False]==1,(name,e)
        sh=self.add(f"CLOSED_SHELL('',{refs(self.faces)})")
        self.solids.append(self.add(f"MANIFOLD_SOLID_BREP('{name}',{sh})"))
    def save(self,p):
        if not self.solids:self.finish(self.name)
        self.export(p)
        p.write_text(p.read_text(encoding="ascii").replace("R03","R04"),encoding="ascii")
    def plane(self,normal,paths,pt):
        n=unit(normal)
        ref=unit(cross(n,Z if abs(n[2])<.9 else X))
        sf=self.add(f"PLANE('',{self.axis(pt,n,ref)})")
        bs=[]
        for i,path in enumerate(paths):
            ori=[]
            for e,b in path:
                self.used[e,b]+=1
                ori.append(self.add(f"ORIENTED_EDGE('',*,*,{e},{truth(b)})"))
            lp=self.add(f"EDGE_LOOP('',{refs(ori)})")
            k="FACE_BOUND" if i else "FACE_OUTER_BOUND"
            bs.append(self.add(f"{k}('',{lp},.T.)"))
        self.faces.append(self.add(f"ADVANCED_FACE('',{refs(bs)},{sf},.T.)"))
    def wall(self,a,b,r,outer=False,sides=0):
        # B-A = axis. Return loops for caps pointing away from axis segment.
        n=unit(vec(a,b));u=unit(cross(n,Z if abs(n[2])<.9 else X));v=cross(n,u)
        if not sides:sf=self.add(f"CYLINDRICAL_SURFACE('',{self.axis(a,n,u)},{num(r)})")
        N=sides or 4
        pts=[addv(mul(u,r*cos(t*2*pi/N)),mul(v,r*sin(t*2*pi/N))) for t in range(N)]
        L=[];H=[]
        for i,t in enumerate(pts):
            w=pts[(i+1)%N]
            p,q=addv(a,t),addv(a,w)
            P,Q=addv(b,t),addv(b,w)
            e=self.edge(p,q) if sides else self.edge(p,q,a,n)
            f=self.edge(P,Q) if sides else self.edge(P,Q,b,n)
            paths=[e,self.edge(q,Q),flip(f),self.edge(P,p)]
            if not outer:paths=rev(paths)
            if sides:self.plane(mul(addv(t,w),1 if outer else -1),[paths],p)
            else:self.face(paths,sf,outer)
            L.append(e);H.append(f)
        return (rev(L),H) if outer else (L,rev(H))
    def prism(self,p,lo,hi,axis=2,arcs=None,holes=(),inside=None,sideholes=None):
        # X extrusion: Y,Z ; Y extrusion: X,-Z ; Z extrusion: X,Y.
        # Cap holes (u,v,r). Side holes (first edge, last edge,start XYZ,end XYZ,r).
        def cv(a,h):
            x,y=a;return [(h,x,y),(x,h,-y),(x,y,h)][axis]
        n=[X,Y,Z][axis]
        def pt(v):return cv(v,0)
        caps=[[],[]]
        cut={}
        for k,l,a,b,r in (sideholes or []):
            L,H=self.wall(a,b,r)
            cut.setdefault(k,[]).append((L,unit(vec(b,a)),a))
            cut.setdefault(l,[]).append((H,unit(vec(a,b)),b))
        for j,(poly,centers) in enumerate([(p,arcs or {})]+([inside] if inside else [])):
            assert sum(x*v-y*u for (x,y),(u,v) in pairwise(poly+[poly[0]]))>0
            lows=[];highs=[]
            for i,(a,b) in enumerate(pairwise(poly+[poly[0]])):
                A,B=cv(a,lo),cv(b,lo); C,D=cv(a,hi),cv(b,hi)
                if i in centers:
                    mid,sgn=centers[i]
                    zdir=mul(n,sgn)
                    e=self.edge(A,B,cv(mid,lo),zdir);f=self.edge(C,D,cv(mid,hi),zdir)
                else:e=self.edge(A,B);f=self.edge(C,D)
                lows.append(e);highs.append(f)
                loop=[e,self.edge(B,D),flip(f),self.edge(C,A)]
                if j:loop=rev(loop)
                if i in centers:
                    sf=self.add(f"CYLINDRICAL_SURFACE('',{self.axis(cv(mid,lo),n,unit(vec(cv(mid,lo),A)))},{num(dist(mid,a))})")
                    self.face(loop,sf,(sgn>0)!=bool(j))
                else:
                    normal=mul(unit(cross(vec(A,B),n)),1 if j==0 else -1)
                    hh=[]
                    if not j:
                        for path,no,p0 in cut.get(i,[]):
                            assert dot(no,normal)>.9999 and abs(dot(vec(A,p0),normal))<1e-6,(self.name,i,p0,no,normal)
                            hh.append(path)
                    self.plane(normal,[loop]+hh,A)
            caps[0].append(lows if j else rev(lows))
            caps[1].append(rev(highs) if j else highs)
        for x,y,r in holes:
            h0,h1=self.wall(cv((x,y),lo),cv((x,y),hi),r)
            caps[0].append(h0);caps[1].append(h1)
        self.plane(neg(n),caps[0],cv(p[0],lo))
        self.plane(n,caps[1],cv(p[0],hi))
def rect(a,b,c,d):return [(a,b),(c,b),(c,d),(a,d)]
def rounded(a,b,c,d,r):
    return ([(a+r,b),(c-r,b),(c,b+r),(c,d-r),(c-r,d),(a+r,d),(a,d-r),(a,b+r)],
    {1:((c-r,b+r),1),3:((c-r,d-r),1),5:((a+r,d-r),1),7:((a+r,b+r),1)})
def bolt(s,d,L,sgn):
    # smooth nominal thread envelope; simplified cylindrical cap head with hex.
    h,rad,key,dep={3:(3,2.75,2.5,1.3),4:(4,3.5,3,2),5:(5,4.25,4,2.5)}[d]
    n=mul(Y,sgn)
    A=mul(n,-L);B=mul(n,h);C=mul(n,h-dep)
    lo,hi=s.wall(A,O,d/2,True)
    b,t=s.wall(O,B,rad,True)
    g,k=s.wall(C,B,key/sqrt(3),False,6)
    s.plane(neg(n),[lo],A)
    s.plane(neg(n),[b,hi],O)
    s.plane(n,[t,k],B)
    s.plane(n,[g],C)
def split(s,front):
    # Machined as pair with 0.6 shim. Two mounting screw rows are concentric on Y.
    u=sqrt(16**2-.3**2)
    if not front:
        poly=[(-31,31),(31,31),(31,53.7),(u,53.7),(0,38),(-u,53.7),(-31,53.7)]
        arcs={3:((0,54),-1),4:((0,54),-1)}
        pairs=[(0,2 if x>0 else 5,(x,31,-40),(x,53.7,-40),2.50) for x in (-23.5,23.5)]
    else:
        poly=[(-31,54.3),(-u,54.3),(0,70),(u,54.3),(31,54.3),(31,77),(-31,77)]
        arcs={1:((0,54),-1),2:((0,54),-1)}
        pairs=[(0 if x<0 else 3,5,(x,54.3,-40),(x,77,-40),2.75) for x in (-23.5,23.5)]
    s.prism(poly,-55,-25,arcs=arcs,sideholes=pairs)
def design(P,t=2,height=100):
    P.mkdir(exist_ok=True)
    def build(n):
        return Solid(n)
    def end(s):
        s.save(P/(s.name+'.stp'))
    a=height/2
    s=build("G01_Greda")
    poly,arc=rounded(-60,-a,0,a,2*t)
    s.prism(poly,10,1890,0,arcs=arc,inside=rounded(-60+t,-a+t,-t,a-t,t))
    end(s)
    s=build("G02_EndPlate")
    s.prism(rect(-60,-a,0,a),0,10,0,holes=[(y,z,4) for y in (-45,-15) for z in (-32,32)])
    end(s)
    s=build('G03_Letva')
    pitch=[(x0+20+40*i,0,2) for x0 in (60,960) for i in range(22)]
    s.prism(rect(30,-20,1870,20),0,10,1,holes=pitch+[(x,z,2.5) for x in [50,950,1850] for z in (-8,8)])
    end(s)
    s=build('G04_Stop')
    s.prism(rect(-8,-14,8,14),10,37,1,holes=[(0,z,2.75) for z in (-8,8)])
    end(s)
    s=build('N01_Plate')
    # X, -Z on Y normal. Local relief R4 avoids internal corner.
    outline=[(-54,-19),(31,-19),(31,55),(-31,55),(-31,24),(-35,20),(-54,20)]
    m3=[(x0+x,-z,1.7) for x0,dx,dz in [(0,7.5,14),(-40,6.5,15)] for x in (dx,-dx) for z in (dz,-dz)]
    s.prism(outline,24,31,1,arcs={4:((-35,24),-1)},holes=m3+[(x,40,2.75) for x in (-23.5,23.5)])
    end(s)
    for n,front in [('N02_Zadnja_polutka',False),('N03_Prednja_polutka',True)]:
        s=build(n);split(s,front);end(s)
    for d,L,sgn in [(4,10,1),(5,35,1),(5,16,-1),(3,10,1)]:
        s=build(f'V_M{d}x{L}_Screw')
        bolt(s,d,L,sgn);end(s)
if __name__=='__main__':design(Path('Parts'))


