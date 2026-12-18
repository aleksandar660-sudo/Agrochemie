"""Nominal interference and geometry checks in the meridian. No load analysis."""
from model_dc import *
def sample(path,N=90):
    pts=[]
    for p,q,o in path:
        if o is None:pts.append(p);continue
        a,b=vec(o,p); x,y=vec(o,q)
        phi=atan2(a*y-b*x,a*x+b*y)
        for j in range(N):
            f=phi*j/N
            pts.append((o[0]+a*cos(f)-b*sin(f),o[1]+a*sin(f)+b*cos(f)))
    return pts
def run():
    section=sample(poppet(),180)
    tangent=ring()[0][-1]
    assert abs(pi**2*(RING_ID+CS)*CS**2/4-415.13146)<.0001
    def gap(a,b):
        u,v=vec(a,b);x,y=vec(a,tangent)
        t=min(1,max(0,(u*x+v*y)/(u*u+v*v)))
        return hypot(x-t*u,y-t*v)-CS/2
    assert min(gap(a,b) for a,b in pairwise(section+[section[0]]))>-1e-6
    print('PASS Free seal vs groove, open: tangent to groove floor')
    # Seat is outside r=11 and above z=18-r for 11 <= r <= 15.
    # Poppet exterior has no radius above 15; interpolate cut at r=11.
    cast=[]
    for a,b in pairwise(section+[section[0]]):
        if a[0]>=11:cast.append(a)
        if (a[0]-11)*(b[0]-11)<0:cast.append((11,a[1]+(b[1]-a[1])*(11-a[0])/(b[0]-a[0])))
    assert max(r for r,z in section)<=15
    for j in range(101):
        lift=DOPEN*j/100
        gapmin=min(18-r-z+lift for r,z in cast)
        assert abs(gapmin-lift)<1e-6
        assert max(z-lift for r,z in section)<GUIDE_Z[0]
        assert ROD_END-lift>GUIDE_Z[1]
        assert GUIDE_R[0]>max(r for r,z in rod())
    print('PASS Nominal metal profiles: 101 positions, 0 to 10 mm, centered rod. Seat contact at lift 0.')
    travel=(sum(tangent)+CS/sqrt(2)-18)
    assert abs(travel-(CS-DEPTH)*sqrt(2))<1.e-6 and DOPEN>travel
    print(f'PASS Free seal clears seat when open. First touch at axial distance {travel:.4f} mm from stop. No elastomer simulation.')
    assert 2<FLOOR<2.02 and PILOT_DEPTH>PILOT_LEN and THREAD_DEPTH>END_DEPTH
    print(f'PASS Bottom wall {FLOOR:.4f} mm. Extra tap depth {THREAD_DEPTH-END_DEPTH:.2f} mm. Envelope only.')
    assert 14.05>GUIDE_R[-1]>12.5
    print(f'PASS Guide to boss: {GUIDE_Z[0]-BOSS:.1f} mm minimum nominal axial gap. Guide seats on lower shoulder. Upper fixation unresolved.')
    for text,area in [('Tube',pi*(14.5**2-3**2)),('Guide windows',pi*(GUIDE_R[2]**2-GUIDE_R[1]**2)*(1-SPOKE_DEG/120)),('Throat around plain rod',pi*(11**2-3**2))]:
        print(f'{text}: {area:.3f} mm2 | {40000/60/area:.3f} m/s at illustrative 40 L/min')
    print('These cross sections do not establish valve flow capacity. No production approval.')
if __name__=='__main__':run()

