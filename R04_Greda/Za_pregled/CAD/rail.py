"""Rebuild the CPC MR12W rail using the original SolidWorks AP203 12WN-rail.STEP.
Pure Python 3.10+. No length scale factors are applied. Both end loops, all
17 longitudinal faces, all line/circle definitions and bore/chamfer geometry
come directly from the supplier. Only the X coordinates of the end sections
and the number and centers of the repeated bore loops are changed.

Default: python rail.py --input Ulaz/03_CPC/12WN-rail.STEP --out rail880.stp
"""
from pathlib import Path
import re,math,argparse
from collections import Counter,defaultdict

def parse(raw):
    return {int(i):' '.join(s.split()) for i,s in re.findall(r'#(\d+)\s*=\s*([^;]+);',raw)}
db={}
def refs(i):return list(map(int,re.findall(r'#(\d+)',db[i])))
def type_(i):return db[i].split('(')[0].strip()
def xyz(i):return tuple(round(float(x),10) for x in db[i].split('(')[-1].split(')')[0].split(','))
def typ(t):return [i for i in db if type_(i)==t]
def at(i,j=0):return refs(i)[j]
def p(i):return xyz(at(i))
def section():
    area=0
    for oe in refs(at(at(1261))):
        e=at(oe);i,j,g=refs(e)
        if not sense(oe):i,j=j,i
        x,y=p(i)[1:];X,Y=p(j)[1:]
        area+=x*Y-y*X
        if type_(g)=='CIRCLE':
            u,v=p(at(g))[1:]
            rad=math.hypot(x-u,y-v)
            a=math.atan2((x-u)*(Y-v)-(y-v)*(X-u),(x-u)*(X-u)+(y-v)*(Y-v))
            if (a>0)!=(sense(oe)==sense(e)):a+=2*math.pi*(1 if a<0 else -1)
            area+=rad*rad*(a-math.sin(a))
    return area/2
def sense(i):return '.T.' in db[i]
def compute(length,count):
    bore=math.pi*(2.25**2*4+4**2*4+0.5*(4**2+4*4.5+4.5**2)/3)
    return section()*length-bore*count

def ref(a):return '('+','.join('#'+str(k) for k in a)+')'
class Builder:
    def __init__(self):
        self.rows=[
          "APPLICATION_CONTEXT('automotive design')",
          "APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#1)",
          "PRODUCT_CONTEXT('',#1,'mechanical')",
          "PRODUCT('CPC_MR12W','MR12W','Rail derived from CPC 12WN-rail reference',(#3))",
          "PRODUCT_RELATED_PRODUCT_CATEGORY('part',$,(#4))",
          "PRODUCT_DEFINITION_FORMATION('','',#4)",
          "PRODUCT_DEFINITION_CONTEXT('part definition',#1,'design')",
          "PRODUCT_DEFINITION('design','',#6,#7)",
          "PRODUCT_DEFINITION_SHAPE('','',#8)",
          "(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))",
          "(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))",
          "(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())",
          "UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-6),#10,'distance_accuracy_value','')",
          "(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#13)) GLOBAL_UNIT_ASSIGNED_CONTEXT((#10,#11,#12)) REPRESENTATION_CONTEXT('Context #1','3D'))"]
        self.seen={}
    def add(self,s):
        self.rows.append(s)
        return len(self.rows)
    def clone(self,i,center=None):
        key=(i,center)
        if key in self.seen:return self.seen[key]
        k=type_(i)
        s=db[i]
        if k=='CARTESIAN_POINT':
            x=xyz(i)[0]
            if center is None:
                assert x in (-110.0,0.0)
                xn=0 if x==-110 else self.length
            else:
                assert x in (-55.0,-52.75)
                xn=x+55+center
            # Preserve original Y,Z CATIA/SW decimal strings.
            s=re.sub(r"(\(\s*'[^']*'\s*,\s*\(\s*)[^,]*,",lambda m:m[1]+f'{xn:.10f},',s)
        elif k in ['ADVANCED_FACE','FACE_BOUND','FACE_OUTER_BOUND','ORIENTED_EDGE','EDGE_LOOP','EDGE_CURVE','PLANE','CONICAL_SURFACE','CYLINDRICAL_SURFACE','LINE','CIRCLE','VECTOR','AXIS2_PLACEMENT_3D','VERTEX_POINT','DIRECTION']:
            s=re.sub(r'#(\d+)',lambda m:'#'+str(self.clone(int(m[1]),center)),s)
        else:raise ValueError(k)
        s=s.replace("'NONE'","''")
        s=re.sub(r'\s+','',s)
        self.seen[key]=self.add(s)
        return self.seen[key]
    def create(self,length,centers,path):
        self.length=length
        # Reference ids are stable, checked against original entities.
        assert len(typ('ADVANCED_FACE'))==40 and len(typ('VERTEX_POINT'))==64
        assert p(at(809))[0]==0 and p(at(764))[0]==-110
        assert abs(section()-197.67087936464)<1e-7
        screw,outer=[],[]
        for i in typ('ADVANCED_FACE'):
            axis=p(at(at(i,-1)))
            if axis[0] in [-55.,-52.75]:screw.append(i)
            elif axis[0] in [-110.,0.]:outer.append(i)
        assert len(outer)==19 and len(screw)==7
        faces=[self.clone(i) for i in outer if i not in [1092,1224]]
        for face,bound,inner in [(1092,559,561),(1224,746,748)]:
            assert type_(bound)=='FACE_OUTER_BOUND' and type_(inner)=='FACE_BOUND'
            assert p(at(at(at(at(inner)))))[0]==-55
            loops=[self.clone(bound)]+[self.clone(inner,s) for s in centers]
            faces.append(self.add(f"ADVANCED_FACE('',{ref(loops)},#{self.clone(at(face,-1))},.T.)"))
        for center in centers:
            faces.extend(self.clone(i,center) for i in screw)
        shell=self.add(f"CLOSED_SHELL('',{ref(faces)})")
        body=self.add(f"MANIFOLD_SOLID_BREP('CPC_MR12W_{length:g}',#{shell})")
        sr=self.add(f"ADVANCED_BREP_SHAPE_REPRESENTATION('',(#{body}),#14)")
        self.add(f"SHAPE_DEFINITION_REPRESENTATION(#9,#{sr})")
        start=['ISO-10303-21;','HEADER;', "FILE_DESCRIPTION(('STEP AP214 / CPC rail reference section'),'2;1');",
               f"FILE_NAME('{path.name}','2026-12-17T20:00:00',('Omni'),('Omni Projekt'),'DC001','Agro-Chemie','');",
               "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 3 1 1 }'));",'ENDSEC;','DATA;']
        rows=start+[f'#{i}={r};' for i,r in enumerate(self.rows,1)]+['ENDSEC;','END-ISO-10303-21;','']
        return '\n'.join(rows)
