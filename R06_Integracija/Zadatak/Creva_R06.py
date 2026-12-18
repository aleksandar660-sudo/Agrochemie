"""Prostorna kontrola probne petlje, DC-001 R06. Python 3.9+, standardna biblioteka.
Dimenzije u mm. Omotači nisu specifikacija kupovnog creva ili potpuna kontrola CAD sudara.
Pri pomeranju X zadnji priključci zadržavaju nominalne ose i zajedničku visinu.
"""
from math import pi, sin, cos, radians, hypot, sqrt,tan
from itertools import product
from csv import writer
from pathlib import Path
ANG=radians(60)
R, OD, R_TC, S, E, K, H=150,54,40,50,220,60,1590
Yfix=220-70-50*cos(ANG)-150*(1-sin(ANG))-300
Zfix=1850
L=50+150*pi/6+pi*150+600
def petlja(i,p,d,lift,e=E,r=R):
    x=950+(i-2.5)*p
    fx=950+(i-2.5)*300
    z0=1782-d+lift+140
    cy=e-70
    cz=z0+70*tan(ANG)
    y=cy-S*cos(ANG)-r*(1-sin(ANG))
    z=cz+S*sin(ANG)+r*cos(ANG)
    rad=hypot(x-fx,y-Yfix)/2
    straight=L-S-r*(pi/2-ANG)-pi*rad
    top=(straight+z+Zfix)/2
    # Donja granica razmaka do pune širine prepreke. Iskoristi Y do početka
    # gornjeg polukruga, Z iznad njega. Prava grana iza kape je iznad Zfix.
    bound=min(cy-R_TC-K,y-K-OD/2,top-H-OD/2,Zfix-H-OD/2)
    # Provera projekcije susednih petlji po X, bez pretpostavke o poklapanju Z.
    assert abs((top-z)+(top-Zfix)+pi*rad+S+r*(pi/2-ANG)-L)<1e-6
    return min(top-z,top-Zfix),min(rad,r),bound,top+rad+OD/2, (x,y),(fx,Yfix)
def point_to_segment(a,b,c):
    vx,vy=c[0]-b[0],c[1]-b[1]
    dx,dy=a[0]-b[0],a[1]-b[1]
    t=max(0,min(1,(dx*vx+dy*vy)/(vx*vx+vy*vy)))
    return hypot(dx-vx*t,dy-vy*t)
def distance(g,h):
    # U tlocrtu su svi polukrugovi duži između dve paralelne prave.
    # Njihov poredak na oba kraja je jednak pa nema ukrštanja segmenata.
    a,b=g[4:]
    c,d=h[4:]
    assert a[0]<c[0] and b[0]<d[0] and a[1]==c[1] and b[1]==d[1]
    # U03 i prvi luk idu od a odnosno c u +Y. Njihov razmak do
    # suprotne duži najmanji je na krajnjoj tački a odnosno c.
    return min(point_to_segment(a,c,d),point_to_segment(b,c,d),
               point_to_segment(c,a,b),point_to_segment(d,a,b))
def run():
    print('Dužina ose, Y fiksno, Z fiksno', L,Yfix,Zfix)
    out=[]
    for p in (300,240,200):
        a,b,c,high,sep=1e4,1e4,1e4,0,1e4
        for d in range(-10,511):
            for who,lift in [(-1,0)]+list(product(range(6),(2,50))):
                hoses=[petlja(i,p,d,lift if i==who else 0) for i in range(6)]
                for g in hoses:
                    a=min(a,g[0])
                    b=min(b,g[1])
                    c=min(c,g[2])
                    high=max(high,g[3])
                sep=min(sep,min(distance(hoses[i],hoses[j])-2*R_TC for i in range(5) for j in range(i+1,6)))
        out.append([p,a,b,c,high,sep])
        print('Korak, najkraći pravac, R min, donja granica do kape, Z max, donja granica u XY za obuhvat Ø80:',*[round(x,2) for x in out[-1]])
        assert min(a,b,c,sep)>0 and b>=R-1e-6
    # Mera Y krova i vertikalnih delova, sa +Y usmerenim ka transporteru.
    # P=200 i spoljne glave mogu imati X razliku prema fiksnom izlazu do 250.
    with Path(__file__).with_name('Creva_R06.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=writer(f,delimiter=';')
        w.writerow('P Pravac_min R_min Granica_do_kape Z_max Granica_u_XY'.split())
        for ln in out:w.writerow([str(round(v,4)).replace('.',',') for v in ln])
    print('Osetljivost projekcije na izbačaj i radijus prvog luka')
    for e,r in product([200,220],[150,200,250,300]):
        print(e,r, 'Y pre gornje petlje preko ivice kućišta:',round(e-70-25-r*(1-sin(ANG))-K-OD/2,2))
if __name__=='__main__': run()
