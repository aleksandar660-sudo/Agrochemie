"""Omni Projekt DC-001 | ST12M 69 nominal mounting study.
Run with PYTHONPATH pointing at R04_Greda/Za_pregled/CAD. No changes to R04.
"""
from pathlib import Path
from gcad import Solid,Y
import combine
import mesh
import numpy as np
import sys
from pypdf import PdfReader, PdfWriter

class Part(Solid):
    def wall(self,a,b,r,*args,**kwargs):
        if r==1.75:
            shoulder=(a[0],3.,a[2])
            low,inner=super().wall(a,shoulder,r)
            outer,high=super().wall(shoulder,b,3.)
            self.plane(Y,[outer,inner],shoulder)
            return low,high
        low,high=super().wall(a,b,r)
        if r==1.5:
            self.plane(Y,[low],a)
            return [],high
        return low,high

zs=(-25.,0.,25.)
P=Path('Delovi')
P.mkdir(exist_ok=True)
items=[]
def add(name,poly,holes,bounds):
    p=P/(name+'.stp')
    s=Part(name)
    s.prism(poly,-37.5,37.5,axis=2,sideholes=holes)
    s.save(p)
    p.write_text(p.read_text('ascii').replace('R04','ST12M REF'),'ascii')
    verts=mesh.transform(p)
    bb=np.array([verts.min(axis=(0,1)),verts.max(axis=(0,1))])
    print(name,bb.tolist(),len(verts))
    assert np.allclose(bb,bounds)
    items.append((p,name,(0,0,0)))

rail=[(-5.65,0),(5.65,0),(6,.35),(6,3.7),(5.25,4.45),(5.25,5.65),(6,6.4),(6,7.1),(5.6,7.5),(-5.6,7.5),(-6,7.1),(-6,6.4),(-5.25,5.65),(-5.25,4.45),(-6,3.7),(-6,.35)]
add('ST12M_69_Sina_REF',rail,[(0,8,(0,0,z),(0,7.5,z),1.75) for z in zs],[[-6,0,-37.5],[6,7.5,37.5]])
block=[(-13.1,3),(-6.6,3),(-6.2,3.4),(-6.2,7.7),(6.2,7.7),(6.2,3.4),(6.6,3),(13.1,3),(13.5,3.4),(13.5,12.5),(13,13),(-13,13),(-13.5,12.5),(-13.5,3.4)]
holes=[(3,10,(0,7.7,z),(0,13,z),3.1) for z in zs]
holes+=[(-1,10,(x,9.5,z),(x,13,z),1.5) for x in (-10.,10.) for z in zs]
add('ST12M_69_Klizac_REF',block,holes,[[-13.5,3,-37.5],[13.5,13,37.5]])
out=Path('CPC_ST12M_69_REF.stp')
print(combine.combine(out,items))
out.write_text(out.read_text('ascii').replace('DC-001 R04 - engineering concept, mm','DC-001 ST12M 69 - mounting reference only, mm'),'ascii')
print(combine.verify(out,items))
print('Cylindrical bore groups',out.read_text('ascii').count("CYLINDRICAL_SURFACE("))
assert out.read_text('ascii').count("CYLINDRICAL_SURFACE(")==15
if len(sys.argv)>1:
    pages=PdfReader(sys.argv[1])
    w=PdfWriter()
    for k in (28,29,30):
        w.add_page(pages.pages[k],excluded_keys=['/Annots','/B'])
    w.add_metadata({'/Title':'cpc | ST Miniature Stroke Slide Series | pp. 52-57'})
    w.write('CPC_ST_Katalog_52-57.pdf')
    p=PdfReader('CPC_ST_Katalog_52-57.pdf')
    assert len(p.pages)==3 and 'Specifications' in p.pages[2].extract_text()

