from calc import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
for f,n in [('R','arial'),('B','arialbd')]:pdfmetrics.registerFont(TTFont(f,'C:/Windows/Fonts/'+n+'.ttf'))
W,H=landscape(A3)
file='DC-001_O-ring_R01.pdf'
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
rect(0,0,W,6,teal)
tx(32,32,'OMNI PROJEKT    /    AGRO-CHEMIE KFT.     •     181e/26',11,'B',teal)
tx(32,69,'Dozirna cev   /   Bloker, sedište i kanal za O-ring',25,'B')
tx(W-32,33,'DC-001    /    R01      •      mm      •      1 / 1',12,'B',ink,'r')
tx(W-32,66,'KONCEPT ZA PREGLED   •   NIJE ZA IZRADU',12,'B','#ab450c','r')
line(32,88,W-32,88,border,1)
for x in (398,768):line(x,108,x,495,border,.85)
lab(34,118,'01    Zatvoreno','Osovina povlači bloker do metalnog graničnika.')
lab(419,118,'02    Otvoreno','Prikazan hod 10 mm služi samo za ilustraciju.')
lab(790,118,'A    Kanal na konusu blokera','Uvećan profil u lokalnim osama, bez nagiba od 45°.')
def tr(u,v):return (D/2+(u-v)/sqrt(2),D/2-11+(u+v)/sqrt(2))
def section(x,st):
    s=8.5;y=310
    def p(r,z):return x+s*r,y+s*z
    def mirror(pts):return [(-r,z) for r,z in pts[::-1]]
    def loc(pts,k=1,shift=0):return [p(k*r,z+shift) for r,z in pts]
    seat=[(14.5,-14),(16,-14),(16,4),(15,4),(11,0),(11,-2),(14.5,-7)]
    tip=[(3,-3.5),(9,-2)]+[tr(u,v) for u,v in groove()]+[(15,4),(15,6),(14,7)]
    for k in (1,-1):
        hatch(loc(seat,k),'#dce7f0','#8da6bd',-1)
    body=tip+mirror(tip)
    hatch(loc(body,1,st),'#c4e9e4','#68aba6')
    draw(loc([(-3,-14),(3,-14),(3,st-3.5),(-3,st-3.5)]),ink,1,'#d6eeeb')
    line(x,178,x,y+s*(st+7)+8,mut,.65,[10,3,2,3])
    for k in (1,-1):
        if st:
            a,b=p(*tr(0,h-d/2));circ(x+k*(a-x),b+s*st,d*s/2,orange,'#983600',.8)
            arrow(*p(7*k,-10),*p(7*k,1),teal,1.7,8)
            arrow(*p(7.2*k,1.5),*p(15*k,8.6),teal,1.7,8)
        else:
            ring=[(-.67,0),(.67,0),(1.11,.18),(1.33,.60),(1.51,1.04),(1.62,1.5),(1.47,1.92),(.84,2.1),(-.84,2.1),(-1.47,1.92),(-1.62,1.5),(-1.51,1.04),(-1.33,.60),(-1.11,.18)]
            draw(loc([tr(u,v) for u,v in ring],k), '#983600',.6,orange)
    if not st:
        dim(x-16*s,x+16*s,162,188,'Ø32')
        dim(x-D/2*s,x+D/2*s,412,y+(D/2-11)*s,'Ø25,63  •  sredina ulaza')
        a,b=p(D/2,D/2-11);circ(a,b,21,None,orange,1.3)
        draw([(a+14,b-16),(a+37,b-42)],orange,1.2)
        circ(a+38,b-46,10,orange,orange);tx(a+38,b-42,'A',11,'B',white,'c')
        tx(x-8,457,'Konus 45° prema osi   /   pun ugao 90°',11,'B',ink,'c')
    else:
        dim(x-3*s,x+3*s,162,189,'Ø6')
        dim(x-11*s,x+11*s,326,310,'Ø22')
        dim(x-15*s,x+15*s,471,y+16*s,'Ø30  •  bloker')
section(211,0);section(582,10)
for x,col,t in [(47,'#bed0dd','Sedište'),(144,'#89cec7','Bloker i osovina'),(282,orange,'O-ring')]:
    rect(x,478,10,10,col);tx(x+16,487,t,10.5,'B',mut)
X=967;Y=238;S=63
def ax(u,v):return X+S*u,Y+S*v
def local(pts):return [ax(u,v) for u,v in pts]
hatch(local([(-2.78,0)]+groove()+[(2.78,0),(2.78,2.78),(-2.78,2.78)]),'#d6efeb','#95c4bd')
a=G/2;b=a+h/tan(radians(60))
for k in (-1,1):
    draw(local([(k*2.6,0),(k*a,0),(k*b,h),(k*.8,h)]),mut,.8,None,[3,2])
