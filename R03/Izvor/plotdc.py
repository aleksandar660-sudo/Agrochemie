from math import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
for f,n in [('R','arial'),('B','arialbd')]:pdfmetrics.registerFont(TTFont(f,'C:/Windows/Fonts/'+n+'.ttf'))
W,H=landscape(A3)
file='R03/DC-001_Donji_sklop_R03.pdf'
c=canvas.Canvas(file,pagesize=(W,H))
c.setTitle('DC-001  |  Bloker i sedište – O-ring 2-118  |  R01')
ink='#142e44';mut='#50677c'; border='#cbd9e2'; teal='#007671';orange='#ec651c'; white='#ffffff'; light='#f1f6f8'
def tx(x,y,s,size=11,font='R',col=ink,a='l'):
    c.setFont(font,size);c.setFillColor(C(col));w=pdfmetrics.stringWidth(s,font,size)
    x-=dict(l=0,c=w/2,r=w)[a]
    assert 0<x and x+w<W,(s,x,x+w)
    c.drawString(x,H-y,s)
def rect(x,y,w,h,col):
    c.setFillColor(C(col));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def draw(pts,col=mut,w=.75,fill=None,dash=None):
    c.saveState();c.setStrokeColor(C(col));c.setLineWidth(w);c.setLineJoin(1)
    if dash:c.setDash(dash)
    p=c.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
    for x,y in pts[1:]:p.lineTo(x,H-y)
    if fill:p.close();c.setFillColor(C(fill))
    c.drawPath(p,fill=int(bool(fill)),stroke=1)
    c.restoreState()
def line(x,y,u,v,col=mut,w=.75,dash=None):draw([(x,y),(u,v)],col,w,None,dash)
def circ(x,y,r,fc=None,sc=ink,w=.9):
    c.setLineWidth(w);c.setStrokeColor(C(sc))
    if fc:c.setFillColor(C(fc))
    c.circle(x,H-y,r,fill=int(bool(fc)),stroke=1)
def arrow(x,y,u,v,col=teal,w=1.4,l=6):
    t=atan2(v-y,u-x)
    line(x,y,u,v,col,w)
    draw([(u,v)]+[(u-l*cos(t+i),v-l*sin(t+i)) for i in (.38,-.38)],col,.4,col)
def dim(a,b,y,ref,label):
    line(a,ref,a,y+copysign(4,y-ref));line(b,ref,b,y+copysign(4,y-ref))
    for x in [a,b]:arrow((a+b)/2,y,x,y,mut,.65,5)
    ww=pdfmetrics.stringWidth(label,'B',10.5)+7
    rect((a+b-ww)/2,y-7,ww,14,white);tx((a+b)/2,y+3.6,label,10.5,'B',ink,'c')
def hatch(pts,fill,hcol,dir=1):
    draw(pts,ink,1,fill)
    c.saveState();p=c.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
    for x,y in pts[1:]:p.lineTo(x,H-y)
    p.close();c.clipPath(p,stroke=0)
    xlo=min(x for x,y in pts);xhi=max(x for x,y in pts);ylo=min(y for x,y in pts);yhi=max(y for x,y in pts);dy=yhi-ylo
    for x in range(int(xlo-dy)-5,int(xhi+dy)+6,9):line(x,ylo,x+dy*dir,yhi,hcol,.45)
    c.restoreState();draw(pts+[pts[0]],ink,1.1)
def lab(x,y,t,sub):
    tx(x,y,t,14,'B');tx(x,y+18,sub,10.8,'R',mut)
from check_dc import *
c.setTitle('DC-001 R03 | Donji sklop dozirne cevi | Varijanta B')
c.setAuthor('OMNI PROJEKT | Koncept za pregled')
gold='#eed7a6'; dg='#9d6023';warm='#9a430d'; rodblue='#d4e5f6'
def header(i,name):
    rect(0,0,W,6,teal)
    tx(32,31,'OMNI PROJEKT    /    AGRO-CHEMIE KFT.     •     181e/26',11,'B',teal)
    tx(32,67,name,24,'B')
    tx(W-32,32,f'DC-001    /    R03      •      mm      •      {i} / 2',12,'B',ink,'r')
    tx(W-32,65,'KONCEPT ZA PREGLED   •   NIJE ZA IZRADU',12,'B',warm,'r')
    line(32,86,W-32,86,border,1)
    line(32,779,W-32,779,border,1)
    tx(33,800,'17.12.2026     /     Bez razmere     /     AISI 316 za metalne delove u kontaktu s proizvodom. Materijal vođice i O-ringa je otvoren.',10,'R',mut)
    tx(W-32,800,'DC-001     •     Varijanta B',10,'B',mut,'r')
