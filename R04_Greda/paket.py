import zipfile,shutil,hashlib,sys,csv,json,collections,subprocess
from pathlib import Path
out=Path('Za_pregled')
out.mkdir(exist_ok=True)
parts=out/'CAD';doc=out/'Proracun'
def put(src,dest):
    src=Path(src);dest.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,dest/src.name)
for name in '00_POCNI_OVDE.txt DC001_Greda_6_R04.stp DC001_Greda_Izvestaj_R04.pdf DC001_Pregled_R04.html Sastavnica_R04.csv'.split():put(name,out)
for name in 'DC001_Stanica_R04.stp DC001_Stanica_Rastavljeno_R04.stp DC001_Greda_6_Flat_R04.stp build.py combine.py gcad.py model_dc.py rail.py step_dc.py upper.py loads.py check_parts.py interference.py layout_check.py mesh.py renders.py preview.py report.py sastavnica.py varijante.py views.cjs OBNOVA.txt placements.json Pozicije.csv exploded.json upper_tmp/verify_upper.py'.split():put(name,parts)
for name in 'Analiza_ulaza.txt upper_notes.txt upper_tmp/upper_validation.txt upper_tmp/upper_closed.txt Provera_delova.txt Provera_polozaja.txt candidate_pairs.csv proracun.txt loads.json Raster_i_ugib.csv compilation.log'.split():put(name,doc)
for folder in ['Parts','Ulaz','Varijante','../R03']:
    orig=Path(folder)
    for src in orig.rglob('*'):
        if not src.is_file() or src.suffix.lower() in ['.pyc','.zip'] or '__pycache__' in str(src):continue
        put(src,parts/orig.name/src.relative_to(orig).parent)
for src in Path('render').glob('*.png'):put(src,out/'Prikazi')
checks=[]
for p in ('candidate_pairs.csv','Varijante/P200_parovi.csv','Varijante/P310_parovi.csv'):
    cnt=collections.Counter()
    for r in csv.DictReader(open(p,encoding='utf-8-sig')):
        cnt[r['nalaz']]+=int(r['broj_parova'])
    assert cnt['NO_SAMPLE_HIT']==400 and cnt['VENDOR_REVIEW']==78 and cnt['CONTACT_BOX']==62 and sum(cnt.values())==540
    checks.append(p+'  /  '+str(dict(cnt)))
with zipfile.ZipFile('Ulaz/Agro_Chemie_CPC_Zimmer_STEP.zip') as source:
    for a in source.namelist():
        if a.endswith('/'):continue
        assert (parts/'Ulaz'/a).read_bytes()==source.read(a),a
checks.append('Ulaz • sadržaj izvornog ZIP paketa se poklapa sa kopijama za isporuku.')
for fil in ['01_BLOKER.stp','03_SEDISTE.stp','04_VODJICA.stp','05_O_RING_2118.stp']:
    assert (parts/'Parts'/fil).read_bytes()==(parts/'R03'/fil).read_bytes()
for src in ['03_CPC/12WN-SU-ZU-block.STEP','02_Stega/HK1200MW_CPC_MR12W_REF.step']:
    assert (parts/'Parts'/Path(src).name).read_bytes()==(parts/'Ulaz'/src).read_bytes()
checks.append('Četiri nepromenjena dela R03, ulazna kolica i stega identični su izvornim datotekama.')
from pypdf import PdfReader
p=PdfReader(str(out/'DC001_Greda_Izvestaj_R04.pdf'))
assert len(p.pages)==8 and all('DC-001' in page.extract_text() for page in p.pages)
checks.append('PDF • 8 listova, sklop od 275 instanci, 33 definicije tela.')
scope=json.loads((parts/'placements.json').read_text())
assert len(scope)==275 and len(set(x[1] for x in scope))==275
assert all((parts/row[0]).is_file() for row in scope)
assert len({x[0] for x in scope})==33 and len(list((parts/'Parts').glob('*')))==33
bom=list(csv.reader((out/'Sastavnica_R04.csv').open(encoding='utf-8-sig'),delimiter=';'))[1:]
assert {r[5]:int(r[2]) for r in bom}==dict(collections.Counter(x[0] for x in scope))
import re,base64
html=(out/'DC001_Pregled_R04.html').read_text(encoding='utf-8')
arr,exp,geo=json.loads(re.search(r'id="dataset">(.*?)</script>',html,re.S)[1])
assert len(geo)==33 and all(base64.b64decode(g)==Path('meshes',k+'.bin').read_bytes() for k,g in geo.items())
assert arr==[[Path(n).stem,label,t] for n,label,t in scope]
js=html.split('<script>')[1].split('</script>')[0]
subprocess.run(['node','--check'],input=js.encode('utf8'),check=True)
checks.append('Pregled • 33 mreže, 275 nominalnih instanci i sintaksa JavaScript provereni. Stvarni prikaz WebGL u pregledaču nije potvrđen.')
checks.append('Pre izdavanja obavezni su kontrola u CAD-u, potvrda dobavljačkih komponenti i proračun sa stvarnim opterećenjima.')
(doc/'Provera_paketa.txt').write_text('\n'.join(checks),encoding='utf-8-sig')
files=sorted(p for p in out.rglob('*') if p.is_file() and p.name not in ['SHA256.txt','DC001_Agro_Chemie_R04.zip'] and '__pycache__' not in str(p))
sha=out/'SHA256.txt'
sha.write_text('\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(out).as_posix() for p in files),encoding='utf8')
pack=out/'DC001_Agro_Chemie_R04.zip'
with zipfile.ZipFile(pack,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files+[sha]:z.write(p,p.relative_to(out).as_posix())
with zipfile.ZipFile(pack) as z:
    assert not z.testzip()
    print('Verified',len(z.namelist()),'files in ZIP',pack.stat().st_size,'bytes',flush=True)
    trial=Path('kontrola_iz_zipa')
    trial.mkdir(exist_ok=True)
    for a in z.namelist():
        if a.startswith('CAD/') and not a.startswith('CAD/Parts/') and not a.endswith('Flat_R04.stp'):z.extract(a,trial)
    result=subprocess.run([sys.executable,'build.py','--flat'],cwd=trial/'CAD',check=True,capture_output=True)
    for name in ['DC001_Greda_6_R04.stp','DC001_Greda_6_Flat_R04.stp','DC001_Stanica_R04.stp','DC001_Stanica_Rastavljeno_R04.stp','placements.json','Pozicije.csv']:
        assert (trial/'CAD'/name).read_bytes()==Path(name).read_bytes(),name
    print('Identical 4 STEP files, positions and CSV after isolated build')
    subprocess.run([sys.executable,'build.py','175','485','795','1105','1415','1725'],cwd=trial/'CAD',check=True,capture_output=True)
    alt=json.loads((trial/'CAD'/'placements.json').read_text())
    assert [v[2][0] for v in alt if v[1].endswith('_N01_Plate')]==[175,485,795,1105,1415,1725]
    print('Alternate assembly PASS')
