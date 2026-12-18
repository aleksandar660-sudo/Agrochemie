"""Dodatni uvoz triju izvedenih sklopova. CG ovde označava centroid zapremine."""
from cad_ref import *
a=read(Path('Varijante/N06_Paralelna.stp'))
b=read(Path('STEP/Parts/N04_Gnezdo_REF.stp'))
assert a[4] and b[4]
for z in (0,2,50,95,130):
 print(z,BRepExtrema_DistShapeShape(move(a[0],(0,0,z)),b[0]).Value())
for f in ('REF_Bokovi','h10','servis'):
 _,bb,v,c,ok,n=read(Path('Varijante',f+'.stp'))
 assert ok and n==(346 if f=='servis' else 352)
 print(f,bb,v,c,ok,n,flush=True)

