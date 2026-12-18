"""Generisanje izvedenih STEP R07 iz izvorne verzije a688835 bez promene originala."""
from pathlib import Path
import argparse,subprocess,sys,json,tempfile
base=Path(__file__).resolve().parent
a=argparse.ArgumentParser()
for k,v in dict(P=1590.,K=390.,E=220.,d=500.,h=12.,z=0.,head=1,flag=0.).items():a.add_argument('--'+k,type=type(v),default=v)
a.add_argument('--parallel',action='store_true')
a.add_argument('--X',type=float,nargs=6,default=[200,500,800,1100,1400,1700])
p=a.parse_args()
if not(1542.5<=p.P<=1650 and 350<=p.K<=460 and p.K>=p.P-1220 and 220<=p.E<=260 and 0<=p.z<=620 and 0<=p.flag<=1):a.error('Granice P/K/E/z/flag ili meh')
if not (115<=p.X[0] and p.X[2]<=908 and 1015<=p.X[3] and p.X[5]<=1808 and min(b-a for a,b in zip(p.X,p.X[1:]))>=100):a.error('X izvan REF opsega')
out=Path(tempfile.mkdtemp(prefix='REF_',dir=base))
def adapt(name,changes):
 s=(base/'STEP'/name).read_text(encoding='utf8')
 for old,new in changes:
  assert old in s,old
  s=s.replace(old,new)
 (out/name).write_text(s,encoding='utf8')
adapt('pg07.py',[('1590., 390., 220.',f'{p.P}, {p.K}, {p.E}'),('j - 1509.5','j - (2709.5+K-P)')])
adapt('dc07.py',[('59.5,115.5',f'59.5,{115.5+p.flag}')]+([('10.6,51.3','10.56,51.3')] if p.parallel else []))
adapt('build07.py',[('z<=500','z<=620'),('z=0..500','z=0..620'),('y=145.',f'y={p.E-75}'),('x,258,',f'x,{p.E+38},'),(',220,',f',{p.E},'),('950+(i-3.5)*pitch',repr(p.X)+'[i-1]'),("'pitch':pitch",f"'X':{p.X}")])
(out/'REF.json').write_text(json.dumps(vars(p),indent=2))
subprocess.run([sys.executable,'-B','-c',f"import build07;build07.build(build07.ROOT,d={p.d},h={p.h},z={p.z},head={p.head})"],cwd=out,check=True)
print(out.name)
