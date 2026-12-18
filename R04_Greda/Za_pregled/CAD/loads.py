"""Agro-Chemie DC-001: reproducible first-pass beam and local load estimates (Python 3.9+).
Lengths mm, kg, N, N mm, MPa except where named otherwise. Only Python stdlib.
Run python loads.py; creates loads.json and proracun.txt next to the script.
"""
import math as m, json, pathlib
from dataclasses import dataclass
from functools import lru_cache
OUT=pathlib.Path(__file__).resolve().parent
g=9.81; E=193000.; G=74000.; den=8.0e-6
L=1900.; y0=-30.; yp=16.3; yt=54.; ztip=-505.
nom=[200.,500.,800.,1100.,1400.,1700.]
# Parameters for the design scenario, not customer specifications.
head=2.50; hose=0.80; az=3.; pull=20.; zload=140.
safety=3.; mu=0.15
def area(d): return m.pi*d*d*.25
@dataclass
class Part:
    name:str
    mass:float
    x:float
    y:float
    z:float
    length:float=0.
def centre(parts):
    M=sum(p.mass for p in parts)
    return M,tuple(sum(getattr(p,n)*p.mass for p in parts)/M for n in 'xyz')
def station(top=head,flex=hose,wet=True):
    ctr=lambda v:sum(q[0]*q[v] for q in pp)/sum(q[0] for q in pp)
    pp=[(85*74,-11.5,-18),(-23*35,-42.5,-37.5),(-4*area(3.4),0,0),(-4*area(3.4),-40,0),(-2*area(5.5),0,-40)]
    pl=Part('Ploča nosača',sum(q[0] for q in pp)*7*den,ctr(1),27.5,ctr(2))
    # exact area of the split beyond the circular bore
    b=.3; r=16; dA=2*(b*m.sqrt(r*r-b*b)+r*r*m.asin(b/r))
    V=(62*46-area(32)-.6*62+dA)*30-2*(area(5)*22.7+area(5.5)*22.7)
    # In the axial model Z = 0 is at rail, station X = 0 at carriage.
    pts=[Part('CPC MR12WN',.065,0,yp,0),Part('Zimmer HK1200MW',.061,-40,19,0),pl,Part('Obujmica Ø32, par',V*den,0,54,-40),
         Part('Vijci ploče i obujmice, procena',.041,-4,43,-27),
         Part('Cev Ø32/29 × 513',513*(area(32)-area(29))*den,0,yt,-206.5),
         Part('Donja osovina R03 + produžetak do Z=155', (1410.039+600*area(6))*den,0,yt,-175),
         Part('Sedište + bloker R03',(9902.918+4953.144)*den,0,yt,-491),
         Part('Vođica i O-ring, procena',.003,0,yt,-486),
         Part('Gornja glava sa cilindrom i priključcima',top,0,yt,145),
         Part('Pokretni deo punog creva',flex,0,yt,185)]
    if wet: pts.append(Part('Proizvod u cevi + rezerva od 20 ml',513*(area(29)-area(6))*1e-6+.020,0,yt,-216))
    return pts
def frame(H,t):
    B=60; A=B*H-(B-2*t)*(H-2*t)
    iy=(B*H**3-(B-2*t)*(H-2*t)**3)/12
    iz=(H*B**3-(H-2*t)*(B-2*t)**3)/12
    am=(H-t)*(B-t); J=4*am**2*t/(2*(H+B-2*t))
    q=[Part('Kutijasti profil',A*1880*den,950,-30,0,1880),
       Part('Krajnje ploče 2×10',(H*B-4*area(8))*10*den,5,-30,0,10),
       Part('Krajnje ploče 2×10',(H*B-4*area(8))*10*den,1895,-30,0,10),
       Part('Montažna letva',den*10*(1840*40-44*area(4)-6*area(5)),950,5,0,1840),
       Part('Vijci šina, procena',44*.002,950,10,0,1760)]
    for x in [500,1400]:q.append(Part('Šine CPC 2×880',.88*1.472,x,14.25,0,880))
    for x in [50,950,1850]:q.append(Part('Graničnici sa vijcima',den*(16*28-2*area(5.5))*27+2*.006,x,23.5,0))
    return q,iy,iz,J,am
