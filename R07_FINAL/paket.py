"""R07.5. Deterministički ZIP iz pregledanog popisa datoteka. Python 3.12."""
import os,sys,re,hashlib,zipfile,csv
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
R=Path('R07_FINAL')
Z=R/'DC001_R07_Kompletan_paket.zip'
S=Z.with_suffix('.zip.sha256')
M=Path('SHA256SUMS.txt')
def sha(b):return hashlib.sha256(b).hexdigest()
def line(name,data):return sha(data)+'  '+str(name)+'\n'
def scan(name,b):
 p=Path(name)
 if p.is_absolute() or '..' in p.parts or ':' in name or '\\' in name or name.startswith('.') or p.suffix.lower() not in '.md .py .txt .csv .json .html .stp .step .ilogicvb .pdf .png .cmd'.split():raise ValueError(name)
 if p.suffix in ('.pdf','.png'):
  assert b.startswith(b'%PDF' if p.suffix=='.pdf' else b'\x89PNG')
  return
 s=b.decode('latin1' if Path(name).suffix.lower() in ('.step','.stp') else 'utf-8-sig')
 for pat in (r'(?<![\w.+-])[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',r'(?i)([a-z]:\\users\\|181e[/_-]26|github_pat_\w+|gh[pousr]_[A-Za-z0-9]{25,}|-----BEGIN [A-Z ]*PRIVATE KEY|\+381[ -]?\d|mail[t]o:)'):
  if '@' in pat and '@' not in s:continue
  if re.search(pat,s):raise ValueError('Proveri '+name+' '+str(re.search(pat,s).start()))
def contents():
 names=(R/'Sadrzaj.txt').read_text(encoding='utf8').splitlines()
 assert sorted(set(names))==names
 for n in names:
  b=Path(n).read_bytes()
  if n.endswith(('01_ZADATAK_R07.md','01_ZADATAK_ZA_CODEX.md','loads.py')):
   s=b.decode('utf-8-sig')
   s=re.sub(r'(?i)ponuda? 181[e]/26 [^\n]*?(?:proširenjem\.|SKF\.)','',s)
   s=re.sub(r'U ponudi 181[e]/26 .*?šest\.','',s)
   s=s.replace(' iz ponude ostaju',' ostaju')
   b=s.encode()
  scan(n,b)
  yield n,b
def build():
 files=dict(contents())
 files[M.name]=''.join(line(n,b) for n,b in files.items()).encode()
 target=Z.with_suffix('.zip.tmp')
 with zipfile.ZipFile(target,'w') as z:
  for n,b in files.items():
   info=zipfile.ZipInfo(n,(2026,12,18,0,0,0))
   info.create_system=0
   z.writestr(info,b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
 with zipfile.ZipFile(target) as z:assert z.testzip() is None
 target.replace(Z)
 S.write_bytes(line(Z.name,Z.read_bytes()).encode())
def check():
 if M.exists():
  sums=M.read_text(encoding='utf8')
  read=lambda n:Path(n).read_bytes()
 else:
  assert line(Z.name,Z.read_bytes())==S.read_text()
  z=zipfile.ZipFile(Z);assert z.testzip() is None
  sums=z.read(M.name).decode()
  read=z.read
 names=[]
 for row in sums.splitlines():
  h,n=row.split('  ',1);names.append(n)
  assert not Path(n).is_absolute() and '..' not in Path(n).parts and ':' not in n
  b=read(n);scan(n,b);assert sha(b)==h,n
 assert names==sorted(set(names))
 assert names==read('R07_FINAL/Sadrzaj.txt').decode().splitlines()
 if not M.exists():
  assert sorted(z.namelist())==sorted(names+[M.name])
  for n,b in contents():assert b==read(n),n
  z.close()
 print('OK SHA256',len(names),'files', 'directory' if M.exists() else 'ZIP CRC + repository')
if __name__=='__main__':
 if sys.argv[1:]==['--build']:build()
 elif sys.argv[1:]!=['--check']:sys.exit('Use --check or --build')
 check()
