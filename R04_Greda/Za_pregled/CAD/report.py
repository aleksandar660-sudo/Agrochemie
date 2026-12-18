# R04. Drawings for technical review, 17 December 2026.
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A3,landscape
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from PIL import Image
import json,csv,math
from sastavnica import rows
for k,file in [('R','arial'),('B','arialbd')]:fm.registerFont(TTFont(k,'C:/Windows/Fonts/'+file+'.ttf'))
W,H=landscape(A3)
c=Canvas('DC001_Greda_Izvestaj_R04.pdf',pagesize=(W,H),pageCompression=1)
c.setTitle('DC-001  /  R04     Greda sa šest dozirnih cevi')
c.setAuthor('Omni Projekt   |   Agro-Chemie')
ink='#142F42';navy='#214965';gray='#476376';pale='#F0F5F7';line='#CEDCE2';teal='#00786F';orange='#AD4E0C';mint='#E5F5F1';sand='#FFF3E6';white='#FFFFFF'
l,r=42,W-42
def txt(x,t,s,size=12,clr=ink,b=False,align='l',maxw=None):
    f='B' if b else 'R'
    s=str(s)
    w=fm.stringWidth(s,f,size)
    if maxw and w>maxw:
        if size*maxw/w<9:print('small',s)
        size*=maxw/w
    c.setFont(f,size);c.setFillColor(HexColor(clr))
    {'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,H-t-size,s)
def seg(x,t,u,v,col=line,w=1):
    c.setLineWidth(w);c.setStrokeColor(HexColor(col));c.line(x,H-t,u,H-v)
def box(x,t,w,h,col):
    c.setFillColor(HexColor(col));c.rect(x,H-t-h,w,h,fill=1,stroke=0)
def dot(x,t,r,col):
    c.setFillColor(HexColor(col));c.circle(x,H-t,r,fill=1,stroke=0)
def para(x,t,w,s,size=13,clr=gray,lead=1.36,b=False):
    for part in s.split('\n'):
        for q in simpleSplit(part,'B' if b else 'R',size,w):
            txt(x,t,q,size,clr,b);t+=size*lead
    return t
def title(x,t,s):txt(x,t,s,15,navy,True)
def note(x,t,w,head,body,h=75,warn=False,size=12.5):
    cc,cl=(sand,orange) if warn else (mint,teal)
    box(x,t,w,h,cc);box(x,t,3,h,cl)
    txt(x+14,t+10,head,13.5,cl,True)
    end=para(x+14,t+31,w-26,body,size,ink)
    if end>t+h-2:print('note excess',round(end-(t+h)),head)
def img(name,x,t,w,h):
    fp='render/'+name+'.png'
    with Image.open(fp) as im:a,b=im.size
    s=min(w/a,h/b);ww,hh=a*s,b*s
    c.drawImage(fp,x+(w-ww)/2,H-t-(h+hh)/2,ww,hh)
    return x+(w-ww)/2,t+(h-hh)/2,ww,hh
def tag(x,t,s,color=teal):
    txt(x,t,s,10.5,color,True)
def page(i,subtitle,head):
    c.bookmarkPage('p'+str(i));c.addOutlineEntry(head,'p'+str(i))
    box(l,28,9,13,teal);box(l+11,23,6,18,navy)
    txt(l+26,23,'OMNI PROJEKT',14,ink,True)
    txt(l+175,25,'AGRO-CHEMIE   /   181e/26     •     AUTOMATSKA PUNILICA KANISTERA',10.5,gray,True)
    txt(r,23,'DC-001    /    R04       •       '+subtitle.upper(),11.5,teal,True,'r')
    seg(l,55,r,55,ink,1.1)
    txt(l,68,head,26,ink,True,maxw=1095)
    seg(l,790,r,790)
    txt(l,802,'KONCEPT ZA MAŠINSKI PREGLED     /     Nije odobreno za izradu',10.5,orange,True)
    txt(653,802,'Mere u mm    •    Prikazi bez zadate razmere    •    17.12.2026.',10.5,gray)
    txt(r,800,f'{i:02}    /    08',12,ink,True,'r')
def table(x,t,ws,head,data,rh=26,fs=12,high=(),aligns=()):
    for i,row in enumerate([head]+data):
        col=ink if not i else mint if i in high else pale if i%2 else white
        box(x,t,sum(ws),rh,col)
        k=x
        for j,(s,w) in enumerate(zip(row,ws)):
            al=aligns[j] if len(aligns)>j else 'l'
            xx=k+(w-9 if al=='r' else w/2 if al=='c' else 9)
            txt(xx,t+(rh-fs)/2-1,s,fs if i else fs-.3,white if not i else teal if i in high else ink,not i or j==0 or i in high,al,w-15)
            k+=w
        t+=rh
    seg(x,t,x+sum(ws),t)
    return t
def dim(x1,x2,y,s):
    seg(x1,y,x2,y,navy,.8)
    for x,a in [(x1,1),(x2,-1)]:
        for m in [-1,1]:seg(x,y,x+a*6,y+m*2.1,navy,.8)
    txt((x1+x2)/2,y-17,s,11.5,navy,True,'c')
def vdim(x,y1,y2,s):
    seg(x,y1,x,y2,navy,.8)
    for y,a in [(y1,1),(y2,-1)]:
        for m in [-1,1]:seg(x,y,x+m*2.1,y+a*6,navy,.8)
    c.saveState();c.translate(x-5,H-(y1+y2)/2);c.rotate(90);c.setFillColor(HexColor(navy));c.setFont('B',11.5);c.drawCentredString(0,0,s);c.restoreState()
def item(x,t,w,n,head,body,size=12.5):
    dot(x+11,t+11,10.5,teal);txt(x+11,t+4,n,11,white,True,'c')
    txt(x+32,t+1,head,13.7,ink,True)
    return para(x+32,t+23,w-32,body,size)
page(1,'Sklop','Greda sa šest nezavisno podesivih dozirnih cevi')
txt(l,110,'Kanisteri 5, 10 i 20 L     /     Ručna promena formata po X     /     Progresivno punjenje po Z',14,gray)
img('iso',l,147,770,486)
seg(833,150,833,631)
tag(858,154,'OSNOVNA KONFIGURACIJA')
for j,(a,b) in enumerate([('1.900 mm','Dužina sa krajnjim pločama'),('6 × Ø32 mm','Cev u dvodelnoj obujmici'),('300 mm','Početni osni raster'),('51,8 kg','Procena pokretne mase sa punim cevima')]):
    y=183+74*j;txt(858,y,a,22,ink,True);txt(858,y+31,b,12.4,gray);seg(858,y+58,r,y+58)
tag(858,488,'KAKO SE PODEŠAVA')
para(858,511,281,'Operater otpušta stegu odozgo, pomera nosač uz šinu i zaključava ga na osi grla. Tri mesta ostaju na svakoj polovini grede. Tokom punjenja svih šest je zaključano.',13.6,ink,1.42)
for a,b,text_ in [(l,'#365479','CPC kolica i cilindar'),(249,'#C16C26','Stege i graničnici'),(425,'#17968E','Nosači cevi'),(560,'#98A7B2','Inox konstrukcija')]:
    box(a,640,11,11,b);txt(a+17,638,text_,11,gray)
note(l,680,540,'Šta prvo proveriti na jednoj stanici','Izmeriti naleganje kolica i stege na zajedničku ploču. Zatim probati pomeranje sa punim crevom i držanje mokre cevi u obujmici.',90)
note(599,680,549,'Status R04','Donji ventil zadržava geometriju R03. Gornja glava i pneumatski pogon su radni predlog. Zimmer je zamenski model. Vertikalni pogon ostaje van obuhvata.',90,True)
c.showPage()
page(2,'Gabariti','Raspored osa i priključne mere')
tag(l,113,'POGLED SPREDA    /    X–Z')
a,b,w,h=img('front',l,168,870,397)
scale=w/1970;X=lambda x:a+w/2+(x-950)*scale
for xx in [0,1900]:seg(X(xx),160,X(xx),b+h/2-116.5*scale-49*scale,gray,.5)
dim(X(0),X(1900),156,'1.900')
for i,xi in enumerate(range(200,1701,300)):
    txt(X(xi),b+h+5,'DC0'+str(i+1),10.5,teal,True,'c')
    txt(X(xi),b+h+20,str(xi),12.3,ink,True,'c')
    if i<5:dim(X(xi)+1,X(xi+300)-1,b+h-8,'300')
tag(938,113,'DESNI POGLED    /    Y–Z')
d,e,sw,sh=img('side',929,155,133,431)
S=sw/244;Z=lambda z:e+sh/2-(z+116.5)*S
for z,x in [(282,998),(-515,992),(-55,1007),(-505,993)]:seg(x,Z(z),1131 if z in (282,-515) else 1092,Z(z),gray,.5)
vdim(1131,Z(282),Z(-515),'797  otvoreno')
vdim(1091,Z(-55),Z(-505),'450  zatvoreno')
tag(l,608,'ODOZGO    /    X–Y')
img('top',l,627,849,121)
txt(l,755,'X = 0 na levom kraju grede. Prednja površina profila je Y = 0. Osnova za sve visine je osa šina Z = 0.',12.2,gray)
title(927,609,'Položaj cevi')
para(927,637,216,'Ose cevi su na Y = 54. Donja ravan obujmice je na Z = −55. Bloker se spušta sa −505 na −515. Ulaz je na Y = 122 i Z = 80. Visina priključaka vazduha je Z = 282.',12.5)
c.showPage()
page(3,'Nosač','Veza kolica i stege sa cevi Ø32')
tag(l,116,'UGRAĐEN NOSAČ     /     DC01')
tag(634,116,'RASTAVLJENA VEZA     /     SMER SKIDANJA PREMA NAPRED')
img('holder',l,144,537,350);img('exploded',600,144,548,350)
seg(594,142,594,490)
txt(l,503,'Levo je Zimmerov vijak. Ploča se završava na Z = 19, ispod ručice.',12,gray)
txt(606,503,'Kolica i stega   /   ploča N01   /   N02   /   cev   /   prednja polutka N03',12,gray)
seg(l,538,r,538)
item(l,559,341,1,'Predmontaža','Spojiti N02 i N01 sa dva M5 × 16 sa zadnje strane. Na šinu postaviti kolica i stegu. Zatim učvrstiti N01 sa osam vijaka M3 pre postavljanja cevi.')
item(421,559,338,2,'Postavljanje cevi','Uložiti cev spreda, poravnati visinu po vrhu zatvorenog blokera i postaviti N03 sa dva M5 × 35. Kontrolisati procep i ovalizaciju cevi.')
item(796,559,351,3,'Servis jednog mesta','Obezbediti podizni sklop i izolovati dovode. Isprazniti i oprati cev, odvojiti vodove i pridržati cev. Ukloniti prednju polutku i izvući cev ka +Y.')
note(l,694,1106,'Zamena O-ringa','Posle otpuštanja gornje spojnice osovina i bloker izlaze nadole. Za potpuno izvlačenje do ravni sedišta potrebno je približno 647–657 mm relativnog hoda. Ako nema mesta iznad transportera i tacne, skinuti cev sa obujmice i servisirati je na stolu.',78,False,12.4)
c.showPage()
page(4,'Montaža','Montažna ploča, vođice i krajnji oslonci')
tag(l,115,'N01   /   PLOČA 85 × 74 × 7    •    KOORDINATE OD OSE CEVI I ŠINE')
a,b,w,h=img('plate',l+20,160,336,295)
X=lambda x:a+w/2+(x+11.5)*w/101
Z=lambda z:b+h/2-(z+18)*w/101
dim(X(-54),X(31),150,'85')
for xx in (-54,31):seg(X(xx),150,X(xx),Z(19),gray,.6)
vdim(a-3,Z(19),Z(-55),'74')
for z in [19,-55]:seg(a-3,Z(z),X(-54 if z==19 else -31),Z(z),gray,.6)
c.setDash(5,3)
for xx in (0,-40):seg(X(xx),Z(23),X(xx),Z(-53 if xx==0 else -21),navy,.65)
seg(X(-57),Z(0),X(34),Z(0),navy,.65)
c.setDash()
for xx,word in [(-40,'HK'),(0,'CPC')]:
    box(X(xx)-16,Z(0)-9,32,18,white);txt(X(xx),Z(0)-7,word,11,navy,True,'c')
img('naked',423,149,341,246);img('end',796,147,351,254)
tag(428,115,'STEGA I KOLICA NA ŠINI')
tag(808,115,'LEVA PLOČA I GRANIČNIK')
txt(427,403,'Razmak osa 40. Slobodno između tela 8,15.',12,gray)
txt(807,403,'Četiri M8 po ploči. Raster 30 × 64.',12,gray)
table(l,463,[109,116,117,164],['Spoj','X lokalno','Z lokalno','Otvori na N01'],[
['HK','−40 ± 6,5','±15','4 × Ø3,4'],['CPC','±7,5','±14','4 × Ø3,4'],['N02','±23,5','−40','2 × Ø5,5']],27,12.2)
title(578,451,'Šine i letva')
para(578,478,565,'Dve MR12W po 880, na X = 60–940 i 960–1.840. Profil je prenet sa šine od 110 bez skaliranja. Svaka ima 22 prolaza Ø4,5 sa upuštenjem Ø8 dubine 4,5. Ose su X = 80 + 40i i 980 + 40i, i = 0…21. Na M4 × 10 ostaje 6 zahvata i 0,5 do vrha šine.',12.6)
title(l,592,'Zahvati vijaka')
para(l,619,505,'Za M3 × 10 ostaje 3 zahvata prema kataloškoj dubini 3,5. Zazor do cevi je 4 mm. Obujmica se obrađuje u paru sa umetkom 0,6. Dva suprotna vijka M5 po osi ulaze u zadnju polutku 9 i 11,7, uz 2 između vrhova. Graničnici koriste po dva M5 × 35 sa 8 zahvata.',12.4)
title(578,592,'Priprema grede')
para(578,619,566,'Profil je dug 1.880 sa po 10 za krajnje ploče. Na prednju stranu predviđena je letva 1.840 × 40 × 10. Posle zavarivanja proveriti deformaciju i završno obraditi zajedničku bazu za obe šine. Proveriti bočni pravac pre stezanja. Položaji M8 su Y = −45 i −15, Z = ±32.',12.4)
note(l,718,1106,'Pre izrade','Definisati zavare i obradu baze, tolerancije visine, efektivne dužine navoja, momente pritezanja i osiguranje. U STEP-u su navoji prikazani nazivnim omotačem.',60,True,11.4)
c.showPage()
page(5,'Promena formata','Raspon podešavanja i razmak kanistera')
para(l,114,1100,'Jednaki razmaci centriraju se oko X = 950. Krajnji graničnici su na X = 50 i 1.850. Srednji na X = 950 zaustavlja nosače sa obe strane prekida šina.',13.4)
for i,p in enumerate((300,310,200)):
    y=171+i*59;txt(l,y-3,'P = '+str(p),14,navy,True)
    x=lambda v:154+v*.514
    for aa in [60,960]:box(x(aa),y+3,880*.514,6,'#C8DAE2')
    for aa in [50,950,1850]:box(x(aa)-4,y-3,8,18,orange)
    for j in range(6):
        u=950+(j-2.5)*p
        box(x(u-54),y-6,85*.514,24,teal)
        dot(x(u),y+6,3.3,white);txt(x(u),y+21,u if isinstance(u,int) else int(u),11,ink,True,'c')
txt(154,336,'Položaji su prikazani po osi X. Narandžasti graničnici zaustavljaju ploču pre silaska kolica sa šine.',11.3,gray)
title(l,374,'Ograničenja šest nosača')
para(l,405,524,'Jedan nosač zauzima od X − 54 do X + 31. Leva tri centra imaju fizički interval 112–911, desna tri 1.012–1.811. Redosled se ne menja. Za prolaz bez dodira odvojiti ose više od 85 na istoj šini, odnosno više od 101 preko prekida.',12.7)
para(l,487,524,'Uz tri mesta po šini maksimalni razmak dva suseda je 714 na istoj šini i 1.359 preko prekida ako se ostala mesta sabiju do dodira. Teorijske granice za jednak, centriran raster su 124–335,2.',12.7)
para(l,551,525,'U skripti je uvedena probna rezerva 2 do graničnika i najmanje 110 između osa. Tada su centri u opsezima 114–909 i 1.014–1.809. Jednak, centriran raster je 128–334,4. Raster 120 udara u srednji graničnik, a 350 prelazi spoljni.',12.7)
title(602,374,'Ako su svi kanisteri široki 300')
table(602,406,[100,155,139,150],['Raster','Među telima','Po kraju','Zaključak'],[
['200','−100','300','Preklapanje'],['250','−50','175','Preklapanje'],['300','0','50','Dodir'],['310','10','25','Moguć razmak'],['334,4','34,4','−36','Preko kraja']],26,12.2,[4])
para(602,582,543,'Za ekscentrična grla podešavati ose prema stvarnim kotama grla, nezavisno od koraka tela. Test sa naizmeničnih ±20 prolazi za nosače. Ako su i tela centrirana na tim osama, lokalni korak 260 daje preklapanje od 40.',12.5)
note(l,681,1106,'Predlog za skalu promene formata','Laserski ugravirati podelu na licu profila iznad šine i indeks na ploči 24 desno od ose cevi. Podelu pomeriti za isti iznos tako da indeks očitava X cevi. Skala je predlog za graviranje. Pre uvođenja receptura kalibrisati svih šest osa prema grlima i proveriti paralaksu.',88)
c.showPage()
page(6,'Proračun','Masa, ugib i opterećenje kupljenih delova')
S=json.load(open('loads.json',encoding='utf8'))['scenarios']
fmt=lambda v,n=2:f'{v:.{n}f}'.replace('.',',')
tag(l,116,'OSLONCI NA OBA KRAJA    /    RASPON 1.900    /    UVRTANJE SPREČENO NA KRAJEVIMA')
data=[]
for k,n in [('gravity','Samo težina'),('base','Probni rad'),('packed','Gušći raster'),('thick','Deblji zid'),('light','Niži profil'),('heavy','Veće sile')]:
    d=S[k];data.append([n,str(d['H'])+' × 60 × '+str(d['t']),'200' if k=='packed' else '300',fmt(d['mass']),fmt(d['vertical_force'],1),fmt(d['w_mm'],3),fmt(d['twist_deg'],4),fmt(d['tip_y_total_mm'],3),fmt(d['combined_screen'])])
table(l,144,[156,146,82,112,107,135,130,147,91],['Slučaj','Profil','Raster','Masa kg','Fz N','Ugib Z mm','Uvrtanje °','Vrh po Y mm','K kolica'],data,25.5,12.3,[2],['l','l']+['r']*7)
para(l,335,1102,'Za probni rad usvojeno je ubrzanje 3 m/s² i dodatnih 20 N u svakoj osi po crevu na Z = 140. Teži slučaj koristi 5 m/s², 40 N po osi, glavu 3,5 kg i puno crevo 1,2 kg. Rezultati prikazuju idealizovanu gredu. Vrh po Y uključuje bočno savijanje i uvrtanje.',12.5)
title(l,390,'Šta se podiže')
para(l,419,527,'Greda sa šinama i priborom 19,12 kg. Svako od šest mesta 5,44 kg, uključujući pretpostavljenih 2,50 kg za glavu, 0,80 kg za pokretni deo punog creva i 0,344 kg proizvoda. Težište sklopa je približno (949,5 / 28,0 / 23,7). Pokretni delovi budućeg lifta nisu uračunati.',12.4)
title(l,516,'Krutost preseka 100 × 60 × 2')
para(l,543,527,'Model koristi E = 193 GPa, G = 74 GPa i 8.000 kg/m³. Za idealizovan profil bez radijusa Iy = 871.232 i J ≈ 828.407 mm⁴. Iz EI·w″ = M i GJ·θ′ = T slede ugib i ugao iz tabele. Pri P = 300 vertikalna promena na osi cevi sa uvrtanjem iznosi do 0,452. Reakcije na osloncima dostižu oko 401 N po strani.',12.4)
title(608,390,'Jedna kolica CPC MR12WN SU')
para(608,419,539,'Katalog daje C0 = 6.015 N i C100B = 3.233 N. Granični statički momenti X/Y/Z su 75,5 / 30,4 / 30,4 Nm. U probnom radu P = |Fy| + |Fz| = 109,7 N, a momenti su 6,02 / 2,86 / 0,75 Nm. Pokazatelj K je recipročna vrednost zbira P/C0 i tri odnosa |M|/M0. To je interna procena. Kombinaciju mora da potvrdi CPC.',12.4)
title(608,531,'Zimmer HK1200MW po osi X')
para(608,558,539,'Deklarisano držanje je 150 N pri 0,35 Nm na ručnom vijku. Uz probni faktor 3 traži se 60 N, odnosno 120 N u težem slučaju. Izmeriti silu posle pranja na stvarnoj šini i mazivu. Stega zadržava statički položaj po X. Vertikalnu osu obezbeđuje zaseban sistem.',12.4)
note(l,682,540,'Presek zavisi od dozvoljenog ugiba','Zid 2 štedi 4,51 kg prema zidu 3. Pri P = 128 ugib je 0,551 prema 0,401 mm. Ako su za sve rasporede tražene vrednosti ispod 0,50 mm, prvo proveriti deblji profil.',92,False,12)
note(599,682,549,'Prvo rasteretiti creva','U težem slučaju K pada na 2,45, ispod probnog cilja 3. Deblji profil sam ne rešava moment na kolicima. Izmeriti sile i mase, pa ponoviti proračun pre izbora pogona.',92,True,12)
c.showPage()
page(7,'Provera','Gornji sklop i provere pre prototipa')
tag(l,116,'POGON I DOVOD    /    PREDLOG')
img('head',l,150,226,352)
img('tip',l,526,226,195)
txt(l+113,732,'Ventil R03, otvoren 10',11.8,gray,False,'c')
title(303,117,'Cilindar i osovina')
para(303,145,392,'U11–U14 rezervišu prostor za pneumatski cilindar, klipnjaču i dva priključka. Razmatra se klip Ø32 sa klipnjačom Ø12 i hodom 10. Osovina Ø6 je produžena do Z = 145 otvoreno, odnosno 155 zatvoreno. Spoj sa blokerom ostaje slep, bez varenja osovine.',12.4)
para(303,255,392,'Pri povlačenju cilindra ventil se zatvara. Ostaje nominalno po 3 aksijalne rezerve u krajnjim položajima gornje spojnice. Proveriti ključ 17 kroz prozor širine 32,6, proklizavanje čaure, osiguranje i ponašanje pri gubitku vazduha.',12.4)
title(303,363,'Putanja creva')
para(303,391,392,'U03 završava na Y = 122, Z = 80. Za probno crevo Ø40 ostaviti pravih 50, zatim luk R150 naviše do Y = 322 i Z = 230. Spoljna granica je Y = 342. To je predlog prostora bez creva u STEP-u. Potvrditi radijus proizvođača i celu putanju dizanja. Obezbediti rasterećenje priključka.',12.4)
title(303,515,'Zazor pri uranjanju')
para(303,542,392,'Za grlo svetlog Ø48 i cev Ø32 nominalno ostaje 8 po radijusu. Pri visini kanistera 420 i otvorenom vrhu na razmaku d od unutrašnjeg dna, obujmica je najmanje 40 + d iznad vrha kanistera. U zatvorenom položaju rezervisati dodatnih 10 ispod blokera za otvaranje. Proveriti dno, ručku i grlo sva tri formata.',12.4)
seg(717,120,717,656)
title(739,117,'Provera STEP modela')
para(739,145,405,'Sklop sadrži 275 imenovanih instanci iz 33 modela. Proverene su veze, petlje, orijentacija ivica i pozicije. Za 31 model proverena je i analitička geometrija. Kod kolica i stege proverena je topologija i nominalni interfejs.',12.4)
para(739,241,405,'Od 37.675 parova, 540 ima dodir ili presek graničnih kutija. U 62 para kutije se samo dodiruju. Uzorkovanje 400 parova nije našlo prodor. Preostalih 78 uključuje komercijalne delove. Izvršiti punu proveru u CAD-u, uključujući tolerancije i kretanje.',12.4)
title(739,355,'Pristup i naleganje')
para(739,383,405,'Prav alat Ø8 iznad ručice ima najmanje 11 do ploče i 20 do graničnika u ispitivanim pozicijama. Potvrditi prilaz prstima i hod ručice. Proveriti podmazivanje kolica sa strane suprotne stezi. Na glavi M4 ima 0,5 do prolaza kroz kolica i 1,3 do REF stege.',12.4)
title(739,493,'Držanje cevi u obujmici')
para(739,521,405,'Za probni teret 77,7 N i faktor 3, potrebna normalna sila iznosi oko 1,55 kN pri μ = 0,15 ili 2,91 kN pri μ = 0,08. To je zbir na dodiru, a ne prednapon pojedinačnog vijka. Ispitati mokru cev, obrtanje i ovalizaciju zida 1,5. Razmotriti dodatan aksijalni oslonac na glavi.',12.4)
note(303,677,845,'Otvoreno pre odobrenja','Potvrditi pritiske proizvoda i vazduha, izbor cilindra, osiguranje donje vođice i navoja, drenažu, materijale zaptivki i režim pranja. Proveriti uzorak stege, uvoz u Inventor, stvarna creva i dinamiku vertikalnog pogona. Ispitati zaptivanje i ponovljivost na jednoj stanici.',99,True,12.1)
c.showPage()
page(8,'Sastavnica','Sastavnica celog sklopa')
para(l,110,1095,'33 različita modela   /   275 fizičkih instanci   /   Količine predstavljaju tela u modelu. Klipnjača se nabavlja sa cilindrom. Stavke REF zahtevaju potvrdu.',12.4)
table(l,141,[74,339,75,219,399],['Poz.','Deo','Kom.','Materijal ili izvor','Napomena'],[q[:5] for q in rows()],16.95,10.8,(),['l','l','c','l','l'])
note(l,727,1106,'Nabavka i obuhvat ponude','Ponuda 181e/26 polazi od četiri mesta uz proširenje na šest i navodi INA ili SKF. Potvrditi zamenu sa CPC i Zimmer, dužinu 880 i režim podmazivanja.',54,True,11.1)
c.showPage();c.save()


