"""R04. Extra geometry options, independent of the baseline assembly.
Run after build.py in the same folder. No products are ordered by this script.
"""
import json,combine,gcad
from pathlib import Path
def run():
    items=json.loads(Path('placements.json').read_text(encoding='utf8'))
    f=Path('Varijante')
    f.mkdir(exist_ok=True)
    assert len(items)==275
    xo=[next(v[2][0] for v in items if v[1]==f'DC{i:02}_N01_Plate') for i in range(1,7)]
    for p in [310,200]:
        alt=[]
        for path,id,(x,y,z) in items:
            if id.startswith('DC'):
                j=int(id[2:4])-1
                x+=950+(j-2.5)*p-xo[j]
            alt.append((path,id,(x,y,z)))
        dest=f/f'DC001_Greda_P{p}_R04.stp'
        combine.combine(dest,alt)
        print(dest,combine.verify(dest,alt))
        (f/f'P{p}.json').write_text(json.dumps([('../'+path,n,t) for path,n,t in alt],indent=1),encoding='utf8')
    s=gcad.Solid('G01_100x60x3_ALTERNATIVA')
    outline,arcs=gcad.rounded(-60,-50,0,50,6)
    s.prism(outline,10,1890,0,arcs=arcs,inside=gcad.rounded(-57,-47,-3,47,3))
    s.save(f/'G01_100x60x3_ALTERNATIVA.stp')
if __name__=='__main__':run()

