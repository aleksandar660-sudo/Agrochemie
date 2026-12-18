from math import *
from pathlib import Path
D=25.63; h=2.1; G=2.15; d=2.62; ID=21.89; R0=.2; R1=.4
def groove(angle=60,N=90):
    a=G/2; b=a+h/tan(radians(angle)); slope=1/tan(radians(angle/2))
    L=[]
    for x,y,r,u,v in [(-a-R0*slope,R0,R0,-90,90-angle),(-b+R1*slope,h-R1,R1,270-angle,90)]:
        for i in range(N+1):
            phi=radians(u+(v-u)*i/N)
            L.append((x+r*cos(phi),y+r*sin(phi)))
    return L+[(-x,y) for x,y in L[::-1]]
def volume(p):
    A=Q=0
    for (x,y),(u,v) in zip(p,p[1:]+p[:1]):
        q=x*v-y*u
        A+=q/2;Q+=q*(y+v)/6
    return abs(2*pi*(A*D/2-Q/sqrt(2)))
def v_ring(id,d):return pi**2*(id+d)*d*d/4
vr=v_ring(ID,d)
for angle in [66,60]:
    p=groove(angle); V=volume(p)
    print(angle,'V, Vr, fill, largest fill, min opening, b, min circle clearance, D',V,vr,100*vr/V,100*v_ring(ID+.25,d+.08)/V,G+2*R0*(1/tan(radians(angle/2))-1),G+2*h/tan(radians(angle)),min(hypot(x, y-(h-d/2))-d/2 for x,y in p),ID+d+sqrt(2)*(h-d/2))
