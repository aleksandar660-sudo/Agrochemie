from pathlib import Path
base=Path('draw.py').read_text(encoding='utf-8',errors='replace').split('rect(0,0,W,6,teal)')[0].replace('DC-001_O-ring_R01.pdf','DC-001_Spoj_osovine_i_blokera_R02.pdf')
exec(base)
c.setTitle('DC-001 | Spoj osovine i blokera | R02')
red='#b54029'
rect(0,0,W,6,teal)
tx(32,32,'OMNI PROJEKT    /    AGRO-CHEMIE KFT.     •     181e/26',11,'B',teal)
tx(32,68,'Spoj osovine Ø6 i blokera bez zavarivanja',25,'B')
tx(W-32,32,'DC-001    /    R02      •      1 / 1',12,'B',ink,'r')
tx(W-32,65,'KONCEPT ZA PREGLED   •   NIJE ZA IZRADU',12,'B','#ab450c','r')
line(32,88,W-32,88,border,1)
line(W/2,107,W/2,640,border,1)
def tr(u,v):return D/2+(u-v)/sqrt(2),D/2-11+(u+v)/sqrt(2)
def panel(x,A):
    x0=x-259;s=14.6;y=339
    def p(r,z):return x+s*r,y+s*z
    def loc(pts,k=1):return [p(k*r,z) for r,z in pts]
    def mir(seq):return seq+[(-r,z) for r,z in seq[::-1]]
    def call(msg,tx0,ty,X,Y,align,col=mut):
        w=pdfmetrics.stringWidth(msg,'B',11.3)
        tx(tx0,ty,msg,11.3,'B',col,align)
        x1=tx0+w+6 if align=='l' else tx0-w-6
        draw([(x1,ty-4),((x1+X)*.5,ty-4),(X,Y)],col,.8)
        circ(X,Y,2,col,col,.4)
    title=('A    Prolazna rupa i upuštena navrtka' if A else 'B    Slepa rupa i centrirajući dosed')
    tx(x0,120,title,16.5,'B')
    tx(x0,141,'Otvor uz osovinu zahteva zasebno zaptivanje.' if A else 'Puno dno prekida put proizvoda kroz sredinu blokera.',11.5,'R',mut)
    seat=[(14.5,-8.5),(16,-8.5),(16,4),(15,4),(11,0),(11,-2),(14.5,-7)]
    rim=[(3.8,-3.5),(9,-2)]+[tr(u,v) for u,v in groove()]+[(15,4),(15,6),(14,7)]
    ring=[(-.67,0),(.67,0),(1.11,.18),(1.33,.60),(1.51,1.04),(1.62,1.5),(1.47,1.92),(.84,2.1),(-.84,2.1),(-1.47,1.92),(-1.62,1.5),(-1.51,1.04),(-1.33,.60),(-1.11,.18)]
    for k in (1,-1):
        hatch(loc(seat,k),'#dce7f0','#8da6bd',-1)
        draw(loc([tr(u,v) for u,v in ring],k),'#983600',.8,orange)
    if A:
        for k in (1,-1):
            hatch(loc(rim+[(5.55,7),(5.55,2.8),(2.52,2.8),(2.52,-3.5)],k),'#c4e9e4','#68aba6')
            hatch(loc([(2.15,2.8),(4.4,2.8),(4.85,3.25),(4.85,5.65),(4.4,6.1),(2.15,6.1)],k),'#f9e1ba','#c89f63',-1)
        shaft=[(3,-10),(3,-3.5),(2.15,-3.5),(2.15,6.55),(1.92,6.78)]
    else:
        side=[(0,5.15),(1.75,4.1),(1.75,3.5),(2.05,3.5),(2.05,-1.2),(2.47,-1.2),(2.47,-3.5)]+rim
        hatch(loc(mir(side)),'#c4e9e4','#68aba6')
        shaft=[(3,-10),(3,-3.5),(2.38,-3.5),(2.38,-1.55),(2.05,-1.55),(2.05,2.65),(1.81,2.9)]
    draw(loc(mir(shaft)),ink,1.2,'#dbe8f8')
    for k in (1,-1):
        rt=2.15 if A else 2.05
        m,n=(2.4,6.43) if A else (-1.14,2.61)
        for j in range(8):
            t=m+(n-m)*j/8
            draw(loc([(rt,t),(rt-.31,t+(n-m)/16),(rt,t+(n-m)/8)],k),mut,.7)
    line(x,185,x,452,mut,.6,[9,3,2,3]);dim(x-3*s,x+3*s,172,191,'Ø6')
    if A:
        path=[(6.3,-7.3),(3.6,-4.6),(3,-3.5),(2.32,-3.5),(2.32,2.8),(3.9,2.8),(4.92,3.2),(5.19,4.2),(5.19,7.5)]
        draw(loc(path),red,2.1,None,[4,2])
        arrow(*p(5.19,7.4),*p(5.19,8.6),red,2,8)
        call('Rame osovine',x-174,206,*p(-2.75,-3.5),'l')
        call('Proizvod',x+172,206,*p(6.3,-7.3),'r',red)
        call('Navrtka',x-168,478,*p(-3.3,5.42),'l')
        tx(x+92,478,'Moguć put curenja',11.3,'B',red)
    else:
        call('Glatki dosed',x-177,206,*p(-2.41,-2.38),'l')
        call('Rame osovine',x+177,206,*p(2.77,-3.5),'r')
        call('Navoj',x-162,479,*p(-2,1.6),'l')
        call('Puno dno',x+184,479,*p(1.2,6.05),'r',teal)
    line(x0,505,x+259,505,border)
    tx(x0,531,'Šta mora da se reši' if A else 'Predlog za prvu probu',13,'B',red if A else teal)
    content=([
        'Navrtka vuče bloker nagore pri zatvaranju. Pri otvaranju ga rame',
        'osovine gura nadole. Ako spoj propušta, glavni O-ring ne može',
        'da zaustavi curenje uz osovinu.',
        'Predvideti posebnu zaptivku i mehaničko osiguranje navrtke.',
        'Proveriti pristup alata i ispiranje upuštenog dela.'
    ] if A else [
        'Kratak cilindrični dosed centrira bloker. Rame prenosi potisak,',
        'a navoj preuzima povlačenje. Proveriti da rame naleže pre nego',
        'što kraj osovine dotakne dno slepe rupe.',
        'Osigurati navoj od odvrtanja i proveriti kako zaštititi spoj od',
        'ulaska proizvoda. Slepa rupa može da zadrži ostatke herbicida.'
    ])
    for j,st in enumerate(content):tx(x0,556+j*17+(6 if j>2 else 0),st,12)
panel(298,True);panel(W-298,False)
rect(32,660,W-64,107,light)
tx(49,685,'Kontrola pre dimenzionisanja spoja',13,'B',teal)
tx(49,710,'U preseku R01 bloker u osi ima 10,5 mm. U taj prostor treba smestiti dosed, korisni navoj, izlaz alata i preostalu debljinu dna.',12)
tx(49,731,'Za izbor prečnika navoja i provere ramena potrebne su sile cilindra u oba smera i najveća razlika pritisaka na ventilu.',12)
tx(49,752,'Proveriti bacanje konusa u odnosu na osovinu, nepropusnost, čišćenje i osiguranje spoja tokom cikličnog rada.',12)
line(32,782,W-32,782,border)
tx(33,804,'Šematski uzdužni preseci zatvorenog ventila. Zazori i navoji su uvećani radi čitljivosti. Vođica i elementi osiguranja su izostavljeni.',10.5,'R',mut)
tx(W-33,804,'17.12.2026    /    Bez razmere',10,'B',mut,'r')
c.showPage();c.save()
from pypdf import PdfReader
assert '10,5' in PdfReader(file).pages[0].extract_text()
