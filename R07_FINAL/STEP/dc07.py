"""DC-001 R07. Neutral conceptual geometry, mm. Python 3.10+, stdlib only.
Build by running build07.py. No thread defaults or production tolerances.
"""
from math import atan2, cos, hypot, pi, sin, sqrt
from pathlib import Path
import json
import gcad as g
from step_dc import Z, X, num
from model_dc import edge_path

# Local Z zero on the removable head is the bearing surface of N05.
ZTEE = 90.
ZTC = 140 + 70 * sqrt(3)
TH = atan2(70,ZTC-ZTEE)
S,C = sin(TH),cos(TH)
REACH=hypot(70,ZTC-ZTEE)
Y_AXIS=(0,S,C)
R4=Path(__file__).resolve().parents[2]/'R04_Greda'
PARTS=R4/'Parts'
O=(0.,0.,0.)

class YPiece(g.Solid):
    # Work out the oblique intersection in positive local Y; rotate 180 deg on Z.
    def point(self,p):
        return super().point((-p[0],-p[1],p[2]))
    def direction(self,v):
        return super().direction((-v[0],-v[1],v[2]))
    def branch(self,ro=16.,ri=14.5,bot=82.,top=173.,end=90.):
        # The intersection is two half ellipses for each of OD and ID.
        # b,t are tan(theta/2),cot(theta/2). theta is measured from Z.
        b,t=(1-C)/S,(1+C)/S
        assert bot<ZTEE-ro*b and top>ZTEE+ro*t and end>ro*t
        def vtx(r,u,z):
            return (r*cos(u),r*sin(u),z)
        def br(r,u,l):
            return r*cos(u),S*l+C*r*sin(u),ZTEE+C*l-S*r*sin(u)
        def div(r,u):
            y=r*sin(u)
            return y*b if y>=0 else -y*t
        def ar(r,a,z):
            return self.edge(vtx(r,a,z),vtx(r,a+pi/2,z),(0,0,z),Z)
        def cylinder(path,center,n,r,outer):
            surf=self.add(f"CYLINDRICAL_SURFACE('',{self.axis(center,n)},{num(r)})")
            self.face(path if outer else g.rev(path),surf,outer)
        def seam(p,q,k,r):
            i,j=self.vertex(p),self.vertex(q)
            pl=self.axis((0,0,ZTEE),(0,-k,1),(0,1,k))
            curve=self.add(f"ELLIPSE('',{pl},{num(r*hypot(1,k))},{num(r)})")
            e=self.add(f"EDGE_CURVE('',{i},{j},{curve},.T.)")
            self.ed[i,j,'ellipse']=e
            return e,True
        for r in (ro,ri):
            outer=r==ro
            edges={}
            for j in range(4):
                u,w=j*pi/2,(j+1)*pi/2
                for side,k in [(-1,-b),(1,t)]:
                    def cut(a):
                        return vtx(r,a,ZTEE+k*r*max(0,sin(a)))
                    if j<2:
                        e=edges[j,side]=seam(cut(u),cut(w),k,r)
                    else:
                        e=ar(r,u,ZTEE)
                    if side<0:
                        lp=[ar(r,u,bot),self.edge(vtx(r,w,bot),cut(w)),g.flip(e),self.edge(cut(u),vtx(r,u,bot))]
                    else:
                        lp=[e,self.edge(cut(w),vtx(r,w,top)),g.flip(ar(r,u,top)),self.edge(vtx(r,u,top),cut(u))]
                    cylinder(lp,(0,0,ZTEE),Z,r,outer)
            for j in range(4):
                u,w=j*pi/2,(j+1)*pi/2
                e=edges[j,-1] if j<2 else g.flip(edges[3-j,1])
                lp=[e,self.edge(br(r,w,div(r,w)),br(r,w,end)),
                    g.flip(self.edge(br(r,u,end),br(r,w,end),(0,end*S,ZTEE+end*C),Y_AXIS)),
                    self.edge(br(r,u,end),br(r,u,div(r,u)))]
                cylinder(lp,(0,0,ZTEE),Y_AXIS,r,outer)
        for z,ax,sg in [(bot,Z,False),(top,Z,True),(end,Y_AXIS,True)]:
            pt=vtx if ax==Z else br
            center=pt(0,0,z)
            out=[self.edge(pt(ro,a*pi/2,z),pt(ro,(a+1)*pi/2,z),center,ax) for a in range(4)]
            ins=[self.edge(pt(ri,a*pi/2,z),pt(ri,(a+1)*pi/2,z),center,ax) for a in range(4)]
            self.plane(ax if sg else g.neg(ax),[out if sg else g.rev(out),g.rev(ins) if sg else ins],center)
        self.finish(self.name)

class Oblique(g.Solid):
    def direction(self,p):
        x,y,z=p
        return super().direction((x,C*y-S*z,S*y+C*z))
    def point(self,p):
        x,y,z=p
        return super().point((x,C*y-S*z,ZTEE+S*y+C*z))

