"""DC-001: combine individual solids at XYZ offsets, AP214, millimetres.

Standard-library-only, Python >=3.10.  Input entries: (path, unique label,
(tx,ty,tz)).  Coordinates are relative to the raw source B-rep, not its
bounding-box centre. Only single-part millimetre files are supported;
a singleton product wrapper with an identity transformation is allowed.
The supplier STEP files are read-only. Each occurrence in the assembly
shares its part definition with all other occurrences of the same file.
With flat=True a multibody alternative is generated using 3-D translations
on points only, preserving 2-D pcurves and all directional definitions.
"""
from pathlib import Path
import math, re, sys
from collections import Counter

_REC = re.compile(r'#(\d+)\s*=\s*((?:[^;\']|\'(?:[^\']|\'\')*\')+);')
_REF = re.compile(r"'(?:[^']|'')*'|#(\d+)")
_PT = re.compile(r"^CARTESIAN_POINT\s*\(\s*'(?:[^']|'')*'\s*,\s*\(\s*([^()]+?)\s*\)\s*\)$")
_Z = (0.,0.,0.)

def _ids(s):
    return [int(m.group(1)) for m in _REF.finditer(s) if m.group(1)]

def _f(x):
    if not math.isfinite(x): raise ValueError('Non-finite coordinate')
    if abs(x)<1.e-12: return '0.'
    return format(x,'.13f').rstrip('0')

def _s(t):
    return "'" + str(t).encode('ascii','replace').decode('ascii').replace("'", "''").replace('\\','_').replace('\r',' ').replace('\n',' ') + "'"

def _list(items):
    return '('+','.join(items)+')'

def _triple(r):
    return tuple(float(v) for v in r.split('(')[-1].split(')')[0].split(','))

def _source(path):
    text=path.read_text(encoding='latin1')
    if 'END-ISO-10303-21;' not in text or not re.search(r'SI_UNIT\s*\(\s*\.MILLI\.\s*,\s*\.METRE\.',text):
        raise ValueError(f'Not a millimetre STEP file: {path}')
    data=text.split('DATA;',1)[-1].split('ENDSEC;',1)[0]
    db={}
    for match in _REC.finditer(data):
        i=int(match[1])
        if i in db: raise ValueError(f'{path}: duplicate #{i}')
        db[i]=match[2].strip()
    # No implicit composition of nested non-identity placements.
    for s in db.values():
        if s.startswith('ITEM_DEFINED_TRANSFORMATION'):
            frames=[]
            for item in _ids(s)[-2:]:
                frames.append([_triple(db[k]) for k in _ids(db[item])])
            if any(len(frame)!=3 for frame in frames) or any(math.dist(p,q)>1.e-9 for p,q in zip(*frames)):
                raise ValueError(f'{path}: input has a non-identity placement; use local part files')
    roots=tuple(i for i,s in db.items() if s.startswith('MANIFOLD_SOLID_BREP'))
    if not roots: raise ValueError(f'{path}: no manifold B-rep')
    if sum(s.startswith('NEXT_ASSEMBLY_USAGE_OCCURRENCE') for s in db.values())>1:
        raise ValueError(f'{path}: input is an assembly; use its individual parts')
    # Copy exactly the graph reachable from the solids, including any
    # cycles involving pcurves. Do not import foreign product structures.
    stack=list(roots);live=set()
    while stack:
        i=stack.pop()
        if i in live: continue
        if i not in db: raise ValueError(f'{path}: missing #{i}')
        live.add(i)
        stack.extend(_ids(db[i]))
    solid=set(roots)
    result={i:db[i] for i in sorted(live)}
    for i in solid:
        shell,=_ids(result[i])
        if not result[shell].startswith('CLOSED_SHELL'):
            raise ValueError(f'{path}: body does not refer to a closed shell')
    return roots,result

def _colour(stem):
    k=stem.upper()
    if 'HK1200' in k or 'ZIMMER' in k: return (.28,.34,.39)
    if '12WN' in k: return (.22,.32,.40)
    if 'RAIL' in k or 'SINA' in k: return (.57,.63,.67)
    if 'RING' in k or 'ZAPTIV' in k: return (.87,.38,.11)
    if 'CILIND' in k or 'CYLIND' in k: return (.35,.51,.59)
    if 'BLOKER' in k or 'VODJIC' in k: return (.26,.56,.55)
    if 'VIJAK' in k or 'BOLT' in k or 'SCREW' in k: return (.42,.46,.50)
    if 'PLOCA' in k or 'PLATE' in k or 'NOSAC' in k: return (.61,.69,.72)
    if 'GREDA' in k or 'BEAM' in k: return (.54,.59,.63)
    return (.74,.78,.81)

