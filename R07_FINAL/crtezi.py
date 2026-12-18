"""A3 • Preseci STEP i skice REF. Windows Arial, reportlab, cad_ref."""
from cad_ref import *
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.gp import gp_Pln,gp_Dir,gp_Pnt
from OCP.TopoDS import TopoDS
from OCP.TopAbs import TopAbs_EDGE
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
for k,f in [('A','arial'),('B','arialbd')]:pdfmetrics.registerFont(TTFont(k,'C:/Windows/Fonts/'+f+'.ttf'))
W,H=1190.55,841.89
c=Canvas('DC001_R07_Crtezi.pdf',pagesize=(W,H),invariant=1)
c.setAuthor('DC001');c.setTitle('DC-001 R07 | Koncept za pregled')
ink='#12334B';blue='#215E91';teal='#007B70';orange='#AC451E';gray='#527080'
def text(x,y,s,size=13,col=ink,b=False):
 c.setFillColor(col);c.setFont('B' if b else 'A',size);c.drawString(x,y,s)
def line(x,y,X,Y,col=gray,lw=.75):
 c.setStrokeColor(col);c.setLineWidth(lw);c.line(x,y,X,Y)
def frame(n,title,sub):
 text(38,795,title,25,ink,True);text(961,796,'DC-001    /    R07  •  L'+str(n).zfill(2),17,teal,True)
 text(39,768,sub,13,gray);line(38,752,1151,752,teal,1.6)
 line(38,53,1151,53);text(38,29,'KONCEPT  /  NIJE ZA IZRADU',12,orange,True)
 text(385,29,'Sve mere u mm   •   REF   •   Bez razmere   •   18.12.2026.',11,gray)
 text(1065,29,f'{n:02d}   /   06',12,ink,True)
def note(x,y,title,*lines):
 text(x,y,title,15,teal,True)
 for i,s in enumerate(lines):text(x,y-23-19*i,s,12)
def image(x,y,w,h,k):
 c.drawImage('Slike/'+k+'.png',x,y,w,h,preserveAspectRatio=True)
def dim(x,y,X,Y,s):
 line(x,y,X,Y,orange)
 for a,b in [(x,y),(X,Y)]:line(a-4,b-4,a+4,b+4,orange)
 if x==X:
  c.saveState();c.translate(x-7,(y+Y)/2-len(s)*3);c.rotate(90);text(0,0,s,11,orange,True);c.restoreState()
 else:text((x+X)/2-len(s)*3,y+6,s,11,orange,True)
frame(1,'Ravna ploča i šest dozirnih mesta','Sklopni pregled  •  DC + NC + PG  •  jedna nepokretna ravan iznad pogona  •  hidraulička granica na U03')
image(35,131,777,570,'Iso')
note(833,692,'01    PG   /   podizač','P 1590   •   debljina 20   •   d 0–500','Stubovi na X 350 i 1550, Y 0.','IMT i servo ostaju ispod ploče.','K 390, E 220, krak 15.')
note(833,526,'02    NC   /   nosač','G01 1900 sa čelima, 100 × 60 × 2.','Dve MR12W po 880, šest stanica.','N04 i N05 ostaju na kolicima.','Samo X zaključava Zimmer.')
note(833,361,'03    DC   /   glava','N06 i N08 izlaze zajedno sa DC.','Ø32 × 1,5   •   H 450   •   šipka Ø6','U03 ide unazad, 22,23° od vertikale.','Prikaz bez creva, merača i rama.')
note(833,194,'Za odluku','126,45 kg u radnoj proceni.','Ø6 ne prolazi zastoj bez dopune.','Otvaranje ograničiti i proveriti.')
text(40,91,'Slike iz HTML prikaza su shematske. Za položaje svih 352 tela koristiti STEP i BOM.csv.',12,gray)
c.showPage()
frame(2,'Tri pogleda i kontrolne visine','Pogledi iz pregleda pri d = 500, z = h = 0  •  poslednja kolona tabele prikazuje otvoren ventil radi poređenja')
for x,y,k,l in [(40,420,'f','Spreda  /  XZ'),(605,420,'s','Bok  /  YZ'),(40,80,'t','Odozgo  /  XY')]:
 image(x,y,540,287,k);text(x,y+298,l,13,teal,True)
for i,row in enumerate([['d','Jaram','Z03','Šina','N05','Vrh h12']]+[[d,717.5-d,2227-d,1837-d,1782-d,1320-d] for d in [-10,0,250,500,510]]):
 for j,v in enumerate(row):text(620+87*j,361-i*31,str(v).replace('.',','),13,ink if i else teal,not i)
 line(617,351-i*31,1135,351-i*31,'#C9D9E0')