def table(x,y,width,title,rows,dy=24):
    tx(x,y,title,13,'B',teal)
    for j,(k,v) in enumerate(rows):
        Y=y+26+j*dy
        assert pdfmetrics.stringWidth(k,'R',11)+pdfmetrics.stringWidth(v,'B',11)<width-7,(k,v)
        tx(x,Y,k,11);tx(x+width,Y,v,11,'B',ink,'r')
        if j<len(rows)-1:line(x,Y+7,x+width,Y+7,border,.45)
def label(x,y,t,tx1,ty1,col=mut,align='l',size=10.6):
    w=pdfmetrics.stringWidth(t,'B',size)
    u=x+w+5 if align=='l' else x-w-5
    draw([(u,y-4),((u+tx1)/2,y-4),(tx1,ty1)],col,.75)
    circ(tx1,ty1,1.8,col,col,.3)
    rect(x-2 if align=='l' else x-w-2,y-size,w+4,size+2,white)
    tx(x,y,t,size,'B',col,align)
def vd(x,ya,yb,x0,t,inside=True):
    line(x0,ya,x+copysign(4,x-x0),ya);line(x0,yb,x+copysign(4,x-x0),yb)
    for y in [ya,yb]:arrow(x,(ya+yb)/2,x,y,mut,.7,4)
    ww=pdfmetrics.stringWidth(t,'B',10.6)+5
    rect(x-ww/2,(ya+yb)/2-6.4,ww,13,white);tx(x,(ya+yb)/2+3.4,t,10.6,'B',ink,'c')
def paint(x,Y,S,lift=0,big=False):
    def p(r,z):return (x+r*S,Y-z*S)
    def loc(v,k=1,delta=0):return [p(k*r,z-delta) for r,z in v]
    def mirror(pts):return pts+[(-r,z) for r,z in pts[::-1]]
    pts=sample(poppet(),20)[1:]+[(0,FLOOR)]
    hatch(loc(mirror(pts),1,lift),'#c8eae5','#73b9ad')
    st=rod()
    st[0]=(0,19 if big else 45+lift);st[1]=(3,19 if big else 45+lift)
    draw(loc(mirror(st[1:-1]),1,lift),ink,1.1,rodblue)
    for k in (-1,1):
        for j in range(6):
            z=10.8-j*.7
            draw(loc([(2,z),(1.69,z-.175),(2,z-.35)],k,lift),mut,.68)
        if not big:
            hatch(loc(SEAT,k),'#dce7f0','#8da6bd',-1)
            for a,b in ((3.1,5.0),(12.5,14.0)):
                hatch(loc([(a,23),(b,23),(b,29),(a,29)],k),gold,'#be9041')
        if lift:
            a,b=ring(-lift)[0][2]
            circ(*p(k*a,b),CS/2*S,orange,'#933808',.85)
        else:
            compress=[(-.67,0),(.67,0),(1.11,.18),(1.33,.60),(1.51,1.04),(1.62,1.5),(1.47,1.92),(.84,2.1),(-.84,2.1),(-1.47,1.92),(-1.62,1.5),(-1.51,1.04),(-1.33,.60),(-1.11,.18)]
            draw(loc([tr(u,v) for u,v in compress],k),'#993508',.85,orange)
    top=19 if big else 45
    line(x,p(0,top)[1]-3,x,Y+lift*S+8,mut,.63,[11,3,2,3])
    draw(loc([(-3.4,top-.28),(-1,top-.28),(-.38,top-.58),(.4,top+.02),(1.2,top-.28),(3.45,top-.28)]),ink,1)
    return p