line(X,185,X,Y+h*S+13,mut,.6,[7,3])
circ(*ax(0,h-d/2),S*d/2,'#ffe2cd',orange,1.55)
line(X-7,Y+S*(h-d/2),X+7,Y+S*(h-d/2));line(X,Y+S*(h-d/2)-7,X,Y+S*(h-d/2)+7)
tx(X,Y+S*(h-d/2)-19,'Ø2,62',13,'B','#933a09','c')
tx(X,Y+S*(h-d/2)+28,'slobodan presek',10,'R','#933a09','c')
dim(X-a*S,X+a*S,172,Y,'2,15')
dim(X-b*S,X+b*S,438,Y+h*S,'4,575  (izvedeno)')
xx=1159; yy=Y+S*h
line(X+b*S,yy,xx+4,yy);line(X+2.7*S,Y,xx+4,Y)
for yi in [yy,Y]:arrow(xx,(Y+yy)/2,xx,yi,mut,.65,5)
rect(xx-13,(Y+yy)/2-7,27,14,white);tx(xx,(Y+yy)/2+4,'2,10',10.5,'B',ink,'c')
def leader(txt,x,y,x1,y1):
    rect(x-3,y-11,40,14,white);tx(x,y,txt,10.5,'B')
    arrow(x+15,y+3,x1,y1,mut,.7,5)
leader('R0,20',819,212,*ax(-1.3,.04))
leader('R0,40',1090,310,*ax(1.96,1.86))
draw(local([(-b+.73*cos(radians(i)),h-.73*sin(radians(i))) for i in range(0,61,2)]),ink,.85)
tx(855,359,'60°',10,'B')
tx(976,469,'Najuži otvor sa radijusima ≈ 2,443 mm.',11,'B',teal,'c')
tx(976,487,'Širine 2,15 i 4,575 važe do teorijskih uglova.',10.5,'R',mut,'c')
rect(31,510,W-62,182,light)
for x in [398,768]:line(x,526,x,675,border)
def stats(x,title,rows):
    tx(x,540,title,13,'B',teal)
    for j,(k,v) in enumerate(rows):
        y=569+j*25;tx(x,y,k,11);tx(x+325,y,v,11,'B',ink,'r')
stats(46,'Standardni prsten  /  Parker 2-118',[('Slobodni unutrašnji Ø × presek','21,89 × 2,62 mm'),('Spoljašnji Ø u slobodnom stanju','27,13 mm'),('Srednji Ø slobodnog prstena','24,51 mm'),('Materijal blokera i sedišta','AISI 316'),('Elastomer i tvrdoća','za potvrdu')])
stats(417,'Zatvaranje  /  nominalna geometrija',[('Dubina upravno na konus','2,10 mm'),('Isturenost pre dodira','0,52 mm'),('Relativno sabijanje preseka','19,85 %'),('Aksijalni put od dodira do graničnika','≈ 0,74 mm'),('Ugao boka prema dnu kanala','60°')])
stats(790,'Zapunjenost  /  zatvoren ventil',[('Zapremina prstena','415,1 mm³'),('Zapremina kanala sa radijusima','520,3 mm³'),('Nominalna zapunjenost','79,8 %'),('Za gornje mere prstena 22,14 × 2,70','85,9 %'),('Uticaj bubrenja i tolerancija obrade','nije uračunat')])
tx(33,718,'Pre izrade',12,'B',teal)
tx(116,718,'Potvrditi kompatibilnost sa obe grupe herbicida i sredstvima za pranje. Proveriti pristup alata, tolerancije i naleganje graničnika.',11)
tx(116,737,'Na prototipu ispitati zadržavanje prstena pri otvaranju pod pritiskom, kapanje posle ciklusa i mogućnost ispiranja kanala.',11)
tx(33,762,'Obuhvat',11,'B',mut)
tx(116,762,'Prikazan je donji deo sklopa bez vođice i spoja osovine. Deformacija prstena je šematska. Profil sa bokom od 60° je predlog za probu.',10.5,'R',mut)
line(32,779,W-32,779,border)
tx(33,799,'Izvori',10.5,'B',mut)
for x,txt,url in [(116,'Parker ORD 5700  /  §3.7 i §5.29','https://www.parker.com/content/dam/Parker-com/Literature/O-Ring-Division-Literature/ORD-5700.pdf#page=125'),(346,'Parker ORD 5712  /  veličina 2-118','https://www.parker.com/Literature/O-Ring%20Division%20Literature/ORD%205712%20Parker%20O-Ring%20Material%20Offering%20Guide.pdf#page=43'),(595,'Parker  /  referentni profil lastin rep 66°','https://www.parker.com/content/dam/parker/na/united-states/industries/off-road/pdfs-offroad/O-Ring%20Material%20Offering%20Manual.pdf#page=40')]:
    tx(x,799,txt,10,'R',teal);c.linkURL(url,(x,H-803,x+202,H-786),relative=0)
tx(W-32,799,'17.12.2026    /    Bez razmere',10,'B',mut,'r')
c.showPage();c.save()
from pypdf import PdfReader
assert '25,63' in PdfReader(file).pages[0].extract_text()