class _Writer:
    def __init__(self,fp):
        self.fp=fp
        self.n=0
        self.topref=0
        self.styles={}
        add=self.add
        app=add("APPLICATION_CONTEXT('core data for automotive mechanical design processes')")
        add("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,"+app+")")
        self.pc=add(f"PRODUCT_CONTEXT('',{app},'mechanical')")
        self.pdc=add(f"PRODUCT_DEFINITION_CONTEXT('part definition',{app},'design')")
        mm=add("(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))")
        rad=add("(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))")
        sr=add("(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())")
        u=add(f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-6),{mm},'distance_accuracy_value','')")
        self.ctx=add(f"(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT(({u})) GLOBAL_UNIT_ASSIGNED_CONTEXT(({mm},{rad},{sr})) REPRESENTATION_CONTEXT('','3D millimetres'))")
        self.zero=self.axis(_Z)
    def add(self,s):
        self.n+=1
        self.fp.write(f"#{self.n}={s};\n")
        return '#'+str(self.n)
    def axis(self,offset):
        origin=self.add("CARTESIAN_POINT('',"+_list(map(_f,offset))+")")
        z=self.add("DIRECTION('',(0.,0.,1.))")
        x=self.add("DIRECTION('',(1.,0.,0.))")
        return self.add(f"AXIS2_PLACEMENT_3D('',{origin},{z},{x})")
    def product(self,name,children,assembly):
        title=_s(name)
        add=self.add
        prod=add(f"PRODUCT({title},{title},'',({self.pc}))")
        add(f"PRODUCT_RELATED_PRODUCT_CATEGORY('part',$,({prod}))")
        form=add(f"PRODUCT_DEFINITION_FORMATION('','',{prod})")
        pd=add(f"PRODUCT_DEFINITION('design','',{form},{self.pdc})")
        pds=add(f"PRODUCT_DEFINITION_SHAPE('','',{pd})")
        rep='SHAPE_REPRESENTATION' if assembly else 'ADVANCED_BREP_SHAPE_REPRESENTATION'
        items=_list([self.zero]+children)
        shape=add(f"{rep}({title},{items},{self.ctx})")
        add(f"SHAPE_DEFINITION_REPRESENTATION({pds},{shape})")
        return pd,shape
    def style(self,bodies,rgb):
        add=self.add
        if rgb not in self.styles:
            t=add("COLOUR_RGB('',"+','.join(map(_f,rgb))+")")
            t=add(f"FILL_AREA_STYLE_COLOUR('',{t})")
            t=add(f"FILL_AREA_STYLE('',({t}))")
            t=add(f"SURFACE_STYLE_FILL_AREA({t})")
            t=add(f"SURFACE_SIDE_STYLE('',({t}))")
            t=add(f"SURFACE_STYLE_USAGE(.BOTH.,{t})")
            self.styles[rgb]=add(f"PRESENTATION_STYLE_ASSIGNMENT(({t}))")
        sty=self.styles[rgb]
        terms=[add(f"STYLED_ITEM('color',({sty}),{solid})") for solid in bodies]
        add(f"MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',{_list(terms)},{self.ctx})")
    def bodies(self,source,label,offset=_Z):
        roots,db=source
        ids={i:'#'+str(self.n+j) for j,i in enumerate(db,1)}
        names={i:_s(label if len(roots)==1 else f'{label}_{j:02d}') for j,i in enumerate(roots,1)}
        def rewrite(m):
            return ids[int(m[1])] if m[1] else m[0]
        shift=any(offset)
        for i,entity in db.items():
            if i in names:
                shell,=_ids(entity)
                s=f"MANIFOLD_SOLID_BREP({names[i]},{ids[shell]})"
            elif entity.startswith('CARTESIAN_POINT'):
                s=entity
                if shift:
                    m=_PT.match(s)
                    if not m: raise ValueError('Point not parsed: '+s[:150])
                    xyz=m[1].split(',')
                    if len(xyz)==3:
                        p=(_f(float(v)+t) if t else v.strip() for v,t in zip(xyz,offset))
                        s=s[:m.start(1)]+','.join(p)+s[m.end(1):]
                    elif len(xyz)!=2: raise ValueError(s)
            else:
                s=_REF.sub(rewrite,entity) if '#' in entity else entity
            if not s.isascii():s=s.encode('ascii','replace').decode()
            if self.add(s)!=ids[i]: raise AssertionError('ID mapping drift')
        return [ids[i] for i in roots]
    def occurrence(self,parent,child,num,label,axis):
        add=self.add
        trans=add(f"ITEM_DEFINED_TRANSFORMATION('','',{self.zero},{axis})")
        link=add(f"(REPRESENTATION_RELATIONSHIP('','',{child[1]},{parent[1]}) REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION({trans}) SHAPE_REPRESENTATION_RELATIONSHIP())")
        rel=add(f"NEXT_ASSEMBLY_USAGE_OCCURRENCE('{num}',{_s(label)},'',{parent[0]},{child[0]},$)")
        occ=add(f"PRODUCT_DEFINITION_SHAPE('Placement','Placement of an item',{rel})")
        add(f"CONTEXT_DEPENDENT_SHAPE_REPRESENTATION({link},{occ})")

