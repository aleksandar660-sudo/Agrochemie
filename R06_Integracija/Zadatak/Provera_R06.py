"""DC-001 • Provera lanca P04, primer za diskusiju. Python 3.9+, bez biblioteka.
Koordinate u mm od poda. d raste nadole. Pozitivni z odvaja glavu od oslonca.
Ulazi nepoznate geometrije su probni. Nema izvođenja komandi za pogon.
"""
import math
from pathlib import Path
import csv
TRAKA=800
PLOCA, DEB, DNO = 1200,20,80
H, R, HJ = 500,10,80
# Visina zatvorenog vrha iznad trake dole i N05 iznad šine
Q, ZN, H_RAD = 32,-55,450
# Provera prostornog omotača. Nisu mere stvarnog kanistera ili mašine.
B, E, Y_CEV, KY, H_MEH = 150,220,75,60,60
S=H+2*R
RISE={'A':0,'A1':390,'B':0}
C=PLOCA-DEB-DNO
J={'A':80+85+S+59+38.5+60, 'B':360+20+HJ/2}
J={'A':J['A'], 'A1':J['A'], 'B':J['B']}
D={'A':40,'A1':40,'B':100}
def calc(k,d,z=0,h=0):
    j=J[k]+R+d
    jar=PLOCA+RISE[k]-DEB-j
    sine=TRAKA+Q+H_RAD-ZN+H-d
    n05=sine+ZN
    vrh=n05-H_RAD+z-h
    return [j,jar,jar-HJ/2-DNO, j-RISE[k]-HJ/2-360, sine,n05,vrh,sine-50-PLOCA,sine-jar]
def run():
    print('R06 | d je spustanje od gornje radne tacke [mm].')
    rows=[]
    for k in J:
        need=J[k]+S+HJ/2+D[k]
        print(k,'H centralno potrebno / preostalo:',need,C+RISE[k]-need)
        for d in range(-R,H+R+1):
            a=calc(k,d)
            assert abs(a[-1]-calc(k,0)[-1])<1e-8
            assert abs(a[6]-(TRAKA+Q+H-d))<1e-8
            for z in (0,2,50):
                for h in (0,10,12):
                    st=calc(k,d,z,h)
                    assert st[:6]==a[:6] and abs(st[6]-a[6]-z+h)<1e-8
            rows.append([k,d,*a])
            if d in (-R,0,250,H,H+R):
                print(' d',d,' J, Zj, dno, caura, sina, N05, vrh, G01, Lref:',*a)
        print('Minimalna kota ploce kod pogona:',need+DEB+DNO,'maksimalna bocna kota iz omotaca G01:',calc(k,H+R)[4]-50-H_MEH)
    print('Y do G01 od obima stuba:', E-Y_CEV-60-25,'  do ambalaze od kucista:',E-KY-B)
    print('Z otvoren do trake na donjoj rezervi:',calc('B',H+R,0,12)[6]-TRAKA)
    F=105*(9.81+3)+120
    print('F, 1.5 F, n, T(eta 0.90) [N, N, rpm, Nm]',F,1.5*F,60*300/10, F*0.01/(2*math.pi*0.90))
    print('Sila izvijanja zglobno [N]', math.pi**2*193000*(math.pi*6**4/64)/602**2)
    for t in [0.05,0.1,0.11]:
        print('odziv s, put od kontakta, preostalo bez tolerancija [mm]',t,2+300*t+15,50-(2+300*t+15))
    print('Vreme punog brzog hoda:',500/300+300/3000)
    with Path(__file__).with_name('Hod_R06.csv').open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f, delimiter=';')
        wr.writerow('Varijanta d J_ispod_ploce_pogona Z_jaram Zazor_jaram_dno Zazor_jaram_caura Z_sina Z_N05 Z_vrh_zatvoren Zazor_G01_ploca L_ref_sina_jaram'.split())
        wr.writerows([[str(x).replace('.',',') for x in r] for r in rows])
if __name__=='__main__':
    run()
