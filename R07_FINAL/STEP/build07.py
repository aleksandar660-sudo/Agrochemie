"""DC001 R07 neutral geometry. Usage: python -B build07.py [--d 500] [--h 12] [--z 0] [--head 3].
Default state: d500, six open valves, six seated heads. No machine control.
"""
from pathlib import Path
import argparse, json, sys, csv, math
ROOT=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT.parents[1]/'R04_Greda'))
import combine
from dc07 import R4,PARTS,develop,TH
from pg07 import build_pg

def build(out,d=500.,h=12.,z=0.,head=3,pitch=300.):
    if not -10<=d<=510 or h not in (0.,10.,12.) or not 0<=z<=500 or not 1<=head<=6 or not 200<=pitch<=300:
        raise ValueError('Opseg d=-10..510, h=0,10,12, z=0..500, head=1..6, pitch=200..300.')
    gen=out/'Parts'
    gen.mkdir(parents=True,exist_ok=True)
    develop(gen)
    pg=build_pg(gen,d)
    rail=1837.-d
    y=145.
    nc=[]
    dc=[]
    raw=json.loads((R4/'placements.json').read_text(encoding='utf-8'))
    for f,key,(a,b,c) in raw:
        if key.startswith('G'):
            nc.append((R4/f,'NC_'+key,(a,b+y,c+rail)))
    assert len(nc)==59
    for i,x in enumerate((32,1868)):
        nc.extend([(gen/'N09_Optika_REF.stp',f'NC_N09_{i+1}',(x,258,rail+62)),
                   (gen/'N09B_Nosac_REF.stp',f'NC_N09B_{i+1}',(x,y,rail))])
    for i in range(1,7):
        x=950+(i-3.5)*pitch
        raised=z if i==head else 0
        bearing=rail-55
        level=bearing+raised
        tag=f'{i:02d}_'
        def place(group,name,xyz,sub='',src=gen):
            target,prefix=(nc,'NC') if group=='NC' else (dc,'DC')
            target.append((src/(name+'.stp'),prefix+tag+name+sub,xyz))
        for f,key,(a,b,c) in raw:
            if key.startswith('DC01_') and ('MR12WN' in key or 'HK1200' in key or '_M3_' in key):
                nc.append((R4/f,'NC'+tag+key[5:],(x+a-200,y+b,rail+c)))
        place('NC','N01_Plate_R07',(x,y,rail))
        for item in ['N04_Gnezdo_REF','N05_Oslonac_REF']:
            place('NC',item,(x,y,bearing))
        for item in ['N06_Papuca_REF','N06B_Veza_REF']:
            place('DC',item,(x,y,level))
        for item in ['01_BLOKER','02_Osovina_D6','03_SEDISTE','04_VODJICA','05_O_RING_2118']:
            if item.startswith('05') and not h:
                continue  # uncompressed free O-ring is never drawn in the closed seat
            # R04 inputs have a 10 mm opening below closed R03 datum.
            shift=10-h if item[:2] in ['01','02','05'] else 0
            place('DC',item,(x,220,level-450+shift),src=PARTS)
        for item in ['U01_Cev_32x1p5_R07','U02A_Kuciste_REF','U02B_Racva_REF','U03_Tri_Clamp_REF',
                     'U04_Kuciste_REF','U05_Zaptivka_REF','U06_Vodjica_REF','U07A_Most_REF',
                     'U07C_Plate_REF','P01_Cilindar_REF','N08A_Drzac_REF','N08_Zastavica_REF']:
            place('DC',item,(x,220,level))
        for item in ['P01B_Klipnjaca_REF','U08_Spojnica_REF']:
            place('DC',item,(x,220,level-h))
        for dx,side in [(-27,'_L'),(27,'_R')]:
            place('DC','U07B_Stub_REF',(x+dx,220,level),side)
        for dz,side in [(264,'_A'),(290,'_B')]:
            place('DC','P02_Pneumatika_REF',(x,220,level+dz),side)
    items=pg+nc+dc
    # Independent check of the R03 lower datum from the archived BREP points.
    _,db=combine._source(PARTS/'01_BLOKER.stp')
    coord=[combine._triple(v) for v in db.values() if v.startswith('CARTESIAN_POINT(')]
    z_min=min(p[2] for p in coord if len(p)==3)
    assert abs(z_min+10)<1e-7
    tips=[xyz[2]+z_min for p,tag,xyz in dc if p.stem=='01_BLOKER']
    expected=[1332-d-h+(z if k==head else 0) for k in range(1,7)]
    assert len(tips)==6 and math.dist(tips,expected)<1e-7
    assert sum('MR12WN' in label for _,label,_ in nc)==6
    assert sum('HK1200' in label for _,label,_ in nc)==6
    assert sum('N04_' in label for _,label,_ in nc)==6
    with (out/'Pozicije_R07.csv').open('w',newline='',encoding='utf-8-sig') as fp:
        wr=csv.writer(fp,delimiter=';')
        wr.writerow(['Sklop','Oznaka instance','Datoteka','TX mm','TY mm','TZ mm','Poreklo'])
        for p,label,xyz in items:
            wr.writerow([label[:2],label,p.name,*xyz,'R07 koncept' if p.parent==gen else 'R04 arhiva'])
    def export(name,records):
        target=out/(name+'.stp')
        summary=combine.combine(target,records)
        text=target.read_text(encoding='ascii').replace('DC-001 R04 - engineering concept','DC-001 R07 - concept only',1)
        target.write_text(text.replace('2026-12-17T20:00:00','2026-12-18T00:00:00',1),encoding='ascii',newline='\n')
        check=combine.verify(target,records)
        assert check['physical_bodies']==summary['physical_bodies']
        print(target.name,check,flush=True)
        return check
    reports={}
    reports['DC001_R07']=export('DC001_R07',items)
    reports['DC001_PG_R07']=export('DC001_PG_R07',pg)
    reports['DC001_DC01_R07']=export('DC001_DC01_R07',[q for q in dc if q[1].startswith('DC01_')])
    reports['DC001_NC_R07']=export('DC001_NC_R07',nc)
    qc={'revision':'R07 conceptual, not for manufacture','mm':{'d':d,'h':h,'z':z,'selected_head':head,
        'pitch':pitch,'rail_Z':rail,'closed_reference_Z':rail-505,'tip_Z_order_DC01_DC06':tips,
        'tip_above_belt':[a-800 for a in tips]},'TC_angle_from_vertical_deg':math.degrees(TH),
        'checks':reports,'not_checked':['Inventor import','interferences in BREP kernel','strength','prototype']}
    (out/'STEP_QA_R07.json').write_text(json.dumps(qc,indent=2),encoding='utf-8')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name,v in dict(d=500.,h=12.,z=0.,head=3,pitch=300.).items():
        ap.add_argument('--'+name,type=type(v),default=v)
    args=vars(ap.parse_args())
    default=args==dict(d=500.,h=12.,z=0.,head=3,pitch=300.)
    dest=ROOT if default else ROOT/('Var_'+'_'.join(k+str(v) for k,v in args.items()))
    build(dest,**args)
