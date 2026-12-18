"""Kontrolni proračun. Preneta raspodela opterećenja R04, novi idealni oslonci.
Samo poređenje uticaja položaja veza. Pokrenuti iz raspakovanog paketa.
"""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0, str(Path(__file__).resolve().parent/'IZVORI'/'02_R04'))
import loads as r
def calc(a,b,p,dy):
    frame,I,_,J,_=r.frame(100,2)
    mass,c=r.centre(r.station())
    angles=[]
    X=[950+(k-2.5)*p for k in range(6)]
    # Osim dva slučaja iz R04 uključena je osetljivost na pomeraj težišta stanice po Y.
    vert=[(w.mass*12.81,w.x,w.length) for w in frame]+[(mass*12.81,x+c[0],0) for x in X]+[(20,x,0) for x in X]
    tor=[(w.mass*12.81*(w.y+30),w.x,w.length) for w in frame]+[(mass*12.81*(c[1]+dy+30)+20*(54+dy+30+140),x,0) for x in X]
    def solve(q,n,ei,sgn):
        t=6*20*140*sgn if n==3 else 0
        A=(sum(v*(b-x) for v,x,l in q)+t)/(b-a)
        B=sum(v for v,x,l in q)-A
        pos=lambda x:max(x,0)
        def w(x):
            y=sum(v*(pos(x-d+L/2)**(n+1)-pos(x-d-L/2)**(n+1))/((n+1)*L) if L else v*pos(x-d)**n for v,d,L in q)
            if t:y+=sum(n*t/6*pos(x-k)**(n-1) for k in X)
            return (A*pos(x-a)**n+B*pos(x-b)**n-y)/ei/(6 if n==3 else 1)
        u,v=w(a),w(b)
        if n==1:assert abs(v-u)<1e-9 # twist restrained at both supports
        return max(abs(w(x)-u-(v-u)*(x-a)/(b-a)) for x in range(1901)),A,B
    beams=[solve(vert,3,193000*I,sgn) for sgn in (-1,0,1)]
    twist=solve(tor,1,74000*J,0)[0]
    return max(w[0] for w in beams),max(max(w[1:]) for w in beams),twist*180/r.m.pi,twist*505
if __name__=='__main__':
    for a,b,p,dy in [(0,1900,300,0),(0,1900,200,0),(350,1550,300,0),(350,1550,200,0),(350,1550,300,21),(350,1550,200,21)]:
        print('oslonci/korak/pomeraj Y, |w| mm, max R N, uvijanje stepeni, pomeraj vrha mm:',a,b,p,dy,*[round(x,5) for x in calc(a,b,p,dy)])
