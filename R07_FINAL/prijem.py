"""R07.5 • PDF za prijem i grupisana sastavnica."""
import csv,os,itertools
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
os.chdir(Path(__file__).parent)
def read(name):return list(csv.reader(open(name+'.csv',encoding='utf-8-sig'),delimiter=';'))[1:]
b=read('BOM')
with open('03_BOM_R07.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('pozicija sklop STEP komada kruta_translacija_kom kg_REF_pojedinacno kg_REF_ukupno kg_REF_pokretno'.split())
 for i,(file,group) in enumerate(itertools.groupby(sorted(b,key=lambda r:(r[0][:2],r[1])),key=lambda r:r[1])):
  g=list(group);n=sum(int(r[7]) for r in g);kg=float(g[0][6])
  w.writerow([i+1,g[0][0][:2],file,len(g),n,kg,round(kg*len(g),6),round(kg*n,6)])
assert i==69
for k,f in [('A','arial'),('B','arialbd')]:pdfmetrics.registerFont(TTFont(k,'C:/Windows/Fonts/'+f+'.ttf'))
c=Canvas('DC001_R07_Prijem.pdf',pagesize=(842,595),invariant=1)
c.setAuthor('DC001');c.setTitle('R07 • Prijem koncepta')
ink='#12334B';green='#007567';red='#AE401F';gray='#4D677B'
def label(x,y,value,size=10,col=ink,style='A',limit=790):
 assert pdfmetrics.stringWidth(value,style,size)<limit,value
 c.setFillColor(col);c.setFont(style,size);c.drawString(x,y,value)
def head(i,title):
 label(30,548,title,22,ink,'B');label(650,551,'DC-001     /     R07     •     '+str(i)+' / 5',12,green,'B')
 for y in (529,42):
  c.setStrokeColor(green);c.line(30,y,812,y)
 label(30,20,'KONCEPT   /   NIJE ZA IZRADU',10,red,'B');label(530,20,'18.12.2026.    •    Faza 1    /    Digitalne provere    •    mm',10,gray)
head(1,'Prijem za mašinski biro')
c.drawImage('Slike/Iso.png',30,216,402,295,preserveAspectRatio=True)
for j,(num,desc) in enumerate([('126,45 kg','Pokretni teret sa sadržajem i priborom REF'),('2.610 N','Potrebno sa faktorom 1,5 prema nominalnih 2.750 N'),('325 N','Idealno izvijanje Ø6 prema potisku 483 N'),('47 mm','Put do mirovanja pri 300 mm/s i odzivu 100 ms')]):
 y=467-j*66
 label(453,y,num,22,red if j==2 else green,'B');label(453,y-18,desc,11)
label(30,206,'Jedna ravna ploča na 1.590   /   dve osovine   /   šest mesta   /   bez creva, merača i konačnog rama',12,ink,'B')
for j,s in enumerate(['Prošlo je 10 od 60 testova. Još 11 ima negativan rezultat, uključujući namerne kolizije. Za 39 nedostaje potpuna provera.',
 'Pre izbora pogona proveriti Ø6 sa dodatnim vođenjem, ograničiti hod ventila i dokazati nezavisno zadržavanje tereta.',
 'Za probu razmotriti A sa odvojivom N06, paralelne bokove, h10, zastavicu +0,5 i prostor alata R40 × 55. Potvrditi uzorke.',
 'STEP i parametarski generator su predati. Inventor 2026 i fizička ispitivanja nisu izvršeni. Dosije sa formulama je IZVESTAJ.md.',
 'Sledeći listovi daju zapis prijema. Kriterijumi, status i putanje dokaza nalaze se u 05_Testovi_R07.csv.']):
 label(30,174-24*j,s,10.8)
c.showPage()
rows=read('05_Testovi_R07')
for i in range(4):
 head(i+2,'Matrica provera    /    '+rows[i*15][0]+' – '+rows[i*15+14][0])
 for x,t in [(30,'TEST'),(92,'STATUS'),(212,'NALAZ I GRANICA PROVERE')]:label(x,504,t,10,gray,'B')
 for j,(id,task,crit,status,desc,path) in enumerate(rows[i*15:(i+1)*15]):
  y=479-29*j
  if j%2==0:c.setFillColor('#EFF5F6');c.rect(29,y-8,782,26,fill=1,stroke=0)
  label(34,y,id,10,ink,'B');label(92,y,status,9,green if status=='PROŠAO' else red if status=='NIJE PROŠAO' else gray,'B')
  size=min(10,590/pdfmetrics.stringWidth(desc,'A',1))
  label(212,y,desc,size)
 c.showPage()
c.save()
