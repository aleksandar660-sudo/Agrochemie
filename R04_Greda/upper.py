"""DC-001 R04. Upper-head layout, millimetres. Python 3.10+ with step_dc.py.
The moving stem terminates at Z=145 when open. Use lift=10 for open, 0 closed.
Assembly origin is on the tube axis at rail height. Thread and fitting envelopes
are nominal. No pressure, material, manufacturer or manufacturing approval.
"""
from pathlib import Path
from math import pi, sqrt, cos, sin, radians, hypot
from step_dc import Step, refs, num, nums, Z, X

Y=(0,1,0)
O=(0.,0.,0.)
def rev(e):return (e[0],not e[1])
def path(poly):
    area=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(poly,poly[1:]+poly[:1]))
    if area<0:poly=poly[::-1]
    return [(p,q,None) for p,q in zip(poly,poly[1:]+poly[:1])]

class Solid(Step):
    def __init__(self,name,origin=O,to_y=False):
        self.delta=origin; self.to_y=to_y
        super().__init__(name)
        self.lines=[s.replace('R03','R04') for s in self.lines]
    def rot(self,p):
        return (p[0],p[2],-p[1]) if self.to_y else p
    def point(self,p):
        return super().point(tuple(u+v for u,v in zip(self.rot(p),self.delta)))
    def direction(self,v):return super().direction(self.rot(v))
    def finish(self,name):
        assert all(self.used[e,True]==self.used[e,False]==1 for e in self.ed.values()),(name,self.used)
        ch=len(self.v)-len(self.ed)+len(self.faces)
        chi={'U02':-2,'U07':-4,'U10':2,'U11':2,'U12':2}.get(name[:3],0)
        assert ch==chi,(name,ch,chi)
        sh=self.add(f"CLOSED_SHELL('',{refs(self.faces)})")
        self.solids.append(self.add(f"MANIFOLD_SOLID_BREP('{name}',{sh})"))
    def save(self,outdir):
        p=Path(outdir)/(self.name+'.stp')
        self.export(p)
        p.write_text(p.read_text(encoding='ascii').replace('R03','R04'),encoding='ascii')
        return p.name,self.name,O
    def plane(self,loop,origin,ax=Z,rx=X,sign=True):
        self.face(loop,self.add(f"PLANE('',{self.axis(origin,ax,rx)})"),sign)
    def cyl(self,loop,origin,r,ax=Z,sign=True):
        self.face(loop,self.add(f"CYLINDRICAL_SURFACE('',{self.axis(origin,ax)},{num(r)})"),sign)
    def ellipse(self,p,q,kind,r,z):
        # Positive parameter on x=r cos(t), y=r sin(t), z=z0 +/- y.
        i,j=self.vertex(p),self.vertex(q)
        surf=self.axis((0,0,z),(0,-kind,1),(0,1,kind))
        geo=self.add(f"ELLIPSE('',{surf},{num(r*sqrt(2))},{num(r)})")
        e=self.add(f"EDGE_CURVE('',{i},{j},{geo},.T.)")
        self.ed[i,j,'ell']=e
        return e,True
    def tee(self,ro=16.,ri=14.5,zm=80.,z0=50.,z1=110.,yb=33.):
        self.begin()
        # Equal ID/OD tubular branch in +Y. The exact mitre consists of
        # two half ellipses at z=zm +/- y, for both wall radii.
        for r in (ro,ri):
            outer=r==ro
            def PT(t,z):return r*cos(t),r*sin(t),z
            def BR(t,y):return r*cos(t),y,zm-r*sin(t)
            def arc(u,v,z):return self.edge(PT(u,z),PT(v,z),(0,0,z),Z)
            ell={}
            for j in range(4):
                a,b=j*pi/2,(j+1)*pi/2
                for k in (-1,1):
                    def cut(t):return PT(t,zm+k*r*max(0,sin(t)))
                    if j<2:
                        seam=ell[j,k]=self.ellipse(cut(a),cut(b),k,r,zm)
                    else:seam=arc(a,b,zm)
                    if k<0:
                        loop=[arc(a,b,z0),self.edge(PT(b,z0),cut(b)),rev(seam),self.edge(cut(a),PT(a,z0))]
                    else:
                        loop=[seam,self.edge(cut(b),PT(b,z1)),rev(arc(a,b,z1)),self.edge(PT(a,z1),cut(a))]
                    if not outer:loop=[rev(e) for e in loop[::-1]]
                    self.cyl(loop,(0,0,zm),r,Z,outer)
            for j in range(4):
                a,b=j*pi/2,(j+1)*pi/2
                lower=ell[j,-1] if j<2 else rev(ell[3-j,1])
                loop=[lower,self.edge(BR(b,abs(r*sin(b))),BR(b,yb)),rev(self.edge(BR(a,yb),BR(b,yb),(0,yb,zm),Y)),self.edge(BR(a,yb),BR(a,abs(r*sin(a))))]
                if not outer:loop=[rev(e) for e in loop[::-1]]
                self.cyl(loop,(0,0,zm),r,Y,outer)
        for center,axis,sg in [((0,0,z0),Z,False),((0,0,z1),Z,True),((0,yb,zm),Y,True)]:
            def pt(r,t):
                return (r*cos(t),r*sin(t),center[2]) if axis==Z else (r*cos(t),yb,zm-r*sin(t))
            for j in range(4):
                a,b=j*pi/2,(j+1)*pi/2
                loop=[self.edge(pt(ri,a),pt(ro,a)),self.edge(pt(ro,a),pt(ro,b),center,axis),self.edge(pt(ro,b),pt(ri,b)),rev(self.edge(pt(ri,a),pt(ri,b),center,axis))]
                if not sg:loop=[rev(e) for e in loop[::-1]]
                self.plane(loop,center,axis,X,sg)
        self.finish(self.name)
    def ringarc(self,r,z,a,b):
        return self.edge((r*cos(a),r*sin(a),z),(r*cos(b),r*sin(b),z),(0,0,z),Z)
    def wall(self,a,b,r,z0,z1,external=True):
        def p(t,z):return r*cos(t),r*sin(t),z
        loop=[self.ringarc(r,z0,a,b),self.edge(p(b,z0),p(b,z1)),rev(self.ringarc(r,z1,a,b)),self.edge(p(a,z1),p(a,z0))]
        if not external:loop=[rev(e) for e in loop[::-1]]
        self.cyl(loop,(0,0,z0),r,Z,external)
    def end(self,a,b,r,R,z,up=True,hexagon=False):
        def p(t,r):return r*cos(t),r*sin(t),z
        outer=self.edge(p(a,R),p(b,R)) if hexagon else self.ringarc(R,z,a,b)
        loop=[self.edge(p(a,r),p(a,R)),outer,self.edge(p(b,R),p(b,r)),rev(self.ringarc(r,z,a,b))]
        if not up:loop=[rev(e) for e in loop[::-1]]
        self.plane(loop,(0,0,z),sign=up)
    def cage(self):
        self.begin()
        for i in range(4):

            a,b=[radians(v) for v in [(25,155),(155,205),(205,335),(335,385)][i]]
            slot=i%2==0
            self.end(a,b,18,24,117,False)
            self.wall(a,b,18,117,125,False)
            self.end(a,b,5,18,125,False)
            self.wall(a,b,5,125,127,False)
            self.end(a,b,5,18,127,True)
            self.wall(a,b,24,117,127)
            if slot:
                self.end(a,b,18,24,127,True)
                self.end(a,b,18,24,170,False)
                for t,d in [(a,1),(b,-1)]:
                    v=[(r*cos(t),r*sin(t),z) for r,z in [(18,127),(18,170),(24,170),(24,127)]]
                    if d<0:v=v[::-1]
                    loop=[self.edge(p,q) for p,q in zip(v,v[1:]+v[:1])]
                    self.plane(loop,v[0],(-d*sin(t),d*cos(t),0),(cos(t),sin(t),0))
            else:
                self.wall(a,b,24,127,170)
                self.wall(a,b,18,127,170,False)
            self.end(a,b,15,18,170,False)
            self.wall(a,b,15,170,180,False)
            self.wall(a,b,24,170,180)
            self.end(a,b,15,24,180,True)
        self.finish(self.name)
    def hexnut(self):
        self.begin()
        R=17/sqrt(3)
        for i in range(6):
            a,b=[radians(t*60+30) for t in [i,i+1]]
            self.end(a,b,3.5,R,130,False,True)
            self.wall(a,b,3.5,130,132.5,False)
            self.end(a,b,3.5,7,132.5,True)
            self.wall(a,b,7,132.5,141,False)
            self.end(a,b,7,R,141,True,True)
            v=[(R*cos(t),R*sin(t),z) for t,z in [(a,130),(b,130),(b,141),(a,141)]]
            n=(a+b)/2
            self.plane([self.edge(p,q) for p,q in zip(v,v[1:]+v[:1])],v[0],(cos(n),sin(n),0),Z)
        self.finish(self.name)