def ramp(x,n):return x**n if x>0 else 0.
def solve(sources, EI, bend=True, couples=()):
    # Simple supports or torsion restrained at either end. Macaulay brackets.
    # load list (Q, centroid, length): Q is N for bend, N*mm for twist.
    ra=sum(Q*(1-a/L) for Q,a,l in sources)+sum(C/L for C,a in couples)
    rb=sum(Q for Q,a,l in sources)-ra
    def raw(x):
        acc=ra*x**3/6 if bend else ra*x
        for Q,a,l in sources:
            if l:
                n=4 if bend else 2
                acc-= Q*(ramp(x-a+l/2,n)-ramp(x-a-l/2,n))/(l*(24 if bend else 2))
            else:acc-=Q*(ramp(x-a,3)/6 if bend else max(x-a,0))
        if bend: acc-=sum(c*ramp(x-a,2)/2 for c,a in couples)
        return acc
    end=raw(L)
    if not bend:assert abs(end)<.001
    def defl(x):return (raw(x)-end*x/L)/EI
    def moment(x):
        ans=ra*x if bend else ra
        for Q,a,l in sources:
            if l:
                if bend: ans-=Q*(ramp(x-a+l/2,2)-ramp(x-a-l/2,2))/(2*l)
                else:ans-=Q*max(0.,min(1.,(x-a)/l+.5))
            elif x>=a:ans-=Q*(x-a) if bend else Q
        if bend: ans-=sum(c for c,a in couples if x>=a)
        return ans
    grid=list(range(1901))
    d,x=max((abs(defl(x)),x) for x in grid)
    m0=max(abs(moment(x)) for x in grid)
    if not bend:m0=max(abs(ra),abs(rb),m0)
    assert abs(moment(L)-(0 if bend else -rb))<1.e-4
    slope=max(abs(defl(i+1)-defl(i)) for i in [0,1899]) if bend else 0.
    return d,x,m0,ra,rb,slope
def scenario(H=100,t=2,top=head,flex=hose,acc=az,F=pull,X=nom,wet=True):
    fp,iy,iz,J,am=frame(H,t);st=station(top,flex,wet)
    s,c=centre(st);M,C=centre(fp+[Part('DC',s,x+c[0],c[1],c[2]) for x in X])
    gain=g+acc; n=len(X)
    V=[(p.mass*gain,p.x,p.length) for p in fp]+[(s*gain,x+c[0],0) for x in X]+[(F,x,0) for x in X]
    Y=[(F,x,0) for x in X]
    T=[(p.mass*gain*(p.y-y0),p.x,p.length) for p in fp]+[(s*gain*(c[1]-y0)+F*((yt-y0)+zload),x,0) for x in X]
    def bends(Q,I,a):return [solve(Q,E*I,True,[(sign*F*a,x) for x in X]) for sign in [-1,1]]
    vv=bends(V,iy,zload); yy=bends(Y,iz,yt-y0)
    ua=lambda l,k:max(abs(e[k]) for e in l)
    w=ua(vv,0);lat=ua(yy,0)
    th,tx,mx,tl,tr,_=solve(T,G*J,False)
    sigma=ua(vv,2)*H/2/iy+ua(yy,2)*30/iz+n*F/(60*H-(60-2*t)*(H-2*t))
    tau=mx/(2*am*t)
    # Include both radial directions; HK alone takes Fx, its reaction effects included.
    # xp = 0, yp near race, zp = 0. Small displaced HK and mass produce bending.
    Mx=(sum(abs(p.y-yp)*p.mass for p in st)*gain+F*(abs(yt-yp)+zload))/1000
    My=(sum(abs(p.x)*p.mass for p in st)*gain+F*zload)/1000
    Mz=F*abs(yt-yp)/1000
    Fz=s*gain+F;P=Fz+F
    ratio=P/6015+Mx/75.5+My/30.4+Mz/30.4
    mTube=sum(p.mass for p in st[5:])
    axial=mTube*gain+F
    return dict(H=H,t=t,rhs=fp[0].mass,fixed=centre(fp)[0],station=s,nozzle=mTube,cg_station=c,mass=M,cg=C,Iy=iy,Iz=iz,J=J,vertical_force=M*gain+n*F,vertical_left_max=ua(vv,3),vertical_right_max=ua(vv,4),w_mm=w,lateral_mm=lat,rot_end_rad=ua(vv,5),tip_x_mm=ua(vv,5)*abs(ztip)+ua(yy,5)*(yt-y0),twist_deg=m.degrees(th),torsion_Nm=mx*.001,tip_torsion_mm=th*abs(ztip),tip_y_total_mm=lat+th*abs(ztip),vertical_nozzle_mm=w+th*(yt-y0),normal_mpa=sigma,tau_mpa=tau,vm_mpa=m.hypot(sigma,m.sqrt(3)*tau),cpc_Fz=Fz,cpc_Fy=F,cpc_equiv_force=P,Mx=Mx,My=My,Mz=Mz,individual_force=6015/P,individual_M=min(75.5/Mx,30.4/My,30.4/Mz if Mz else 1e6),combined_screen=1/ratio,HK_reserve=150/F if F else None,HK_required=F*safety,collar_Fz=axial,collar_N_req=axial*safety/mu,collar_N_req_lowmu=axial*safety/.08)