def check(stp,L,centers):
    global db
    db=parse(stp)
    assert all(j in db for i in db for j in refs(i))
    assert len(typ('MANIFOLD_SOLID_BREP'))==1
    assert len(typ('CLOSED_SHELL'))==1
    faces=refs(typ('CLOSED_SHELL')[0])
    visited=set();edges=defaultdict(list);adj=defaultdict(set)
    ninner=0
    for f in faces:
        outer=0
        for b in refs(f)[:-1]:
            if type_(b)=='FACE_OUTER_BOUND':outer+=1
            else:
                assert type_(b)=='FACE_BOUND'
                ninner+=1
            pairs=[]
            for oe in refs(at(b)):
                e=at(oe);u,v,crv=refs(e)
                if not sense(oe):u,v=v,u
                assert u!=v
                pairs.append((u,v))
                edges[e].append((f, sense(b)==sense(oe)))
                visited.update((u,v))
                a=p(u);c=p(v)
                if type_(crv)=='CIRCLE':
                    cn=p(at(crv));nr=xyz(at(at(crv),1));rad=float(db[crv].rsplit(',',1)[-1].split(')')[0])
                    for pt in [a,c]:
                        assert abs(math.dist(cn,pt)-rad)<1e-6
                        assert abs(sum((y-z)*n for y,z,n in zip(pt,cn,nr)))<1e-6
                else:
                    assert type_(crv)=='LINE'
                    d=xyz(at(at(crv,1)))
                    m=math.dist(a,c)
                    assert abs(abs(sum((u-v)*w for u,v,w in zip(a,c,d)))-m)<1e-6
            assert all(v==u2 for (u,v),(u2,v2) in zip(pairs,pairs[1:]+pairs[:1]))
        assert outer==1
    for e,users in edges.items():
        assert len(users)==2 and users[0][1]!=users[1][1]
        f,g=users[0][0],users[1][0]
        adj[f].add(g);adj[g].add(f)
    todo=[faces[0]]
    seen=set()
    while todo:
        f=todo.pop();seen.add(f)
        todo.extend(adj[f]-seen)
    assert seen==set(faces)
    V,E,F=len(visited),len(edges),len(faces)
    assert V==len(typ("VERTEX_POINT")) and E==len(typ('EDGE_CURVE'))
    assert V-E+F-ninner==2-2*len(centers)
    assert set(p(i)[0] for i in visited)==set([0,L]+centers)
    for x in centers:
        ring={(y,z) for i in visited for X,y,z in [p(i)] if abs(X-x)<1e-7}
        assert ring=={(y,sign*r) for sign in (1,-1) for y,r in [(0,2.25),(4,2.25),(4,4),(8,4),(8.5,4.5)]}
    assert len([i for i in visited if p(i)[0]==0])==17
    assert {(y,z) for i in visited for x,y,z in [p(i)] if x==0}=={(y,z) for i in visited for x,y,z in [p(i)] if x==L}
    return V,E,F,ninner
def build(src='Ulaz/03_CPC/12WN-rail.STEP',out='rail880.stp',length=880.,pitch=40.,margin=20.):
    global db
    src=Path(src);out=Path(out)
    assert src.resolve()!=out.resolve()
    db=parse(src.read_text(encoding="latin1"))
    n=(length-2*margin)/pitch
    assert n>=0 and pitch>9 and margin>4.5 and abs(n-round(n))<1e-9
    centers=[margin+i*pitch for i in range(round(n)+1)]
    area=section()
    vol=compute(length,len(centers))
    stp=Builder().create(length,centers,out)
    v,e,f,ninner=check(stp,length,centers)
    out.write_bytes(stp.encode("ascii"))
    print(f'PASS {out.name} | 1 connected solid, {v} vertices, {e} paired edges, {f} faces, {ninner} internal loops, genus {len(centers)}')
    print(f'Profile area {area:.8f} mm2, net volume {vol:.6f} mm3')
    print('Verified 4.5 / 8 x 4.5 mm counterbores, mouth chamfer 0.5 x 45 deg, X =',centers)
    return vol
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--input',default='Ulaz/03_CPC/12WN-rail.STEP')
    cli.add_argument('--out',default='rail880.stp')
    args=cli.parse_args()
    build(args.input,args.out)