def combine(outfile,items,flat=False):
    """Write a translation-only AP214 assembly, or optionally a flat multibody part.
    Paths must identify raw single-part STEP components. Returns export counts.
    """
    dst=Path(outfile)
    records=[(Path(path).resolve(),str(name),tuple(float(c) for c in offset)) for path,name,offset in items]
    if not records: raise ValueError('Empty assembly')
    supplied=Counter(label for _,label,_ in records)
    for path,label,offset in records:
        if len(offset)!=3 or not all(map(math.isfinite,offset)): raise ValueError('Invalid translation: '+label)
        if not label or not label.isascii() or supplied[label]!=1:raise ValueError('Missing, non-ASCII or duplicate label: '+label)
        if dst.resolve()==path:raise ValueError('Destination must differ from source')
    name=dst.stem
    paths=list(dict.fromkeys(path for path,_,_ in records))
    titles={}
    for i,path in enumerate(paths,1):
        t=path.stem
        if t in titles.values(): t=f'{t}_{i:02d}'
        titles[path]=t
    src={path:_source(path) for path in paths}
    count=sum(len(src[p][0]) for p,_,_ in records)
    with dst.open("w",encoding="ascii",newline="\n") as fp:
        fp.write("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('DC-001 R04 - engineering concept, mm'),'2;1');\n")
        fp.write(f"FILE_NAME({_s(dst.name)},'2026-12-17T20:00:00',('OMNI PROJEKT'),('OMNI PROJEKT'),'Python AP214','DC-001','');\n")
        fp.write("FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 3 1 1 }'));\nENDSEC;\nDATA;\n")
        w=_Writer(fp)
        if not flat:
            placements=[w.axis(v) for _,_,v in records]
            top=w.product(name,placements,True)
            parts={}
            for p in paths:
                bodies=w.bodies(src[p],titles[p])
                parts[p]=w.product(titles[p],bodies,False)
                w.style(bodies,_colour(titles[p]))
            for i,((p,label,_),axis) in enumerate(zip(records,placements),1):
                w.occurrence(top,parts[p],i,label,axis)
        else:
            all_solids=[]
            for p,label,offset in records:
                bodies=w.bodies(src[p],label,offset)
                all_solids.extend(bodies)
                w.style(bodies,_colour(titles[p]))
            w.product(name,all_solids,False)
        fp.write("ENDSEC;\nEND-ISO-10303-21;\n")
    return {'parts':len(paths),'placements':len(records),'physical_bodies':count,'entities':w.n,'flat':flat}