note(620,150,'Dve rezerve po 10 služe samo digitalnoj proveri.','Na d510 i H460 vrh pri h12 dodiruje traku.','Na d500 i H450 od 20 oduzeti visinu dna i greške.')
c.showPage()
D=parts()
def cut(prefixes,axis,val,u,v,x,y,scale,off=None):
 normal=np.eye(3)[axis];plane=gp_Pln(gp_Pnt(*(normal*val)),gp_Dir(*normal))
 for k,(_,s,b,*_) in D.items():
  if not k.startswith(prefixes) or not b[0,axis]<val<b[1,axis]:continue
  if off is not None and k not in off:continue
  du,dv=off[k] if off else (0,0)
  op=BRepAlgoAPI_Section(s,plane);op.Build();assert op.IsDone()
  it=TopExp_Explorer(op.Shape(),TopAbs_EDGE)
  col=teal if k.startswith(('DC01_N','PG_Z03','DC01_U','DC01_01')) else orange if k.startswith(('DC01_02','DC01_05','PG_Z01','DC01_P')) else blue
  while it.More():
   edge=BRepAdaptor_Curve(TopoDS.Edge_s(it.Current()))
   path=c.beginPath()
   for i,t in enumerate(np.linspace(edge.FirstParameter(),edge.LastParameter(),48)):
    p=edge.Value(t).Coord()
    (path.lineTo if i else path.moveTo)(x+scale*(p[u]+du),y+scale*(p[v]+dv))
   c.setStrokeColor(col);c.setLineWidth(1.05);c.drawPath(path);it.Next()
frame(3,'PG   /   vođenje i spušteno sedlo','Preseci tela STEP pri d500  •  Z03 obuhvata G01  •  Z01 u jednom komadu  •  P = 1590')
c.saveState();p=c.beginPath();p.rect(40,82,425,630);c.clipPath(p,stroke=0)
cut(('PG_','NC_G01','NC_G03'),0,350,1,2,277,100-1190*1.03,1.03)
c.restoreState()
dim(477,251,477,653,'K 390');text(52,725,'A–A    X = 350',13,teal,True)
text(55,527,'P 1590',12,ink,True);line(98,524,163,514)
text(54,199,'KS50-PP',11);line(113,195,237,171)
text(52,85,'Z 1190',10,gray)
note(530,691,'Gornji lanac   /   najniži položaj d510','Z03 je na 1717. Donja ivica 1679, brisač do 1599.','Meh 80 prema sabijenih 60. Na vrhu traži 600.','Samo dve osovine prolaze kroz R03P.')
note(530,556,'Prostor po Y','Ivica ploče 60  →  krak 70–85  →  zadnji zid 85  →  lice 145.','Razmak krak–ploča 10. Do kanistera proverava se drugi zazor od 10.','Donja papuča do Z1257 na d510. Ostaje 37 do ambalaže H420.')
note(530,413,'Veza i prenos momenta','Gornja grupa 4 × M8 po osovini na 62 × 34. Donja grupa 2 × M8.','Usna 12, donja papuča 20, pun krak 98 × 15. Pristup sa +Y.','Proveriti mehaničko zaključavanje Z01 i gnječenje zida G01.')
note(530,274,'Pogon i jaram','Z01 Ø50/29,7 × 1587,5. Centri čaura Z1260 i 1510.','Pri d−10 Z11 do nosa IMT 10,5. Jaram do kućišta 442,5.','Pri d510 jaram do dna 87,5. Preko traženih 40 ostaje 47,5.')
text(530,119,'S1 za probu   •   S2 zahteva dokaz krutosti, zavara i pranja.',13,orange,True)
c.showPage()
frame(4,'NC   /   lastin rep otvoren nagore','B–B  •  horizontalni presek X–Y kroz prvo mesto na Z1320  •  zelena papuča pripada glavi')
cut(('NC01_','DC01_N06','DC01_U02A','DC01_02'),2,1320,0,1,398-200*5.8,135-155*5.8,5.8)
dim(236,650,560,650,'N04  56');dim(597,257,597,373,'20')
text(81,721,'+Y  /  ka transporteru',13,teal,True);text(326,533,'U02',13,teal,True)
text(366,322,'N06',12,teal,True);text(56,154,'HK',11,ink,True)
note(675,690,'Profil N06  /  ravna vođica','33 kod leđa, 21,2 na izlazu, dubina 9,9.','Ugao boka izveden iz promene poluširine 5,9.','Zazor po normali najmanje 0,190.','Pri z50 ostaje 45 od 95 mm zahvata.')
note(675,517,'Montaža pre umetanja DC','CPC 4 × M3 na 15 × 28, HK 4 × M3 na 13 × 30.','Centar stege 40 levo. Glava M3 do N04 samo 0,5.','N05 ostaje ispod N06. Nema gornjeg zatvarača.')
note(675,365,'Graničnici i prostor za alat','X 115–908 i 1015–1808, razmak ≥ 100 za nosače.','Proveriti dodatne uslove za format i priključak.','Na X350 alat R40 × 80 ulazi u krak za 112 mm³.')
note(675,215,'Detekcija preko N08','Snop Y258, Z = šina + 62. Za snop Ø1 sa ±0,25','probati višu zastavicu za 0,5. Odvojeno dokazati','prisustvo, dosed i odziv na kosi kontakt.')
c.showPage()
frame(5,'DC   /   ventil i servisni redosled','C–C  •  presek YZ na X200 iz STEP, h12  •  desno su delovi razmaknuti samo radi identifikacije')
lower=('DC01_01','DC01_02','DC01_03','DC01_04','DC01_05')
for x,y,sc,expl in [(213,144,9,False),(813,112,5.7,True)]:
 c.saveState();p=c.beginPath();p.rect(x-166,85,332,617);c.clipPath(p,stroke=0)
 off={k:(0,[0,13,33,56,20][int(k[5:7])-1]) for k in D if k.startswith(lower)} if expl else None
 cut(lower,0,200,1,2,x-sc*220,y-sc*820,sc,off);c.restoreState()