header(1,'Donji sklop dozirne cevi   /   Slepi spoj i vođica')
for x in (391,757):line(x,105,x,655,border,.8)
lab(33,115,'01    Zatvoreno','Metalni konusi ograničavaju sabijanje prstena.')
lab(410,115,'02    Otvoreno','Hod od 10 mm je probna vrednost za model.')
lab(779,115,'03    Vođica sa tri kraka','Pogled odozgo   /   tri prolazna otvora po 105°')
S=7.85;Y=538
for x,lift in [(213,0),(574,10)]:
    p=paint(x,Y,S,lift)
    dim(x-S*16,x+S*16,161,Y-S*42-3,'Ø32')
    if not lift:
        vd(x-S*16-26,Y-42*S,Y-3*S,x-S*16,'39')
        dim(x-15*S,x+15*S,Y+26,Y+1,'Ø30')
        label(354,258,'Vođica',*p(4,26),dg,'r')
        vd(x+7.2*S,p(0,23)[1],p(0,14.5)[1],x+5*S,'8,5')
        label(53,597,'O-ring 2-118',*p(-12.1,4.63),warm,'l')
        tx(212,633,'Prsten je prikazan šematski.',10.5,'R',mut,'c')
    else:
        dim(x-S*3,x+S*3,206,Y-45*S,'Ø6')
        dim(x-S*11,x+S*11,Y-5*S,Y-7*S,'Ø22')
        for k in (-1,1):
            arrow(*p(k*7,35),*p(k*7,11),teal,1.5,6)
            arrow(*p(k*8.2,3.15),*p(k*15.7,-3.6),teal,1.5,6)
        line(x+15*S,Y,x+20*S,Y,mut,.7,[4,2])
        vd(x+18.5*S,Y,Y+10*S,x+15*S,'10')
        tx(x,641,'Gornji deo osovine prikazan je skraćeno.',10.5,'R',mut,'c')
X=954;T=271;Sg=7.6
circ(X,T,14*Sg,gold,ink,1.25)
circ(X,T,3.1*Sg,white,ink,1.15)
for k in range(3):
    a=15+k*120
    panel=[(X+Sg*R*cos(radians(phi)),T-Sg*R*sin(radians(phi))) for R,phi in ([(12.5,t) for t in range(a,a+106)]+[(5,t) for t in range(a+105,a-1,-1)])]
    draw(panel,ink,1,white)
