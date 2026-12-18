"""DC-001/R04. Translation-only envelope checks for a beam with six stations.
Python 3.10+, NumPy, interference.py and check_parts.py. Run in R04_Greda.
All lengths in mm. Guard values are concept assumptions used for this screen.
"""
from pathlib import Path
from itertools import combinations
import json, math, numpy as np
from interference import Body
root=Path(__file__).resolve().parent
rows=json.loads((root/'placements.json').read_text(encoding='utf-8-sig'))
sta=[{} for i in range(6)]
static={};cache={}
for fn,id_,off in rows:
    if fn not in cache:cache[fn]=Body(root/fn)
    b=cache[fn]
    p=np.stack([b.lo,b.hi])+off
    if id_.startswith('DC'):
        sta[int(id_[2:4])-1][id_[5:]]=p
    else:static[id_]=p
def cat(m,pref):return next(v for n,v in m.items() if n.startswith(pref))
base=np.array([cat(m,'U01')[:,0].mean() for m in sta])
assert len(rows)==275 and all(len(m)==36 for m in sta)
for x,m in zip(base,sta):
    for n,b in m.items():b[:,0]-=x
for m in sta[1:]:
    assert set(m)==set(sta[0]) and all(np.allclose(b,sta[0][n]) for n,b in m.items())
M=sta[0]
stops=sorted([v for k,v in static.items() if 'Granicnik' in k],key=lambda b:b[0,0])
rails=sorted([v for k,v in static.items() if k.startswith('G05_Sina')],key=lambda b:b[0,0])
assert len(stops)==3 and len(rails)==2
xmin=min(b[0,0] for b in M.values());xmax=max(b[1,0] for b in M.values())
assert (xmin,xmax)==(-54.,31.)
hk=cat(M,'HK');cpc=cat(M,'MR')
guard=2.;minimum=110.
def toolgap(x,y,b):
    dx=max(b[0,0]-x,x-b[1,0],0)
    dy=max(b[0,1]-y,y-b[1,1],0)
    return math.hypot(max(math.hypot(dx,dy)-4,0),max(30-b[1,2],0))
def fmt(x):return f'{x:.3f}'.rstrip('0').rstrip('.').replace('.',',')
def vect(xs):return ' / '.join(fmt(x) for x in xs)
def centered(p):return 950+(np.arange(6)-2.5)*p
L=[];say=L.append
say('OMNI PROJEKT   |   AGRO-CHEMIE   |   DC-001   |   R04')
say('Provera položaja šest glava i pristupa stezi   •   Sve mere su u mm.')
say('')
say('Opseg i kriterijumi')
say('Polazni sklop ima 275 pozicija iz placements.json. Svaka glava ima 36 delova.')
say('Tri glave po šini. Pomeranje je samo po X. Za proveru služe gabariti delova')
say('iz STEP datoteka, sa kataloškim dopunama za kolica i stegu. Provera se odnosi')
say('na izabrane položaje, bez creva, kablova, alata za ostale vijke i ruku operatera.')
say('Obuhvat glave u pravcu šine ide od X − 54 do X + 31. Kontrolni kriterijumi')
say('predloga su najmanje 2 do graničnika i korak najmanje 110 između susednih osa.')
say('Ove rezerve nisu potvrđene tolerancije proizvodnje niti odobrenje za rad.')
say('Sa rezervom od 2 opsezi osa iznose 114–909 i 1014–1809.')
say('Za simetričan raspored oko X = 950, X4 ≥ 1014 traži P ≥ 128, a X1 ≥ 114')
say('traži P ≤ 334,4. Pojedinačne granice nisu dozvola da se glave ukrste.')
say('')
say('Provera uspravnog alata')
say('Alat je cilindar Ø8 duž +Z od Z = 30, na X glave − 40 i Y = 21,65.')
say('Izuzet je sopstveni HK na koji alat naleže. Računa se najkraće rastojanje')
say('od cilindra do gabarita svih ostalih delova. Proverava se i pristup kod')
say('graničnika. Alat počinje 16 iznad graničnika (Z = 14). Sama ručica')
say('doseže Z = 30. Treba potvrditi stvarnu geometriju nastavka i rukohvata.')
say('U tabeli je uzet samo prav alat bez drške i bez pomeranja zavrtnja stege.')
say('')
say('Provera rasporeda')
say('Pritom „glave“ označava mehanički raspored, a „ambalaža“ samo tlocrt 300 × 300.')
say('Zazor G označava najmanje rastojanje do graničnika po X, S između glava po X,')
say('R koliko ostaje do kraja šine za kolica i stegu, A do uspravnog alata i')
say('K razmak između kanistera. Negativan K je preklapanje. Neophodan je stvarni')
say('crtež svakog formata, posebno širina, položaj grla, ručka i odstupanja.')
say('')
groups=[(f'P = {fmt(p)}',centered(p),True) for p in [128,150,200,250,300,310,334.4]]
groups.extend([('Naizmenično ±20',base+[-20,20,-20,20,-20,20],True),('P = 120',centered(120),False),('P = 350',centered(350),False),('Preblizu',np.array([200,280,800,1100,1400,1700]),False),('Korak 100',np.array([200,300,800,1100,1400,1700]),False)])
minTool=math.inf;minEnd=math.inf
for group,xs,expected in groups:
    dif=np.diff(xs);S=min(dif)+xmin-xmax
    G=R=math.inf
    for j,x in enumerate(xs):
        k=j//3
        G=min(G,x+xmin-stops[k][1,0],stops[k+1][0,0]-x-xmax)
        for b in (hk,cpc):R=min(R,x+b[0,0]-rails[k][0,0],rails[k][1,0]-x-b[1,0])
    tool=math.inf;stoptool=math.inf
    for j,x in enumerate(xs):
        px=x-40
        for n,b in static.items():
            gap=toolgap(px,21.65,b)
            tool=min(tool,gap)
            if 'Granicnik' in n:stoptool=min(stoptool,gap)
        for l,u in enumerate(xs):
            for n,b in M.items():
                if j==l and n.startswith('HK'):continue
                tool=min(tool,toolgap(px-u,21.65,b))
    good=G>=guard-1e-6 and S>0 and min(dif)>=minimum and R>=0 and tool>0
    assert bool(good)==expected,(group,G,S,R,tool)
    if good:
        minTool=min(minTool,tool);minEnd=min(minEnd,stoptool)
    K=min(dif)-300
    cans='preklapanje' if K<0 else ('dodir bez rezerve' if K==0 else 'odvojeni kanisteri')
    report='PROLAZI' if good else 'ODBIJENO'
    say(f'{group}    |    glave {report}    |    ambalaža 300 × 300, {cans}')
    say('   X = '+vect(xs))
    say('   '+'   '.join(k+' = '+fmt(v) for k,v in zip('G S R A K'.split(),[G,S,R,tool,K])))
    say('')