dim(69,116,357,116,'Ø32');dim(387,144,387,279,'15 do čela D03')
note(411,667,'D02   /   Ø6','Slobodni raspon 611 između','centara D04 i U06.','Kritično pri zastoju.')
note(411,524,'D04   /   vođica','Ø28 sa prolazom Ø6,2.','Visina 6, rame D03.','Potvrditi zadržavanje.')
note(411,375,'D01   /   bloker','Slepi M4 × 0,7 od 3,5 do 9.','Predbušenje Ø3,3 do 11,5.','Pilot Ø4,98 u Ø5.')
note(411,231,'D05   /   2-118','Slobodni prsten u kanalu.','Proveriti sabijanje, kapanje','i ponovljivost doseda.')
for y,s in [(650,'D04'),(511,'D03'),(340,'D02'),(249,'D05'),(125,'D01')]:text(970,y,s,12,teal,True)
text(670,75,'Rastavljeno  /  bez prikaza sile i deformacije',11,gray)
c.showPage()
frame(6,'DC   /   četiri izvedbe gornje glave','Šematski preseci  •  svi priključci REF  •  prepust 75  •  zajednički gabarit 305 od N05  •  h10 ili 12')
for i,(kind,shoe,m) in enumerate([('A','odvojena','3,341'),('A','integralna','3,333'),('B','odvojena','3,362'),('B','integralna','3,354')]):
 x=175+i*279;y=281
 text(x-110,701,kind+'   /   '+shoe,17,teal,True)
 def box(a,b,w,h,col):
  c.setStrokeColor(col);c.setLineWidth(1.3);c.rect(x+a,y+b,w,h)
 box(-22,0,44,80,blue);box(-16,80,32,96,blue);box(-25,249,50,56,ink)
 for side in (-1,1):line(x+side*10,y+90,x-70+side*10,y+261,blue,1.5)
 line(x-92,y+252,x-48,y+270,blue,4)
 line(x,y-20,x,y+245,orange,2)
 box(-9,196,18,16,orange);box(-34,241,68,8,ink)
 if kind=='A':
  box(-34,181,68,12,teal)
  for dx in (-27,27):line(x+dx,y+193,x+dx,y+241,teal,3)
 else:box(-21,176,5,50,teal);box(16,176,5,50,teal);box(-21,226,42,15,ink)
 box(-34,0,12,95,orange if i%2==0 else blue)
 if not i%2:
  for h in [18,63]:line(x-38,y+h,x-18,y+h,ink,3)
 dim(x+71,y,x+71,y+305,'305');text(x-107,641,'Puna REF  '+m+' kg',13,gray)
 text(x-112,230,'Most, bočni pristup' if kind=='A' else 'Kaseta, pristup odozgo',13,ink,True)
 text(x-112,206,'Papuča se menja zasebno.' if not i%2 else 'Habanje zahvata U02.',12)
line(38,177,1150,177)
note(42,147,'Predlog A sa zasebnom N06','Pre vađenja odvojiti rasterećene priključke. Na stolu rastaviti U08 i izvući D02 sa D01 nadole. Proveriti slobodan put od 654 plus prostor hvata.','Za sve varijante pri 6 bar teorijski potisak 483 N i povlačenje 415 N. Mere kasete i pričvršćenja nisu potvrđene. Ne koristiti za izradu.')
c.showPage();c.save()
