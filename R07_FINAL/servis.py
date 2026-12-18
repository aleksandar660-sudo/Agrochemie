"""Granica celog pravolinijskog vađenja po +Z, fiksne X ose i d. mm."""
from pathlib import Path
import os,csv,math
os.chdir(Path(__file__).parent)
def load(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig'),delimiter=';'))
B=load('BOM')
P={(p['A'],p['B']):float(p['razmak_mm']) for p in load('Parovi')}
with open('Servis.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('DC h parovi odvojeni_kutijom kontakt_N05 N06_N04 U02B_N04 donja_granica_mm kriticni_par'.split())
 for i in range(1,7):
  name='DC0'+str(i)
  for h in (0,10,12):
   n=0;pad=0;flank=0;branch=0;dmin=(1000,'')
   for a in B:
    k=a['instanca']
    if not k.startswith(name):continue
    dz=12-h if k[5:].startswith(('01_','02_','05_','U08_','P01B_')) else 0
    for b in B:
     j=b['instanca']
     if j.startswith(name):continue
     # Moving AABB includes z=0..620, retained ring for conservative external envelope.
     g=[]
     for t in 'xyz':
      off=dz if t=='z' else 0
      g.append(max(float(a[t+'min'])+off-float(b[t+'max']),float(b[t+'min'])-float(a[t+'max'])-off-(620 if t=='z' else 0)))
     d=math.sqrt(sum(max(0,x)**2 for x in g))
     if d>1e-5:n+=1
     elif '_N06_' in k and '_N05_' in j:
      assert abs(float(a['zmin'])-float(b['zmax']))<1e-6
      pad+=1;continue
     elif '_N04_' in j and ('_N06_' in k or '_U02B_' in k):
      # N04 is a fixed 95 mm prism. N06 is another prism.
      # U02B starts 82 above N05: its intersection with the N04 height
      # interval can only shrink on lifting. Bound by initial 3D separation.
      if '_N06_' in k:flank+=1
      else:
       branch+=1;assert float(a['zmin'])>float(b['zmin'])
      d=P[j,k];assert d>0
     else:raise ValueError((k,j,g))
     dmin=min(dmin,(d,k+' / '+j))
   assert n+pad+flank+branch==25*327 and (pad,flank,branch)==(1,1,1)
   w.writerow([name,h,25*327,n,pad,flank,branch,round(dmin[0],5),dmin[1]])

# Sweep one rigid moving system against all fixed PG envelopes (h0..12, z0..620).
# Bellows occupy a variable length inside a coaxial annulus r28..37.
with open('PG_hod.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['deo','prepreka','metoda','granica_mm','d'])
 for a in B:
  if a['pokretno']!='1':continue
  k=a['instanca']
  for b in B:
   if b['pokretno']!='0':continue
   j=b['instanca'];g=[]
   for t in 'xyz':
    delta=510+(632 if k.startswith('DC') else 0)
    back=float(a[t+'min'])-float(b[t+'max'])-(10 if t=='z' else 0)
    front=float(b[t+'min'])-float(a[t+'max'])-(delta if t=='z' else 0)
    if t=='z' and j.startswith('PG_Z07'):back=float(a[t+"min"])-float(b[t+"max"]) # same d on both upper edges
    g.append(max(back,front))
   d=math.sqrt(sum(max(0,x)**2 for x in g))
   mode='kutije';at='-10..510'
   if d<1e-6:
    assert a['Xcg']==b['Xcg'] or 'R03P' in j or 'Z03' in k,(k,j)
    mode='radijalno'
    if k.startswith('PG_Z01'):
     d=next(m for key,m in [('R03P',3),('Z04',12.5),('Z05',.025),('Z06',.15),('Z07',3)] if key in j)
    elif k.startswith('PG_Z03_Gornji') and 'Z07' in j:d=0;mode='naleganje_meha'
    elif k.startswith('PG_Z10_Klip'):d=.15 if j.endswith('_Nos') else 1.5
    else:raise ValueError((k,j))
   if d<50:w.writerow([k,j,mode,round(d,5),at])
