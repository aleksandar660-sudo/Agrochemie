from cad_ref import *
from hashlib import sha256
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt
def common(a,b):
 op=BRepAlgoAPI_Common(a,b)
 assert op.IsDone()
 return props(op.Shape())[0]
r=table('Preklop','D deo_R03 SHA256_R03 deo_R07 SHA256_R07 mm3_R03 mm3_zajedno')
a={};b={}
for i in range(1,6):
 p=next(Path('../R03').glob('0%d_*.stp'%i));q=next(Path('../R04_Greda/Parts').glob('0%d_*.stp'%i))
 a[i],box,v,*_=read(p);b[i]=read(q)[0]
 if i!=2:assert p.read_bytes()==q.read_bytes()
 match=common(a[i],b[i]);assert abs(match-v)<.0001
 r([i,p.name,sha256(p.read_bytes()).hexdigest(),q.name,sha256(q.read_bytes()).hexdigest(),v,match])
w=table('Ventil','h pomak A B presek_mm3 razmak_mm')
for h in (0,10,12):
 for i,j in [(1,2),(1,3),(2,4),(2,3),(5,3),(5,1)]:
  s=move(b[i],(0,0,10-h));t=move(b[j],(0,0,10-h)) if j<=2 else b[j]
  w([h,10-h,i,j,common(s,t),BRepExtrema_DistShapeShape(s,t).Value()])