line(X-116,T,X+116,T,mut,.55,[10,3,2,3])
line(X,T-113,X,T+113,mut,.55,[10,3,2,3])
label(1142,187,'Ø28',X+14*Sg*.707,T-14*Sg*.707,ink,'r')
label(1134,242,'Ø6,2',X+3.1*Sg,T,ink,'r')
label(792,373,'Ø25',X-12.5*Sg*.707,T+12.5*Sg*.707,ink)
label(794,185,'Ø10',X-5*Sg*.866,T-5*Sg*.5,ink)
table(778,411,366,'Nominalni zazori',[('Otvor / osovina','Ø6,20 / Ø6,00'),('Džep / spoljni prečnik vođice','Ø28,10 / Ø28,00'),('Visina vođice','6,00 mm'),('Najmanji razmak do glavčine','8,50 mm')],22)
table(778,536,366,'Geometrijski preseci pri 40 L/min',[('Cev Ø29 oko osovine','632 mm²   /   1,05 m/s'),('Tri otvora na vođici','361 mm²   /   1,85 m/s'),('Grlo Ø22 oko same osovine','352 mm²   /   1,89 m/s')],22)
tx(778,634,'Protok je pretpostavka. Ovi preseci ne određuju kapacitet ventila.',10.3,'R',mut)
rect(32,668,W-64,96,light)
tx(48,692,'Montaža i servis',12,'B',teal)
tx(48,715,'Vođica ulazi odozgo kroz nominalni prolaz Ø29 i oslanja se na stepenik Ø25. Proveriti slobodan prolaz posle zavarivanja i pristup za vađenje.',11.5)
tx(48,734,'Gornje osiguranje vođice još nije modelovano. Za servis sklopa osovina sa blokerom izlazi nadole nakon odvajanja gornje spojnice.',11.5)
tx(48,753,'Mera 450 mm do nosača odnosi se na celu glavu. Dužina osovine zavisi od gornjeg spoja i ostaje otvorena.',11.5)
c.showPage()
header(2,'Bloker i osovina   /   Varijanta B')
lab(34,117,'A    Uzdužni presek spoja','Položaj zatvaranja   /   sve dubine se mere od gornjeg čela glavčine B')
x=357;y=539;s=19.0
p=paint(x,y,s,0,True)
dim(x-3*s,x+3*s,157,y-19*s,'Ø6')
dim(x-5*s,x+5*s,232,y-14.5*s,'Ø10')
dim(x-15*s,x+15*s,566,y-s,'Ø30')
vd(43,y-14.5*s,y, x-5*s,'14,5')
label(82,213,'Rame osovine',*p(-2.73,14.5),ink)
label(521,203,'Čelo B',*p(4.33,14.5),teal,'l')
label(84,310,'Centriranje Ø5',*p(-2.49,13.2),ink)
label(623,304,'Izlaz navoja',*p(2.25,11.52),ink,'r')
label(634,372,'M4 × 0,7',*p(2.0,8.8),ink,'r')
label(85,373,'Ø3,30',*p(-1.65,4.0),ink)
label(630,422,'2-118',*p(12.12,4.61),warm,'r')
vd(x+2.85*s,p(0,FLOOR)[1],y,x,'2,01')
tx(358,593,'Dubina do vrha burgije ≈ 12,49 mm. Preostalo dno ≈ 2,01 mm.',11,'B',ink,'c')
line(686,104,686,604,border)
table(710,121,443,'Osovina   /   radne mere',[('Osnovni prečnik','Ø6,00'),('Centrirajući deo osovine','Ø4,98 × 2,50'),('Prostor za izlaz navoja','1,00 mm'),('Dužina od ramena do kraja osovine','8,50 mm'),('Navoj na kraju osovine','M4 × 0,70')],22)
table(710,270,443,'Bloker   /   dubine od čela B',[('Centrirajući otvor','Ø5,00 do 3,50'),('Puni profil unutrašnjeg navoja, cilj','do 9,00 mm'),('Predbušenje za urezivanje','Ø3,30 do 11,50'),('Ugao vrha burgije, pretpostavka','118°'),('Razlika dubine navoja i kraja osovine','0,50 mm')],22)
table(710,417,443,'Kanal iz R01   /   na konusu od 45°',[('Prsten 2-118, unutrašnji Ø × presek','21,89 × 2,62'),('Sredina ulaza u kanal','Ø25,63'),('Širina do teorijskih uglova / normalna dubina','2,15 / 2,10'),('Ugao boka prema dnu / radijusi ulaza i dna','60° / R0,20 i R0,40'),('Nominalno sabijanje uz graničnik','19,85 %')],22)
tx(710,570,'Kanal i zazori su probni. Nisu definisane proizvodne tolerancije.',10.8,'B',warm)
tx(710,591,'U STEP-u su navoji prikazani cilindrima po nazivnom prečniku.',10.7,'R',mut)
rect(32,618,W-64,146,light)
tx(48,642,'Pre odluke o izradi',13,'B',teal)
notes=[
'Glavčina je viša 4 mm u odnosu na R02. Rame potiskuje bloker, a navoj ga povlači. Proveriti ravnost, bacanje konusa i naleganje ramena.',
'Od ulaza navoja do kraja osovine ima 5 mm. Efektivan zahvat je kraći zbog obaranja ivica i izlaza alata. Proveriti ureznik i dubinu punog profila.',
'Za proračun spoja potrebni su sila cilindra u oba smera i najveća razlika pritisaka na ventilu. Definisati osiguranje od odvrtanja i zaštitu od zaribavanja.',
'Puno dno zatvara put kroz bloker. Proveriti prodor formulacije u navoj, ispiranje, kompatibilnost zaptivke i zadržavanje prstena tokom otvaranja.',
'Spoljni O-ring na gornjim merama iz R01 zauzima oko 85,9 % kanala pre bubrenja. Proveriti najnepovoljniju kombinaciju tolerancija i uslova rada.']
for i,t in enumerate(notes):tx(49,664+20*i,t,11.0)
c.showPage();c.save()

