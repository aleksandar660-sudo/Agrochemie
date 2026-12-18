"""DC-001 R03 | Analytic AP214 multibody concept, mm. Python 3.10+, no packages.
Run in a fresh folder to regenerate the reference models. Not a machining definition.
The axis is Z, +Z points up. z=0 at closed tip. Dimensions in model_dc.py.
"""
from math import *
from pathlib import Path
from collections import Counter
from itertools import pairwise

def num(v):
    s=f"{v:.10f}".rstrip("0")
    return '0.' if s=='-0.' else s
def nums(seq): return '('+','.join(map(num,seq))+')'
def refs(seq): return '('+','.join(seq)+')'
def truth(b): return '.T.' if b else '.F.'
def vec(a,b): return tuple(j-i for i,j in zip(a,b))
def unit(v): return tuple(i/hypot(*v) for i in v)
def xyz(rz,t):
    r,z=rz
    return r*cos(t),r*sin(t),z
Z=(0,0,1); X=(1,0,0); O=(0,0,0)
class Step:
    def add(self,s):
        self.lines.append(s)
        return '#'+str(len(self.lines))
    def __init__(self,name):
        self.lines=[]; self.solids=[]; self.name=name
        add=self.add
        ctx=add("APPLICATION_CONTEXT('automotive design')")
        add("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,"+ctx+")")
        pc=add(f"PRODUCT_CONTEXT('',{ctx},'mechanical')")
        prod=add(f"PRODUCT('{name}','{name}','DC-001 - CONCEPT',({pc}))")
        add(f"PRODUCT_RELATED_PRODUCT_CATEGORY('part',$,({prod}))")
        form=add(f"PRODUCT_DEFINITION_FORMATION('R03','',{prod})")
        pdc=add(f"PRODUCT_DEFINITION_CONTEXT('part definition',{ctx},'design')")
        pd=add(f"PRODUCT_DEFINITION('design','',{form},{pdc})")
        self.pds=add(f"PRODUCT_DEFINITION_SHAPE('','',{pd})")
        mm=add("(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))")
        rad=add("(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))")
        sr=add("(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())")
        acc=add(f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-6),{mm},'distance_accuracy_value','')")
        self.ctx=add(f"(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT(({acc})) GLOBAL_UNIT_ASSIGNED_CONTEXT(({mm},{rad},{sr})) REPRESENTATION_CONTEXT('Context #1','3D'))")
    def export(self,path):
        ref=self.add(f"ADVANCED_BREP_SHAPE_REPRESENTATION('',{refs(self.solids)},{self.ctx})")
        self.add(f"SHAPE_DEFINITION_REPRESENTATION({self.pds},{ref})")
        data=["ISO-10303-21;","HEADER;","FILE_DESCRIPTION(('DC-001 R03, REVIEW ONLY, mm'),'2;1');",
            f"FILE_NAME('{path.name}','2026-12-17T20:00:00',('OMNI'),('OMNI PROJEKT'),'Python AP214','DC001 R03','');",
            "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 3 1 1 }'));","ENDSEC;","DATA;"]
        data += [f'#{i}={a};' for i,a in enumerate(self.lines,1)]
        data += ['ENDSEC;','END-ISO-10303-21;','']
        path.write_text('\n'.join(data),encoding='ascii')
    def point(self,p):return self.add(f"CARTESIAN_POINT('',{nums(p)})")
    def direction(self,v):return self.add(f"DIRECTION('',{nums(unit(v))})")
    def axis(self,p,az=Z,ax=X):
        return self.add(f"AXIS2_PLACEMENT_3D('',{self.point(p)},{self.direction(az)},{self.direction(ax)})")
    def begin(self):
        self.v={};self.ed={};self.faces=[];self.used=Counter()
    def vertex(self,p):
        key=nums(p)
        if key not in self.v:self.v[key]=self.add(f"VERTEX_POINT('',{self.point(p)})")
        return self.v[key]
    def edge(self,P,Q,cp=None,normal=None):
        a,b=self.vertex(P),self.vertex(Q)
        assert a!=b
        shape=nums(cp) if cp is not None else 'L'
        if (b,a,shape) in self.ed:return self.ed[b,a,shape],False
        if (a,b,shape) in self.ed:return self.ed[a,b,shape],True
        if cp is None:
            v=vec(P,Q);axis=self.direction(v);m=self.add(f"VECTOR('',{axis},{num(hypot(*v))})")
            geo=self.add(f"LINE('',{self.point(P)},{m})")
        else:
            radius=vec(cp,P);assert abs(hypot(*radius)-dist(cp,Q))<1e-7
            geo=self.add(f"CIRCLE('',{self.axis(cp,normal,radius)},{num(hypot(*radius))})")
        e=self.add(f"EDGE_CURVE('',{a},{b},{geo},.T.)")
        self.ed[a,b,shape]=e
        return e,True
    def face(self,edges,surf,sign=True):
        edges=[t for t in edges if t is not None]
        ori=[]
        for e,b in edges:
            self.used[e,b]+=1
            ori.append(self.add(f"ORIENTED_EDGE('',*,*,{e},{truth(b)})"))
        loop=self.add(f"EDGE_LOOP('',{refs(ori)})")
        bound=self.add(f"FACE_OUTER_BOUND('',{loop},.T.)")
        self.faces.append(self.add(f"ADVANCED_FACE('',({bound}),{surf},{truth(sign)})"))
    def finish(self,name):
        for e in self.ed.values():
            assert self.used[e,True]==self.used[e,False]==1,(name,e)
        chi=len(self.v)-len(self.ed)+len(self.faces)
        assert chi=={'01_BLOKER':2,'02_OSOVINA_DETALJ':2,'03_SEDISTE':0,'04_VODJICA':-6,'05_O_RING_2118':0}[name]
        sh=self.add(f"CLOSED_SHELL('',{refs(self.faces)})")
        self.solids.append(self.add(f"MANIFOLD_SOLID_BREP('{name}',{sh})"))
    def revolve(self,name,segments):
        # CCW loop in (radius, z). Each profile edge is (from,to,arc centre or None).
        self.begin()
        for P,Q,C in segments:
            r,z=P;R,w=Q;dr=R-r;dz=w-z
            if max(r,R)<1e-9:continue
            if C:
                rad=dist(P,C); cr,cz=C
                surf=self.add(f"TOROIDAL_SURFACE('',{self.axis((0,0,cz))},{num(cr)},{num(rad)})")
                sign=(r-cr)*(w-cz)-(R-cr)*(z-cz)>0
            elif abs(dz)<1e-9:
                surf=self.add(f"PLANE('',{self.axis((0,0,z))})");sign=dr<0
            elif abs(dr)<1e-9:
                surf=self.add(f"CYLINDRICAL_SURFACE('',{self.axis((0,0,z))},{num(r)})");sign=dz>0
            else:
                k=1 if dr*dz>0 else -1
                axis=self.axis((0,0,(w+z)/2),(0,0,k))
                surf=self.add(f"CONICAL_SURFACE('',{axis},{num((r+R)/2)},{num(atan(abs(dr/dz)))})");sign=dz>0
            for j in range(4):
                a=j*pi/2;b=(j+1)*pi/2
                def mer(t,rev):
                    u,v=xyz(P,t),xyz(Q,t)
                    if rev:u,v=v,u
                    if C:
                        f=1 if sign!=rev else -1
                        return self.edge(u,v,xyz(C,t),(f*sin(t),-f*cos(t),0))
                    return self.edge(u,v)
                loop=[self.edge(xyz(P,a),xyz(P,b),(0,0,z),Z) if r>0 else None,
                      mer(b,False),
                      self.edge(xyz(Q,b),xyz(Q,a),(0,0,w),(0,0,-1)) if R>0 else None,
                      mer(a,True)]
                self.face(loop,surf,sign)
        self.finish(name)
    def spider(self,name,rs,lo,hi,leg):
        # Three through windows and shaft bore, CCW panels seen from above.
        self.begin(); boundary={}
        for z in [lo,hi]:
            plane=self.add(f"PLANE('',{self.axis((0,0,z))})")
            for i in range(3):
                a=radians(120*i);b=a+radians(leg);t=radians(120*i+120)
                for r,R,start,stop in [(r,R,a,b) for r,R in pairwise(rs)]+[(rs[0],rs[1],b,t),(rs[2],rs[3],b,t)]:
                    P=[xyz((u,z),v) for u,v in [(r,start),(R,start),(R,stop),(r,stop)]]
                    loop=[]
                    for k,(u,v) in enumerate(pairwise(P+[P[0]])):
                        arc=(1 if k==1 else -1) if k%2 else 0
                        e=self.edge(u,v,(0,0,z),(0,0,arc)) if arc else self.edge(u,v)
                        loop.append(e)
                        if z==hi:
                            if e[0] in boundary:del boundary[e[0]]
                            else:boundary[e[0]]=(u,v,arc)
                    self.face(loop if z==hi else [(e,not f) for e,f in loop[::-1]],plane,z==hi)
        for a,b,arc in boundary.values():
            p=(*a[:2],lo);q=(*b[:2],lo)
            if arc:
                surf=self.add(f"CYLINDRICAL_SURFACE('',{self.axis((0,0,lo))},{num(hypot(*p[:2]))})")
                u=self.edge(p,q,(0,0,lo),(0,0,arc));v=self.edge(b,a,(0,0,hi),(0,0,-arc))
            else:
                dx,dy,_=vec(p,q)
                surf=self.add(f"PLANE('',{self.axis(p,(dy,-dx,0),(dx,dy,0))})")
                u=self.edge(p,q);v=self.edge(b,a)
            self.face([u,self.edge(q,b),v,self.edge(a,p)],surf,arc>=0)
        self.finish(name)

