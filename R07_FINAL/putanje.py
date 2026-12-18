from cad_ref import *
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir
from math import hypot
D=parts()
def key(s):return next(k for k in D if k.startswith(s))
w=table('Putanje','A B dx dy dz razmak_mm prodor_mm3')
def probe(a,b,x=0,y=0,z=0):
 a,b=key(a),key(b)
 s=move(D[a][1],(x,y,z));t=D[b][1]
 d=BRepExtrema_DistShapeShape(s,t).Value();v=0.
 if d<1e-6:
  op=BRepAlgoAPI_Common(s,t);assert op.IsDone()
  v=props(op.Shape())[0]
 w([a,b,x,y,z,round(d,6),round(v,5)])
for z in (0,2,50,94,95,96,130,550,620):
 for a,b in [('N06_','N04'),('N06_','N05'),('N06B','N04'),('U02A','N04'),('U01','N05'),('03_','N04')]:
  probe('DC01_'+a,'NC01_'+b,z=z)
for h in (0,10,12,13,14,19):
 for a,b in [('U08','U07A'),('U08','U06'),('01_','03_'),('02_','04_'),('02_','U06'),('U08','U07C')]:
  probe('DC01_'+a,'DC01_'+b,z=12-h)
for x in (0,150):
 for z in (0,50,95,130,155,175,200,230,260,310,500,620):
  probe('DC01_U03','PG_Z03_Spusteni_krak_L',x=x,z=z)
  probe('DC01_U03','PG_Z03_Gornji_prihvat_L',x=x,z=z)
# Reserved axial tool space at TC, radius 40, 80 mm, starting at mating plane.
D['ALAT_R40']=[None,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(200,150,1543.244),gp_Dir(0,-70,171.244)),40,80).Shape()]
for x in (0,90,100,150):
 for b in ('PG_Z03_Spusteni_krak_L','PG_Z03_Gornji_prihvat_L','PG_R03P','PG_Z19_M8x75_REF_L_g1','PG_Z07_Meh_REF_L'):
  for z in (0,50):probe('ALAT_R40',b,x=x,z=z)
for b in ('DC01_P01_','DC01_U07C','DC01_U07B','DC01_P02'):probe('ALAT_R40',b)
for z in (0,250,500,510,-10):
 for a,b in [('PG_Z02_C','PG_Z10_Nos'),('PG_Z11_S','PG_Z10_Nos'),('PG_Z10_K','PG_Z10_G'),('PG_Z03_S','PG_R03P'),('PG_Z19_M8x75_REF_L_d','PG_R03P'),('PG_Z08','PG_Z04_K')]:
  probe(a,b,z=500-z)
for dx in (-90,-85,0,707,710):
 for a in ('NC01_HK120','NC01_N01','NC01_MR'):
  probe(a,'NC_G04_Granicnik_'+('1' if dx<=0 else '2'),x=dx)

D['KRATAK_R40']=[None,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(200,150,1543.244),gp_Dir(0,-70,171.244)),40,55).Shape()]
for z in (0,50,100,130,160,180,200,250,300):
 for b in ('PG_Z03_Spusteni_krak_L','PG_Z03_Gornji_prihvat_L','PG_Z19_M8x75_REF_L_g1','PG_Z19_M8x75_REF_L_g2'):
  probe('KRATAK_R40',b,x=150,z=z)
for x in (147,119,181):
 for z in (100,130,150,180,200):
  for b in ('PG_Z19_M8x75_REF_L_g1','PG_Z19_M8x75_REF_L_g2'):
   probe('DC01_U03',b,x=x,z=z)