def build(outdir,lift=10.):
    """Return local filenames, part names and XYZ offsets. Use with open R03."""
    assert 0<=lift<=10
    Path(outdir).mkdir(parents=True,exist_ok=True)
    out=[]
    dz=(0,0,10-lift)
    def revolved(name,poly,origin=O,to_y=False):
        s=Solid(name,origin,to_y)
        s.revolve(name,path(poly));out.append(s.save(outdir))
    revolved('U01_Cev_32x1p5',[(14.5,-463),(16,-463),(16,50),(14.5,50)])
    s=Solid('U02_T_komad_32');s.tee();out.append(s.save(outdir))
    revolved('U03_Privod_REF',[(14.5,33),(16,33),(16,57),(17,59),(25.25,64),(25.25,68),(14.5,68)],(0,0,80),True)
    revolved('U04_Kuciste',[(14.5,110),(16,110),(16,112),(18,114),(18,125),(6,125),(6,115),(3.6,115),(3.6,114),(14.5,111)])
    revolved('U05_Zaptivka_REF',[(3,115),(6,115),(6,120),(3,120)])
    revolved('U06_Vodjica_REF',[(3.1,120),(6,120),(6,125),(3.1,125)])
    s=Solid('U07_Nosac_cilindra');s.cage();out.append(s.save(outdir))
    revolved('U08_Caura_REF',[(3,132.5),(5,132.5),(5,133),(3.2,139),(3,139)],dz)
    s=Solid('U09_Navrtka_SW17',dz);s.hexnut();out.append(s.save(outdir))
    revolved('U10_Spojnica_REF',[(5,133),(7,133),(7,144),(9,144),(9,156),(8,157),(4,157),(4,148),(0,148),(0,145),(3.2,145),(3.2,139)],dz)
    revolved('U11_Klipnjaca_REF',[(0,148),(4,148),(4,157),(6,157),(6,194),(0,194)],dz)
    revolved('U12_Cilindar_REF',[(6.2,170),(15,170),(15,180),(23,180),(23,195),(22,195),(22,250),(23,250),(23,265),(0,265),(0,215),(6.2,215)])
    for i,x in enumerate([-9,9]):
        revolved('U%d_Pneumatika_REF'%(13+i),[(3,265),(5,265),(5,269),(6,269),(6,277),(4.75,277),(4.75,279),(6,279),(6,281.5),(5.5,282),(3,282)],(x,5,0))
    return out
if __name__=='__main__':print(build('upper_tmp'))

