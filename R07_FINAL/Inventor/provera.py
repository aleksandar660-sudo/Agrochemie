from pathlib import Path
import csv,re,math,os
os.chdir(Path(__file__).resolve().parents[1])
s=Path('Inventor/Sklop_R07.iLogicVb').read_text(encoding='utf8')
P=list(csv.reader(open('STEP/Pozicije_R07.csv',encoding='utf-8-sig'),delimiter=';'))[1:]
B=list(csv.DictReader(open('BOM.csv',encoding='utf-8-sig'),delimiter=';'))
assert len(P)==len(B)==352
D={f:(float(a),float(b),float(l),r=='True') for f,a,b,l,r in re.findall(r'Case "([^"]+)"\s+Return Turned\(name,([\d.]+),([\d.]+),([\d.]+),(True|False)\)',s)}
assert len(D)==10
reused={}
for (group,key,f,x,y,z,_),b in zip(P,B):
 assert key==b['instanca'] and f==b['izvor']
 assert any((Path(d)/f).is_file() for d in ['STEP/Parts','../R04_Greda/Parts'])
 assert bool(int(b['pokretno']))==(group!='PG' or bool(re.search(r'^PG_Z(01|02|03|08|10_Klip|11|19)',key)))
 if f in D:
  a,i,l,r=D[f]
  assert abs(math.pi*(a*a-i*i)*l/4-float(b['mm3']))<0.01
  assert abs(float(b['zmin'])-float(z)+(l if r else 0))<.0001
 if group=='DC':
  t=(f,float(x)-300*(int(key[3])-1),y,z)
  assert reused.setdefault(key[4:],t)==t
assert len(reused)==25 and len({p[2] for p in P})==70
assert [sum(p[0]==g for p in P) for g in ('PG','NC','DC')]==[61,141,150]
print('REF OK | 10 profiles, 60 STEP, 61 PG + 141 NC + 6 x 25 DC = 352 | NO Inventor runtime')