def verify(path,items=None):
    """Re-read the AP214 result and trace its graph, positions and topology.
    Checks placement labels, part assignment, translations, reference
    integrity, ordered loops and edge incidences. Not a CAD-engine test.
    Only accepts the assembly or flat file syntax written by combine().
    """
    text=Path(path).read_text(encoding='ascii')
    def require(cond,msg):
        if not cond:raise ValueError(f'{path}: {msg}')
    require(text.strip().endswith('END-ISO-10303-21;'),'unexpected termination')
    db={}
    for m in _REC.finditer(text):
        k=int(m[1]);require(k==len(db)+1,f'unexpected entity number {k}')
        db[k]=m[2].strip()
    del text
    def find(kind):
        return [k for k,s in db.items() if s.startswith(kind+'(') or s.startswith(kind+' ')]
    def val(k):
        return _ids(db[k])
    def sense(k):
        return 1 if re.search(r'\.T\.\s*\)\s*$',db[k]) else -1
    def values(k):
        return re.findall(r"'((?:[^']|'')*)'",db[k].replace('\n',' ')) 
    def axis(k):
        p,z,x=val(k)
        require(_triple(db[z])==(0.,0.,1.) and _triple(db[x])==(1.,0.,0.),'non-translation axis')
        return _triple(db[p])
    for i,e in db.items():
        if '#' in e:
            for k in _ids(e):require(k in db,f'undefined reference #{k} from #{i}')
    solids=find('MANIFOLD_SOLID_BREP')
    require(solids,'no solid')
    edges=set(find('EDGE_CURVE'))
    for body in solids:
        shell,=val(body)
        require(db[shell].startswith('CLOSED_SHELL'),f'bad shell #{shell}')
        uses=Counter()
        for face in val(shell):
            for bound in val(face)[:-1]:
                loop,=val(bound)
                verts=[]
                for oe in val(loop):
                    edge,=val(oe)
                    start,end,curve=val(edge)
                    if sense(oe)<0:start,end=end,start
                    verts.append((start,end))
                    uses[edge,sense(oe)*sense(bound)]+=1
                require(verts and all(a[1]==b[0] for a,b in zip(verts,verts[1:]+verts[:1])),f'open edge loop #{loop}')
        for edge in {k for k,s in uses}:
            require(edge in edges and uses[edge,-1]==1 and uses[edge,1]==1,f'non-manifold or misoriented edge #{edge}')
            edges.remove(edge)
    require(not edges,'unassigned edges')
    occurrences=find('CONTEXT_DEPENDENT_SHAPE_REPRESENTATION')
    physical=0
    expected=list(items) if items is not None else None
    if occurrences:
        shape_to_prod={}
        for k in find('SHAPE_DEFINITION_REPRESENTATION'):
            pds,shape=val(k);pd,=val(pds)
            shape_to_prod[shape]=pd
        root,=find('SHAPE_REPRESENTATION')
        root_frames=set(val(root)[:-1])
        require(len(root_frames)==len(occurrences)+1,'mismatch in parent frames')
        names=set();children=set();frame_used=set()
        if expected is not None:
            require(len(occurrences)==len(expected),'wrong number of placements')
            files={}
        for j,occ in enumerate(occurrences):
            rr,pds=val(occ)
            usage,=val(pds)
            np,child=val(usage)
            child_shape,master,transform=val(rr)
            orig,target=val(transform)
            require(master==root and np==shape_to_prod[master] and child==shape_to_prod[child_shape],f'incorrect part link #{usage}')
            require(target in root_frames and target not in frame_used and orig==val(child_shape)[0],f'bad frame #{transform}')
            frame_used.add(target)
            require(axis(orig)==_Z,'bad zero placement')
            physical+=len(val(child_shape))-2
            label=values(usage)[1].replace("''","'")
            require(label not in names,f'repeated occurrence {label}')
            names.add(label);children.add(child)
            if expected is not None:
                filename,nm,off=expected[j]
                require(label==nm and math.dist(axis(target),off)<1.e-8,f'placement mismatch {nm}')
                f=Path(filename).resolve()
                require(files.setdefault(f,child)==child,'inconsistent part reuse')
                require(values(child_shape)[0].startswith(f.stem.encode("ascii","replace").decode()),f'wrong part for {nm}')
        if expected is not None:
            require(len(files)==len(children),'inconsistent type count')
        require(len(children)+1==len(shape_to_prod),'unreferenced part')
    else:
        physical=len(solids)
        shape,=find('ADVANCED_BREP_SHAPE_REPRESENTATION')
        require(set(val(shape)[1:-1])==set(solids),'unreferenced flat solid')
        children={shape}
        if expected is not None:
            names={values(b)[0].replace("''","'") for b in solids}
            for _,name,_ in expected:
                require(name in names or any(k.startswith(name+'_') for k in names),f'missing body {name}')
    return dict(entities=len(db),definitions=len(children),placements=len(occurrences),solid_definitions=len(solids),physical_bodies=physical,edge_definitions=len(find('EDGE_CURVE')),checked='references/loops/paired edge orientation/instance labels and links')