def run():
    q=station(); fr=frame(100,2)[0]
    parts={}
    for p in fr:parts[p.name]=parts.get(p.name,0)+p.mass
    scenarios=dict(base=scenario(),light=scenario(80,2),thick=scenario(100,3),gravity=scenario(acc=0,F=0),accel=scenario(F=0),
                   packed=scenario(X=[450.,650.,850.,1050.,1250.,1450.]),
                   heavy=scenario(top=3.5,flex=1.2,acc=5.,F=40.))
    result=dict(scenarios=scenarios,station_breakdown={p.name:p.mass for p in q},structure=parts)
    (OUT/'loads.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
    for k,v in scenarios.items(): print(k,{j:round(v[j],4) for j in ('mass','w_mm','twist_deg','tip_y_total_mm','combined_screen')})
    return result

def describe(res):
    lines=[]
    def put(t=''):
        lines.append(t)
    S=res['scenarios']; b=S['base']; H=S['heavy']; l=S['light']; t=S['thick']; gr=S['gravity']; pa=S['packed']
    put("""OMNI PROJEKT     |     AGRO-CHEMIE     |     DC-001 / Greda R04     |     17.12.2026.
PRELIMINARNI PRORAČUN POKRETNOG SKLOPA
Šest mesta. Za pregled konstrukcije. Nema odobrenja za izradu ili izbor pogona.

1   Zaključak za konstrukcioni pregled""")
    put(f"""Predlog za dalje ispitivanje je profil 100 × 60 × 2 mm sa 100 mm po visini.
U odnosu na zid 3 mm masa pada za {t['mass']-b['mass']:.2f} kg uz povećanje ugiba od {b['w_mm']-t['w_mm']:.3f} mm.
Profil 80 × 60 × 2 mm štedi još {b['mass']-l['mass']:.2f} kg, a ugib raste za {(l['w_mm']/b['w_mm']-1)*100:.0f} %.
Za izbor 2 mm presudni su ravnost posle zavarivanja letve, lokalna krutost
i krutost oslonaca. Merodavno odstupanje nivoa tek treba usaglasiti. Ako bi
granica bila 0,50 mm, gušći raspored od 200 mm već daje {pa['w_mm']:.3f} mm
ugiba ose. Kod manjih formata ponoviti proračun sa stvarnim X koordinatama.
Deblji profil smanjuje ugib, ali ne rasterećuje kolica od sile creva.

2   Ulazne vrednosti i masa

Smer X je duž grede od levog kraja. Prednje lice profila je Y=0,
ose dozirnih cevi Y=54, osa šine Z=0. Smerovi +Y ka cevima i +Z nagore.
Ose kanistera su na {', '.join(str(int(k)) for k in nom)} mm. Nosači su podešeni pre punjenja.
Pretpostavke za metal su gustina 8.000 kg/m³, E 193 GPa i G 74 GPa.
Uzete su idealne ravne stranice bez zaobljenja profila. Masa šine i kolica
uzeta je iz kataloga. Navojne rupe računaju se po nominalnom omotaču,
a masa sitnog pribora je procenjena. Meriti stvarne mase pre izbora serva.

Delovi koji se ne pomeraju po X, ali se podižu zajedno sa gredom""")
    for name,mass in res['structure'].items():put(f"  {name:<49} {mass:7.3f} kg")
    put(f"  {'Ukupno greda sa šinama i graničnicima':<49} {b['fixed']:7.3f} kg")
    put("\nJedno dozirno mesto")
    for name,mass in res['station_breakdown'].items():put(f"  {name:<49} {mass:7.3f} kg")
    put(f"  {'Ukupno jedno mesto':<49} {b['station']:7.3f} kg")
    put(f"""
Ukupno za šest napunjenih mesta sa gredom   {b['mass']:.2f} kg.
Težište sklopa (X, Y, Z)   ({b['cg'][0]:.1f}, {b['cg'][1]:.1f}, {b['cg'][2]:.1f}) mm.
Težište jednog mesta u odnosu na X ose cevi, Y i Z u sistemu grede
({b['cg_station'][0]:.1f}, {b['cg_station'][1]:.1f}, {b['cg_station'][2]:.1f}) mm.
Procena je za zatvoren ventil. Hod menja položaj malog dela mase.
Masa pokretnog dela budućeg vertikalnog mehanizma nije uključena.

Ulazni budžet po mestu iznosi {head:.2f} kg za celu gornju glavu sa cilindrom,
priključcima i spojnicom, sa težištem Y=54, Z=145 mm. Za pokretni deo punog
creva usvojeno je {hose:.2f} kg pri Y=54, Z=185 mm. To su procene za proračun
opterećenja, ne svojstva izmerena iz STEP datoteke. Osovina se za procenu
mase završava na Z=155 mm. Proizvod je procenjen na 1 kg/L u prstenastom
kanalu Ø29/6 dužine 513 mm, sa još 20 ml u donjem delu. Napunjenost je
uzeta za svih šest pozicija. Masu dodatne tečnosti u glavi uključiti u
konačan budžet. Formula za osetljivost je Δm = 6 × Δm po mestu.

3   Opterećenja i oslonci

Greda dužine 1.900 mm oslonjena je na krajevima, bez momenta savijanja na
osloncima i sa sprečenim uvrtanjem oba kraja. Pretpostavljena osa oslonaca
je sredina preseka, Y=−30 i Z=0. Efektivni raspon modela uključuje ploče
na oba kraja. Izračunata krutost je samo krutost zatvorenog profila.
Zavarena letva i šine dodaju masu, njihova krutost je izostavljena.

Projektni primer koristi aZ={az:.1f} m/s² pri polasku nagore ili kočenju nadole,
g+aZ={g+az:.2f} m/s². Dodatna elastična sila creva po mestu ima komponente
|Fx|, |Fy|, |Fz| po {pull:.0f} N, odnosno rezultantu {pull*m.sqrt(3):.1f} N na Y=54 i Z={zload:.0f} mm.
To nisu težine creva. Komponente su probne sile od savijanja, zatezanja i
vođenja cevi na priključku. Vertikalna komponenta deluje nadole. Za
uvrtanje se uzima smer Fy koji povećava moment. Za savijanje se posmatraju
oba zajednička smera Fx. Ovo je pregled unapred definisanih kombinacija,
bez potrage za apsolutnim maksimumom svih mogućih slobodnih položaja.

Scenariji za glavni profil
G      pune cevi u polju sile teže, bez dodatnih sila creva.
A      G sa ubrzanjem 3 m/s², bez dodatnih sila creva.
R      A sa dodatnim silama creva od po 20 N po osi.
P      R sa osama na 450, 650, 850, 1050, 1250, 1450 mm. Primer manjeg formata.
T      3,5 kg gornje glave, 1,2 kg punog creva, 5 m/s², 40 N po osi po mestu.
T je test osetljivosti, ne poznato najveće opterećenje ni udar u graničnik.

4   Model savijanja i uvrtanja

Za visinu H, širinu B i debljinu t koristi se
Iy = [B H³ − (B−2t)(H−2t)³] / 12. Za Iz menjaju se mesta H i B.
J ≈ 4 Am² t / [2(H+B−2t)], gde je Am=(H−t)(B−t).
Za 100 × 60 × 2 su Iy={b['Iy']:.0f}, Iz={b['Iz']:.0f} i J≈{b['J']:.0f} mm⁴.

Model koristi Euler–Bernoulli jednačinu EI w''=M. Opterećenja od mase
profila, letve, ploča i šina su raspodeljena duž odgovarajućih intervala.
Graničnici i stanice su koncentrisani, stanice u težištu. Dodatne sile
creva deluju u osi stanice. Koncentrisani spregovi Fx × Z i Fx × (Y+30)
učestvuju u dve ravni. Analitička integracija sa uslovom nultog ugiba na
krajevima koristi korak od 1 mm za pronalaženje ekstrema. Uvrtanje je
računato iz GJ θ'=T, sa θ(0)=θ(L)=0. Moment po stanici sadrži njen
vertikalni teret puta krak od centra profila, plus |Fz| × 84 i |Fy| × {zload:.0f}.
Dodat je i ekscentricitet letve, šina, graničnika i pribora.

Profil      slučaj    kg     Fz [N]  wZ [mm]  θ [°]   wY [mm]  ΔY vrha* [mm]""")
    for name,k in [('base','R'),('light','R'),('thick','R'),('gravity','G'),('accel','A'),('packed','P'),('heavy','T')]:
        v=S[name]; nm=f"{v['H']}×60×{v['t']}"
        put(f"{nm:<13} {k}    {v['mass']:6.2f}   {v['vertical_force']:7.1f}   {v['w_mm']:6.3f}  {v['twist_deg']:7.4f}   {v['lateral_mm']:6.3f}        {v['tip_y_total_mm']:6.3f}")
    put(f"""
* Zbir najvećeg bočnog ugiba i 505 |θ| sa θ u radijanima za zatvoreni vrh.
U R uvrtanje doprinosi {b['tip_torsion_mm']:.3f} mm. Vertikalna promena u osi mlaznice
sa dodatkom 84 |θ| je do {b['vertical_nozzle_mm']:.3f} mm. Nagib grede na krajevima u
osnovnom rasporedu je oko {b['rot_end_rad']*1000:.3f} mrad, pa je orijentacioni pomak po X
od nagiba u obe ravni do {b['tip_x_mm']:.3f} mm. To nije ukupna greška centriranja.
Uračunati i zazore, obujmice, prave mere grla, grešku stopiranja i kretanje
kanistera, elastičnost gornjeg sklopa i oslonaca.

U R statički ekvivalent vertikalne pogonske sile je {b['vertical_force']:.1f} N, u T {H['vertical_force']:.1f} N.
Pojedinačni maksimum reakcije levog i desnog oslonca u R je oko
{b['vertical_left_max']:.1f} i {b['vertical_right_max']:.1f} N pri različitim smerovima Fx. Najveći torzioni
moment je {b['torsion_Nm']:.2f} Nm. Procena normalnog napona od savijanja i uzdužne
sile je {b['normal_mpa']:.2f} MPa, smicanja od torzije T/(2 Am t) oko {b['tau_mpa']:.2f} MPa.
Zbirni pokazatelj √(σ²+3τ²) iz tih komponenti iznosi {b['vm_mpa']:.2f} MPa.
Nisu provereni lokalni naponi, zavari, smicanje od poprečne sile, izvijanje
zidova, zamor, sopstvene frekvencije, trzaj i otkaz jednog oslonca.
Za izbor pogona dodati sopstvenu masu pogona u pokretu, trenje i efikasnost.
""")
    put(f"""5   Kolica CPC MR12WN SU

CPC MR, PDF 22, štampane strane 38–39, navodi C₀=6.015 N, C100B=3.233 N,
Mr₀=75,5 Nm oko X, My₀=30,4 Nm oko Y i Mp₀=30,4 Nm oko Z u montaži na
prednjoj vertikalnoj ravni. Pretpostavljena rezultujuća osa staza je na
Y=16,3 mm od lica profila. Razlika Y do cevi je 37,7 mm.
Na kolica je prenet sav teret jednog mesta i svi momenti. Stega prima
samo uzdužnu silu. U R je Fz={b['cpc_Fz']:.1f} N, Fy={b['cpc_Fy']:.1f} N. Procena P je zbir
apsolutnih poprečnih komponenti. Za momente su sabrani apsolutni doprinosi
pojedinačnih ekscentriciteta. Uključeno je dejstvo sila creva na priključku.

Slučaj     P [N]    Mx [Nm]   My [Nm]   Mz [Nm]   C₀/P   min(M₀/M)   K""")
    for name,k in [('gravity','G'),('base','R'),('heavy','T')]:
        v=S[name]
        put(f"  {k}       {v['cpc_equiv_force']:6.1f}     {v['Mx']:6.2f}    {v['My']:6.2f}    {v['Mz']:6.2f}   {v['individual_force']:6.1f}      {v['individual_M']:5.1f}   {v['combined_screen']:5.2f}")
    put(f"""
Pojedinačne rezerve su osnovni kataloški pokazatelji. Za kombinaciju koristimo
K = 1 / (P/C₀ + |Mx|/Mr₀ + |My|/My₀ + |Mz|/Mp₀).
K je naša preliminarna provera sabiranjem iskorišćenja, ne propisana CPC
formula za tri momenta. Referentni cilj K≥3 je izbor za razradu. U T je K
ispod cilja. Pre pojačavanja kolica proveriti rasterećenje creva na gredi.
Pri ručnom pomeranju CPC za Mp i My jednog bloka navodi okvirno 10–30 %
statičkih vrednosti za gladak hod, zavisno od prednaprezanja. Donja granica
za orijentaciju je 3,04 Nm. Ručno pomerati hvatanjem blizu kolica. Već
10 N bočno na vrhu ispod grede stvara oko 5,05 Nm. Proveriti ponašanje
pri stvarnim silama creva, prednaprezanje, podmazivanje i vijke. Vek trajanja
nije izračunat jer broj i hod promena formata nisu poznati.

6   Zaključavanje po X i osiguranje cevi po Z

HK1200MW, Zimmer PDF 2, navodi silu držanja 150 N i moment ručnog vijka
0,35 Nm. Za proveru se ne koristi teorijskih 188 N. Radni uslov je
učvršćena stanica u mirovanju po X. Vertikalno ubrzanje na horizontalnoj
šini ne stvara direktnu uzdužnu silu. Ako je šina nagnuta, dodati komponentu
m(g+aZ) sin α, zatim silu usled poprečnih udara i stvarnu silu creva.
Za rezervu {safety:.0f} cilj je {b['HK_required']:.0f} N u R i {H['HK_required']:.0f} N u T, a granica spoljne sile po X uz
istu rezervu je {150/safety:.0f} N. Odnos 150/Fx je {b['HK_reserve']:.2f} u R i {H['HK_reserve']:.2f} u T. Proveriti
na stvarnoj šini i stvarnom mazivu, uz uticaj pranja i kontaminacije.
Stega nije kočnica za pokret. Oslobađa se tek kada je pogon obezbeđen.

Za obujmicu Ø32 vertikalni teret ispod prihvata u R je {b['collar_Fz']:.1f} N.
Obuhvaćeni su glava, crevo, sadržaj, cev i unutrašnji delovi. Ako se
oslonac zasniva na trenju, potreban zbir normalnih sila je N ≥ 3 Fz/μ.
Probno μ=0,15 zahteva {b['collar_N_req']:.0f} N, a μ=0,08 zahteva {b['collar_N_req_lowmu']:.0f} N.
U T su odgovarajuće vrednosti {H['collar_N_req']:.0f} i {H['collar_N_req_lowmu']:.0f} N. To nisu sile
po vijku ili preporučeni momenti pritezanja. Utvrditi odnos normalnog
pritiska i stezanja vijaka, lokalnu ovalizaciju cevi debljine 1,5 mm,
otpornost na klizanje i obrtanje pri mokrom stanju. Razmotriti pozitivan
aksijalni oslonac na glavi, kako ceo sklop ne bi zavisio od trenja.

7   Ograničenja i sledljivost

Masa nije izmerena. Model proračuna koristi idealne oštre uglove i zbirnu
procenu vijaka. Zaobljenjima R4/R2 na profilu 100 × 60 × 2 odgovara oko
9,23 kg po CAD geometriji prema 9,385 kg u proračunu. Zaobljenja utiču i
na krutost. Kataloška masa šina daje 2,591 kg za par. Budžet gornje glave
i creva ima znatno veći uticaj od razlike profila. Priključak je u CAD
modelu na Z=80 mm. U proračunu opterećenje creva deluje na Z=140 mm radi
ispitivanja većeg kraka. Potvrditi stvarni položaj i sile priključka.
Nisu obuhvaćeni nepoznati hidraulički potisak na kolenima i spojevima,
vodeni udar, naslanjanje cevi na ambalažu, vanredni sudar i intervencije
rukovaoca. Pri izboru creva proveriti radijus savijanja i sile na svim
visinama i krajnjim širinama. Za konačne reakcije ponoviti sa stvarnim
osloncima, težištima i profilom ubrzanja. CPC i Zimmer su predlog za
nabavku. Ponuda 181e/26 str. 24 navodi INA ili SKF.

Izvori
• Ulaz / 04_Katalozi / CPC_MR.pdf, PDF 7, 9, 10 i 22
  https://chieftek.com/wp-content/uploads/2025/12/MR_en.pdf
• Ulaz / 04_Katalozi / Zimmer_HK1200MW_CPC_MR12WN.pdf, PDF 2
  https://www.zimmer-group.com/swk-datasheet/CPC-MR-WMRU-W-12-MR-WN-HK1200MW-EN.pdf
• MIT 16.20, Module 6, torsion of thin hollow cross-sections
  https://web.mit.edu/16.20/homepage/6_Torsion/Torsion_files/module_6_no_solutions.pdf
• DC-001 R03, Topology.txt i dimenzije radne konstrukcije R04.

Ponoviti izvršavanjem python loads.py. Skripta upisuje loads.json i
proracun.txt u sopstveni folder. Rezultati su preliminarni.""")
    import re
    text='\n'.join(lines)
    text=re.sub(r'(?<=\d)\.(?=\d)',',',text)
    text=text.replace('8,000 kg/m³','8 000 kg/m³').replace('1,900 mm','1 900 mm').replace('6,015 N','6 015 N').replace('3,233 N','3 233 N').replace('16,20','16.20').replace('17,12,2026','17.12.2026')
    (OUT/'proracun.txt').write_text(text+'\n', encoding='utf-8-sig')
if __name__=='__main__':
    describe(run())