say('Najmanji zazor od cilindra alata u prihvaćenim položajima je '+fmt(minTool)+'.')
say('Najmanje rastojanje od tog alata do gabarita graničnika je '+fmt(minEnd)+'.')
say('Kod P = 128 i P = 334,4 preostaje samo 2 do graničnika. To su granični')
say('primeri, bez dodatne rezerve za odstupanja u sklopu. Naizmenično pomeranje')
say('za ±20 je mehanički primer. Daje najmanji korak 260, tj. preklapanje 40')
say('za širinu kanistera 300. Za P = 300 ostaje po 50 na krajevima grede,')
say('ali kanisteri se međusobno dodiruju. Za P = 334,4 gabariti kanistera')
say('izlaze po 36 izvan grede. Širinu transportera i radni razmak potvrditi.')
say('')
say('Uranjanje i zazor kanistera')
tip=cat(M,'01_')[0,2]; collar=cat(M,'N02')[0,2]
assert abs(tip+515)<1e-6 and abs(collar+55)<1e-6
z_top=tip+420
assert min(b[0,2] for n,b in M.items() if n.startswith(('N','HK','MR','Pre','Zad','CPC')))==collar
assert min(b[0,2] for b in static.values())>=collar
say('Pretpostavljen je centriran kanister 300 × 300 × 420 sa otvorom Ø48,')
say('osom grla na osi cevi i dnom bez ispupčenja. Gornja ivica je najviše')
say('420 iznad unutrašnjeg dna. Pri otvorenom ventilu vrh je na Z = −515,')
say('pri zatvorenom na −505, a donja ivica obujmice na −55. Pri najdubljem')
say('položaju uz zazor d od otvorenog vrha do dna, gornja ivica je najviše')
say('na Z = −95 − d. Ostaje najmanje 40 + d do obujmice. Na primer, za d = 5')
say('ostaje 45 do obujmice i 15 između zatvorenog vrha i dna. To je primer,')
say('a ne zadat radni zazor. Upravljačka sekvenca mora da sačuva prostor za')
say('otvaranje od 10 i stvarne tolerancije. Nominalni radijalni zazor Ø48/32')
say('iznosi 8. Potvrditi vrat, unutrašnje dno, eventualni otklon, ručku i vođenje.')
say('Pri manjim koracima provera ne važi za kanister širine 300. Za manje')
say('formate traže se dimenzije pripadajuće ambalaže i novi raspored.')
(root/'Provera_polozaja.txt').write_text('\n'.join(L)+'\n',encoding='utf-8-sig')
print('PASS',len(groups),'positions; tool',minTool,'end stop',minEnd,'vertical',collar-z_top)