def develop(out):
    def save(s):
        path=out/(s.name+'.stp')
        s.save(path)
        data=path.read_text(encoding='ascii').replace('R04','R07')
        path.write_text(data.replace('2026-12-17T20:00:00','2026-12-18T00:00:00'),encoding='ascii')
    def prism(name,poly,a,b,axis=2,holes=(),arcs=None):
        o=g.Solid(name)
        o.prism(poly,a,b,axis=axis,holes=holes,arcs=arcs)
        save(o)
    def rev(name,path,cls=g.Solid):
        o=cls(name)
        o.revolve(name,edge_path(path))
        save(o)
    def pipe(name,ri,ro,z0,z1):
        rev(name,[(ri,z0),(ro,z0),(ro,z1),(ri,z1)])
    # N01 uses original M3 pattern. The two obsolete holes for the split clamp are omitted.
    holes=[(x0+x,-z,1.7) for x0,dx,dz in [(0,7.5,14),(-40,6.5,15)] for x in (dx,-dx) for z in (dz,-dz)]
    prism('N01_Plate_R07',[(-54,-19),(31,-19),(31,55),(-31,55),(-31,24),(-35,20),(-54,20)],24,31,1,holes,{4:((-35,24),-1)})
    # One-piece female rail with two pads to provide clearance to M3 heads.
    # Back region at y=34.5 is 0.5 forward of the M3 cap faces.
    p=[(-28,31),(-14,31),(-14,34.5),(14,34.5),(14,31),(28,31),(28,51),(11,51),
       (17,41),(-17,41),(-11,51),(-28,51)]
    prism('N04_Gnezdo_REF',p,0,95)
    prism('N05_Oslonac_REF',g.rect(-27.5,33,27.5,51),-6,0)
    # Male rail w/ integral neck and a radius machined to fit the head's base.
    prism('N06_Papuca_REF',[(-16.5,41.4),(16.5,41.4),(10.6,51.3),(-10.6,51.3)],0,95)
    t=75-sqrt(22**2-8**2)
    prism('N06B_Veza_REF',[(-8,51.3),(8,51.3),(8,t),(0,53),(-8,t)],8,79,arcs={2:((0,75),-1),3:((0,75),-1)})
    # Thin flag is on the housing, outside of the pneumatic stroke.
    t=sqrt(22**2-5**2)
    prism('N08A_Drzac_REF',[(-5,t),(0,22),(5,t),(5,35.5),(-5,35.5)],58.5,65.5,arcs={0:((0,0),-1),1:((0,0),-1)})
    prism('N08_Zastavica_REF',g.rect(-4,35.5,4,40.5),59.5,115.5)
    prism('N09_Optika_REF',g.rect(-11,-11,11,11),-17,17)
    prism('N09B_Nosac_REF',[(-45,50),(48,50),(48,37),(124,37),(124,45),
                            (56,45),(56,58),(-45,58)],-7,7,axis=0)
    pipe('U01_Cev_32x1p5_R07',14.5,16,-408,0)
    rev('U02A_Kuciste_REF',[(14.5,0),(22,0),(22,79),(16,82),(14.5,82)])
    s=YPiece('U02B_Racva_REF')
    s.branch()
    save(s)
    rev('U03_Tri_Clamp_REF',[(14.5,90),(16,90),(16,REACH-43),(20.5,REACH-26),
                             (20.5,REACH-10),(25.25,REACH-5),(25.25,REACH),(19,REACH),(19,REACH-26),
                             (14.5,REACH-43)],Oblique)
    rev('U04_Kuciste_REF',[(14.5,173),(16,173),(16,181),(6,181),(6,176)])
    pipe('U05_Zaptivka_REF',3,6,176,181)
    prism('U07A_Most_REF',g.rect(-34,-18,34,18),181,193,holes=[(0,0,6)]+[(x,0,4.5) for x in [-27,27]])
    pipe('U06_Vodjica_REF',3.1,6,181,193)
    pipe('U07B_Stub_REF',0,4.5,181,249)
    holes4=[(x,y,2.75) for x in [-16.25,16.25] for y in [-16.25,16.25]]
    prism('U07C_Plate_REF',g.rect(-34,-28,34,28),241,249,holes=[(0,0,8.5)]+[(x,0,4.5) for x in [-27,27]]+holes4)
    # Schematic envelope only. The moving member is reduced above coupling.
    prism('P01_Cilindar_REF',g.rect(-25,-25,25,25),249,305,holes=[(0,0,6.2)]+holes4)
    pipe('P01B_Klipnjaca_REF',0,6,214,275)
    rev('U08_Spojnica_REF',[(3,206),(9,206),(9,222),(6,222),(6,214),(0,214),(0,210),(3,210)])
    s=g.Solid('P02_Pneumatika_REF')
    a,b=(25,0,0),(37,0,0)
    low,high=s.wall(a,b,6,True)
    il,ih=s.wall(a,b,3)
    s.plane((-1,0,0),[low,il],a)
    s.plane((1,0,0),[high,ih],b)
    save(s)
