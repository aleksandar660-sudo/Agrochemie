"""DC001 R07 REF. Python 3.12, cadquery-ocp 7.8.1.1.post1, numpy. mm."""
import os,csv,itertools
from pathlib import Path
import numpy as np
from OCP.STEPControl import STEPControl_Reader
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.gp import gp_Trsf,gp_Vec
from OCP.TopLoc import TopLoc_Location
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
os.chdir(Path(__file__).parent)
def table(name,h):
 w=csv.writer(open(name+'.csv','w',encoding='utf-8-sig',newline=''),delimiter=';')
 w.writerow(h.split());return w.writerow
def props(s):
 g=GProp_GProps();BRepGProp.VolumeProperties_s(s,g)
 return g.Mass(),np.array(g.CentreOfMass().Coord())
def read(p):
 r=STEPControl_Reader();r.ReadFile(str(p));assert r.TransferRoots()
 s=r.OneShape();b=Bnd_Box();BRepBndLib.AddOptimal_s(s,b,False,False)
 e=TopExp_Explorer(s,TopAbs_SOLID);n=0
 while e.More():n+=1;e.Next()
 return s,np.array(b.Get()).reshape(2,3),*props(s),BRepCheck_Analyzer(s).IsValid(),n
def move(s,x):
 t=gp_Trsf();t.SetTranslation(gp_Vec(*x));return s.Moved(TopLoc_Location(t))
def parts():
 cache={};out={}
 for a,name,f,x,y,z,_ in list(csv.reader(open('STEP/Pozicije_R07.csv',encoding='utf-8-sig'),delimiter=';'))[1:]:
  if f not in cache:
   p=Path('STEP/Parts',f)
   cache[f]=read(p if p.exists() else Path('../R04_Greda/Parts',f))
  s,b,v,c,valid,n=cache[f];u=np.array([x,y,z],float)
  out[name]=[f,move(s,u),b+u,v,c+u,valid,n,u]
 return out
def rho(f):
 return 1200 if f.startswith(('05_','U05','PG_Z07','N09_','PG_Z06','PG_Z13_Remen_')) else 2700 if f.startswith(('P01_','P02_','PG_Z12','PG_Z10_IMT')) else 8000 if f.startswith(('0','U')) else 7850
def moving(k):return not k.startswith('PG') or k.startswith(tuple('PG_Z'+i for i in ['01','02','03','08','10_Klip','11','19']))
def check():
 data=parts()
 bom=table('BOM','instanca izvor valid tela mm3 kg_m3_REF kg_REF pokretno Xcg Ycg Zcg xmin ymin zmin xmax ymax zmax')
 for k,(f,s,b,v,c,ok,n,u) in data.items():
  bom([k,f,ok,n,round(v,4),rho(f),round(v*rho(f)*1e-9,7),int(moving(k)),*np.round(c,4),*np.round(b.flatten(),5)])
 print('BOM',len(data),flush=True)
 w=table('Uvoz','STEP valid tela mm3 razlika_mm3 xmin ymin zmin xmax ymax zmax')
 for p in sorted(Path('STEP').glob('*.stp')):
  s,b,v,c,ok,n=read(p)
  tag=p.stem.split('_')[1]
  delta=v-sum(d[3] for k,d in data.items() if tag=='R07' or k.startswith(tag))
  w([p.name,ok,n,round(v,3),round(delta,4),*np.round(b.flatten(),4)])
 print('STEP',flush=True)
 w=table('Parovi','A B razmak_mm presek_mm3')
 cache={}
 for a,b in itertools.combinations(data,2):
  f,s,x,_,_,_,_,u=data[a];g,t,y,_,_,_,_,v=data[b]
  gap=np.maximum(y[0]-x[1],x[0]-y[1])
  if max(gap)>2.00001:continue
  key=f,g,tuple(np.round(v-u,6))
  if key not in cache:
   dist=BRepExtrema_DistShapeShape(s,t);d=dist.Value() if dist.IsDone() else -1
   vol=0
   if d<1e-6 and max(gap)<-1e-6:
    op=BRepAlgoAPI_Common(s,t)
    vol=props(op.Shape())[0] if op.IsDone() else -1
   cache[key]=round(d,6),round(vol,5)
  w([a,b,*cache[key]])
 print('pairs',len(cache))
if __name__=='__main__':check()
