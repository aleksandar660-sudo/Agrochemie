"""DC-001 R07 | PG | Koncept za proveru, mm. Nije za izradu.

build_pg(out,d) vraca pojavljivanja pojedinacnih STEP delova u koordinatama
masine. Zajednicke delove pravi jednom. R04_Greda/gcad.py je zavisnost.
Za drugu vrednost d koristiti poseban izlaz zbog promene duzine meha.
Z01 se oslanja na dva lezaja, Z03 obuhvata G01 odozgo i od pozadi.
Donja papuca se skida sa prednje strane, bez prerade G01. Vijci Z03
su glatki omotaci navoja. Dokazati pritezanje, dosede i sve fiksacije.
Lezajevi, meh, spoj klipnjace, motor, remen i IMT su referentni oblici.
Unutrasnji delovi pogona, zatezac, zastite, servisni oslonac i ostatak
rama nisu obuhvaceni. Podna i noseca ploca su prostorne reference.
"""
from pathlib import Path
from gcad import Solid, Z, neg, rect, rounded


def build_pg(out: Path, d: float = 500.0) -> list:
    if not -10 <= d <= 510:
        raise ValueError("d mora biti izmedju -10 i 510 mm")
    out = Path(out)
    out.mkdir(exist_ok=True, parents=True)
    P, K, E = 1590., 390., 220.
    r = 1837. - d
    j = P - 20 - 852.5 - d
    b = r + K
    rear = E - 75 - 60
    arm = rear - 15
    bellows = b - 38 - (P + 9)
    assert bellows >= 60 and arm - 60 >= 10 and j - 40 - 80 >= 40
    assert j + 40 < P - 20 - 360
    assert abs(b - j - 1509.5) < 1e-7
    parts, files = [], {}

    def make(key, shape):
        obj = Solid('PG_' + key)
        shape(obj)
        path = out / ('PG_' + key + '.stp')
        obj.save(path)
        # gcad inherits historical revision tags, never edit R04 sources.
        body = path.read_text(encoding='ascii').replace('R04', 'R07').replace('PG_R07P_', 'PG_R03P_')
        path.write_text(body.replace('2026-12-17T20:00:00', '2026-12-18T00:00:00'), encoding='ascii')
        files[key] = path

    def use(key, x, y, z, tag=''):
        parts.append((files[key], 'PG_' + key + tag, (x, y, z)))

    def box(key, w, depth, height, holes=(), radius=0):
        p = (-w/2, -depth/2, w/2, depth/2)
        xy, arcs = rounded(*p, radius) if radius else (rect(*p), {})
        make(key, lambda s: s.prism(xy, 0, height, arcs=arcs, holes=holes))

    def ring(key, ro, length, ri=0):
        def form(s):
            a, h = (0,0,0), (0,0,length)
            l, u = s.wall(a, h, ro, True)
            il, iu = s.wall(a, h, ri) if ri else (None, None)
            s.plane(neg(Z), [l, il] if ri else [l], a)
            s.plane(Z, [u, iu] if ri else [u], h)
        make(key, form)

    def fastener(s):
        # M8x75 nominal, cap towards front (+Y), 15 mm in rear member of lower jaw.
        n = (0,1,0)
        a, f, h = (0,-75,0), (0,0,0), (0,8,0)
        lo, up = s.wall(a, f, 4, True)
        bot, top = s.wall(f, h, 6.5, True)
        socket = (0,4,0)
        il, iu = s.wall(socket, h, 3.4641016151, False, 6)
        s.plane(neg(n), [lo], a)
        s.plane(neg(n), [bot,up], f)
        s.plane(n, [top,iu], h)
        s.plane(n, [il], socket)

    # Fiksna referenca. Zavrsetak zida Y=60, dve rupe za osovine.
    holes = [(x,110,28) for x in (-600,600)]
    stud = [(x,y,4.5) for x in (-47,47) for y in (-40,40)]
    holes += [(c+x,110+y,t) for c in (-600,600) for x,y,t in stud]
    box('R03P_Ravna_ploca_REF',1610,340,20,holes,6)
    use('R03P_Ravna_ploca_REF',950,-110,P-20)
    box('REF_Dno',1610,340,16)
    use('REF_Dno',950,-110,64)
    box('REF_Bocni_oslonac',16,80,P-20-80)
    ring('Z01_WH50',25,b-j+78,14.85)
    ring('Z04_Kuciste',44,348,37.5)
    box('Z04_Privodna_prirubnica',116,110,12,[(0,0,37.5)] + stud,6)
    ring('Z05_KS50PP_REF',37.5,100,25.025)
    ring('Z06_Brisac_REF',40,9,25.15)

    def boot(s):
        # Promenljiv korak nabora, unutrasnja obvojnica R28. Jedno telo.
        a = (0,0,0)
        h = (0,0,bellows)
        il, iu = s.wall(a,h,28)
        old = None
        for i in range(17):
            p, q = (0,0,i*bellows/17), (0,0,(i+1)*bellows/17)
            lo, hi = s.wall(p,q,37 if i%2==0 else 31,True)
            if not i:
                s.plane(neg(Z), [lo,il], p)
            elif i%2:
                s.plane(Z, [old,lo], p)
            else:
                s.plane(neg(Z), [lo,old], p)
            old = hi
        s.plane(Z, [old,iu], h)
    make('Z07_Meh_REF',boot)

    # Jaram od dve suplje sekcije i tri obradjena bloka.
    def yoke(s):
        profile, curves = rounded(-38,-40,38,40,7)
        s.prism(profile,0,510,axis=0,arcs=curves,inside=rounded(-34,-36,34,36,3))
    make('Z02_Profil',yoke)
    box('Z08_Prihvat_osovine',90,86,80,[(0,0,25)])
    box('Z02_Centralni_blok',90,86,80,[(0,0,8)])
    use('Z02_Centralni_blok',950,0,j-40)

    # Visoki prihvat Z03. Ramena za cetiri vijka su van omotaca osovine.
    # Gornji vijci prolaze kroz 15 i ulaze 60 u prihvat. Zadnja strana prihvata
    # seze do Y=-42. Ostatak duzine izmedju kraja vijka i zadnje strane
    # u ovom konceptu je obuhvacena prolaznim nominalnim otvorom.
    boltxy = [(x,z) for x in (-31,31) for z in (-17,17)]
    def boss(s):
        p, arcs = rounded(-41,-42,41,arm,6)
        sh = [(0,4,(x,-42,z),(x,arm,z),4) for x,z in boltxy]
        s.prism(p,-38,38,arcs=arcs,holes=[(0,0,25)],sideholes=sh)
    make('Z03_Gornji_prihvat',boss)
    def hanger(s):
        yz = [(arm,-70),(rear,-70),(rear,50),(rear+60,50),
              (rear+60,62),(rear,62),(rear,K+38),(arm,K+38)]
        sh = [(7,5,(x,arm,K+z),(x,rear,K+z),4.5) for x,z in boltxy]
        sh += [(7,1,(x,arm,-60),(x,rear,-60),4) for x in (-31,31)]
        s.prism(yz,-49,49,axis=0,sideholes=sh)
    make('Z03_Spusteni_krak',hanger)
    make('Z03_Donja_papuca',lambda s: s.prism(rect(-49,-10,49,10),0,60,axis=1,
         holes=[(x,0,4.5) for x in (-31,31)]))
    make('Z19_M8x75_REF',fastener)
    for x,side in [(350,'_L'),(1550,'_D')]:
        use('REF_Bocni_oslonac',950+798*(-1 if x<950 else 1),-200,80,side)
        use('Z02_Profil',395 if x<950 else 995,0,j,side)
        use('Z08_Prihvat_osovine',x,0,j-40,side)
        use('Z01_WH50',x,0,j-40,side)
        use('Z04_Kuciste',x,0,P-380,side)
        use('Z04_Privodna_prirubnica',x,0,P-32,side)
        for t,name in [(310,'_dole'),(60,'_gore')]:
            use('Z05_KS50PP_REF',x,0,P-20-t-50,side+name)
        use('Z06_Brisac_REF',x,0,P,side)
        use('Z07_Meh_REF',x,0,P+9,side)
        use('Z03_Gornji_prihvat',x,0,b,side)
        use('Z03_Spusteni_krak',x,0,r,side)
        use('Z03_Donja_papuca',x,rear,r-60,side)
        for i,(dx,dz) in enumerate(boltxy):
            use('Z19_M8x75_REF',x+dx,rear,b+dz,side+'_g'+str(i+1))
        for dx in (-31,31):
            use('Z19_M8x75_REF',x+dx,rear+60,r-60,side+'_d'+str(dx+32))

    # Prenos sa dve remenice, osno rastojanje 160. Fiksni sklop ispod ploce.
    box('Z09_Plocica',122,268,12,[(0,80,10),(0,-80,10)],5)
    box('Z09_Bok',9,254,56)
    for z,tag in [(P-100,'_donja'),(P-32,'_gornja')]:
        use('Z09_Plocica',950,-80,z,tag)
    for dx,tag in [(-56.5,'_L'),(56.5,'_D')]:
        use('Z09_Bok',950+dx,-80,P-88,tag)
    ring('Z13_Remenica_REF',30,22,10)
    ring('Z13_Osovina_REF',10,80)
    for y,tag in [(0,'_IMT'),(-160,'_servo')]:
        use('Z13_Remenica_REF',950,y,P-71,tag)
        use('Z13_Osovina_REF',950,y,P-100,tag)
    def belt(s):
        def track(a):
            return ([(a,-160),(a,0),(0,a),(-a,0),(-a,-160),(0,-160-a)],
                    {1:((0,0),1),2:((0,0),1),4:((0,-160),1),5:((0,-160),1)})
        p, arcs = track(34)
        s.prism(p,0,19,arcs=arcs,inside=track(30))
    make('Z13_Remen_REF',belt)
    use('Z13_Remen_REF',950,0,P-69.5)
    # IMT 050. Klipnjaca se uvlaci u slobodnu osnu supljinu.
    box('Z10_IMT050_REF',64,64,604,[(0,0,14)],6)
    box('Z10_Donji_poklopac',70,70,30,[(0,0,14)],5)
    box('Z10_Gornji_poklopac',70,70,30,(),5)
    ring('Z10_Nos',20,28,12.65)
    use('Z10_IMT050_REF',950,0,P-734)
    use('Z10_Donji_poklopac',950,0,P-764)
    use('Z10_Gornji_poklopac',950,0,P-130)
    use('Z10_Nos',950,0,P-792)
    ring('Z10_Klipnjaca',12.5,580)
    ring('Z11_Navoj_M16_REF',8,32)
    ring('Z11_Spojnica_REF',19,20,8)
    use('Z10_Klipnjaca',950,0,j+60)
    use('Z11_Navoj_M16_REF',950,0,j+28)
    use('Z11_Spojnica_REF',950,0,j+40)
    # Paralelni servo i prikljucak.
    box('Z12_EMMT_AS_REF',100,100,222,(),9)
    box('Z12_Privod',104,104,24,(),5)
    box('Z12_Kocnica_REF',96,96,14,(),6)
    box('Z12_Prikljucak_REF',32,34,32,(),3)
    use('Z12_Privod',950,-160,P-124)
    use('Z12_EMMT_AS_REF',950,-160,P-346)
    use('Z12_Kocnica_REF',950,-160,P-360)
    use('Z12_Prikljucak_REF',970,-227,P-341)
    assert len({item[1] for item in parts}) == len(parts)
    return parts
