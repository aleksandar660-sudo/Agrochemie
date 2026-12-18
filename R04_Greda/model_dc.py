"""DC-001 R03: lower section only. All dimensions mm; axial datum z=0 at closed tip.
The rod is intentionally cut off above the guide. The 450 mm mount dimension
is NOT the finished rod length. The 10 mm opening is illustrative.
The M4 pair is represented by matching major-diameter envelopes, not threads.
The seal groove is experimental. The guide lacks an upper retainer.
"""
from step_dc import *
from math import *
from pathlib import Path
RING_ID=21.89;CS=2.62
MOUTH_D=25.63;WIDTH=2.15;DEPTH=2.10;SIDE=60
R_LIP=.20;R_FLOOR=.4
DOPEN=10.
ROD_END=60.
SEAT=[(11,7),(15,3),(16,3),(16,42),(14.5,42),(14.5,35),(14.05,34),(14.05,23),(12.5,23),(12.5,16),(11,9)]
GUIDE_R=[3.1,5.,12.5,14.]
GUIDE_Z=[23.,29.]
SPOKE_DEG=15
BOSS=14.5
PILOT_DEPTH=3.5; PILOT_LEN=2.5
THREAD_DEPTH=9.; END_DEPTH=8.5
DRILL_D=3.3;DRILL_DEPTH=11.5;POINT_ANGLE=118.
FLOOR=BOSS-DRILL_DEPTH-DRILL_D/2/tan(radians(POINT_ANGLE/2))
def rod():
    return [(0,ROD_END),(3,ROD_END),(3,BOSS),(2.49,BOSS),(2.49,BOSS-PILOT_LEN),(2,BOSS-PILOT_LEN),(2,BOSS-END_DEPTH+.3),(1.7,BOSS-END_DEPTH),(0,BOSS-END_DEPTH)]
def edge_path(p,arcs=None,dz=0):
    arcs=arcs or {}
    def move(t):return (t[0],t[1]+dz)
    segs=[(move(u),move(v),move(arcs[i]) if i in arcs else None) for i,(u,v) in enumerate(pairwise(p+[p[0]]))]
    if sum(u[0]*v[1]-u[1]*v[0] for u,v,_ in segs)<0:segs=[(v,u,a) for u,v,a in segs[::-1]]
    return segs
def tr(u,v):
    return MOUTH_D/2+(u-v)/sqrt(2),18-MOUTH_D/2-(u+v)/sqrt(2)
def poppet(dz=0):
    p=[(0,FLOOR),(DRILL_D/2,BOSS-DRILL_DEPTH),(DRILL_D/2,BOSS-THREAD_DEPTH),(2,BOSS-THREAD_DEPTH),(2,BOSS-PILOT_DEPTH),(2.5,BOSS-PILOT_DEPTH),(2.5,BOSS),(5,BOSS),(5,BOSS-1),(9,9)]
    a=WIDTH/2;b=a+DEPTH/tan(radians(SIDE));slope=1/tan(radians(SIDE/2))
    arcs={}
    for sign in [-1,1]:
        def profile(u,v):return tr(sign*u,v)
        # Define right-hand arcs, mirrored in u to form left-hand side.
        items=[(a+R_LIP*slope,R_LIP,R_LIP,-90,-270+SIDE),(b-R_FLOOR*slope,DEPTH-R_FLOOR,R_FLOOR,SIDE-90,90)]
        if sign==1:items=[(x,y,r,t,f) for x,y,r,f,t in items[::-1]]
        for x,y,r,start,end in items:
            point=lambda ang: profile(x+r*cos(radians(ang)),y+r*sin(radians(ang)))
            p.append(point(start));arcs[len(p)-1]=profile(x,y);p.append(point(end))
    p.extend([(15,3),(15,1),(14,0),(0,0)])
    return edge_path(p,arcs,dz)
def ring(dz=0):
    r=(RING_ID+CS)/2
    z=18-r-sqrt(2)*(DEPTH-CS/2)
    p=[(r+CS/2*cos(t*pi/2),z+CS/2*sin(t*pi/2)) for t in range(4)]
    return edge_path(p,dict.fromkeys(range(4),(r,z)),dz)
def shapes(lift):
    return {'01_BLOKER':poppet(-lift),'02_OSOVINA_DETALJ':edge_path(rod(),dz=-lift),'03_SEDISTE':edge_path(SEAT),'04_VODJICA':None,**({'05_O_RING_2118':ring(-lift)} if lift else {})}
def make(path,parts):
    st=Step(path.stem)
    for name,shape in parts.items():
        if shape is None:st.spider(name,GUIDE_R,*GUIDE_Z,SPOKE_DEG)
        else:st.revolve(name,shape)
    st.export(path)
def run():
    root=Path('R03');root.mkdir(exist_ok=True)
    opened=shapes(DOPEN)
    make(root/'DC-001_Donji_sklop_R03.stp',opened)
    make(root/'DC-001_Zatvoreno_bez_prstena_R03.stp',shapes(0))
    for name,shape in opened.items():make(root/(name+'.stp'),{name:shape})
if __name__=='__main__':run()

