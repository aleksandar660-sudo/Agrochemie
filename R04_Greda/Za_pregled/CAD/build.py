"""DC001 / R04 / AP214 multi-part assembly and reference station."""
import sys,json,csv,shutil
from pathlib import Path
import gcad,model_dc as dc,rail,upper,combine
from math import pi
P=Path('Parts')
X0=[200,500,800,1100,1400,1700]
def check_layout(xs,guard=True):
    assert len(xs)==6
    for j,x in enumerate(xs):
        lo,hi=(112,911) if j<3 else (1012,1811)
        assert lo+(2 if guard else 0)<=x<=hi-(2 if guard else 0),(j,x)
        if j:assert x-xs[j-1]>=(110 if guard else 85)
def prepare():
    P.mkdir(exist_ok=True)
    gcad.design(P)
    rail.build(out=P/'G05_Rail_CPC_880.stp')
    for src in (Path('Ulaz/03_CPC/12WN-SU-ZU-block.STEP'),Path('Ulaz/02_Stega/HK1200MW_CPC_MR12W_REF.step')):
        shutil.copyfile(src,P/src.name)
    # Reuse unmodified R03 lower part files, extension of Ø6 straight shank only.
    folder=Path('R03')
    if not folder.exists():folder=Path('../R03')
    for name in ['01_BLOKER','03_SEDISTE','04_VODJICA','05_O_RING_2118']:
        shutil.copyfile(folder/(name+'.stp'),P/(name+'.stp'))
    dc.ROD_END=660.
    s=gcad.Solid('02_Osovina_D6')
    s.revolve(s.name,dc.edge_path(dc.rod(),dz=-10))
    s.save(P/(s.name+'.stp'))
    return upper.build(P)
def assemble(xs,upperlist):
    check_layout(xs)
    items=[]
    def add(file,label,x=0,y=0,z=0):
        if '.' not in file:file+='.stp'
        items.append(((P/file).as_posix(),label,(x,y,z)))
    add('G01_Greda','G01_RHS_100x60x2')
    for i,x in enumerate([0,1890]):add('G02_EndPlate','G02_'+str(i+1),x)
    add('G03_Letva','G03_Letva')
    for j,x in enumerate([60,960],1):
        add('G05_Rail_CPC_880','G05_Sina_'+str(j),x,10)
        for k in range(22):add('V_M4x10_Screw',f'G05_{j}_M4_{k+1:02}',x+20+40*k,14)
    for j,x in enumerate([50,950,1850],1):
        add('G04_Stop','G04_Granicnik_'+str(j),x)
        for k,z in enumerate([-8,8]):add('V_M5x35_Screw',f'G04_{j}_M5_{k+1}',x,37,z)
    for i,x in enumerate(xs,1):
        d=f'DC{i:02}_'
        add('12WN-SU-ZU-block.STEP',d+'MR12WN',x+50,10)
        add('HK1200MW_CPC_MR12W_REF.step',d+'HK1200MW_REF',x-40,10)
        for key in ['N01_Plate','N02_Zadnja_polutka','N03_Prednja_polutka']:add(key,d+key,x)
        for tag,off,dx,dz in [('CPC',0,7.5,14),('HK',-40,6.5,15)]:
            for j,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)],1):
                add('V_M3x10_Screw',d+tag+'_M3_'+str(j),x+off+u*dx,31,v*dz)
        for j,x1 in enumerate([-23.5,23.5],1):
            add('V_M5x16_Screw',d+'Zad_M5_'+str(j),x+x1,24,-40)
            add('V_M5x35_Screw',d+'Pre_M5_'+str(j),x+x1,77,-40)
        for key in ['01_BLOKER','02_Osovina_D6','03_SEDISTE','04_VODJICA','05_O_RING_2118']:
            add(key,d+key,x,54,-505)
        for f,nm,(a,b,c) in upperlist:add(f,d+nm,x+a,54+b,c)
    return items
def main(xs=X0):
    upperlist=prepare()
    items=assemble(xs,upperlist)
    Path('placements.json').write_text(json.dumps(items,indent=1),encoding='utf8')
    with open('Pozicije.csv','w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,delimiter=';');w.writerow(['Oznaka','STEP','Tx mm','Ty mm','Tz mm'])
        for p,n,tr in items:w.writerow([n,p]+[str(t).replace('.',',') for t in tr])
    demo=[(p,n,(x-xs[0],y,z)) for p,n,(x,y,z) in items if n.startswith('DC01_')]
    exp=[]
    for p,n,(x,y,z) in demo:
        dx=dy=dz=0
        if '_MR12' in n or '_HK1200' in n:dy=-42
        elif 'N01' in n:dy=-10
        elif 'N02' in n:dy=18
        elif 'N03' in n:dy=118
        elif 'M3_' in n:dy=32
        elif 'Pre_M5' in n:dy=162
        elif 'Zad_M5' in n:dy=-44
        else:dy=66
        exp.append((p,n,(x+dx,y+dy,z+dz)))
    Path('exploded.json').write_text(json.dumps(exp),encoding='utf8')
    for name,l in [('DC001_Greda_6_R04',items),('DC001_Stanica_R04',demo),('DC001_Stanica_Rastavljeno_R04',exp)]:
        out=name+'.stp'
        print(combine.combine(out,l))
        print(combine.verify(out,l))
    if '--flat' in sys.argv:
        out='DC001_Greda_6_Flat_R04.stp'
        print(combine.combine(out,items,flat=True))
        print(combine.verify(out,items))
if __name__=='__main__':
    args=[float(v) for v in sys.argv[1:] if v!='--flat']
    main(args if args else X0)

