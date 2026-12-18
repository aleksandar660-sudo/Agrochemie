"""Regenerate self-contained DC001 viewer after views.cjs and mesh.py."""
import base64,json,re,sys,subprocess
from pathlib import Path
def read(file):
    return json.loads(Path(file).read_text(encoding='utf-8-sig'))
def build(filename='DC001_Pregled_R04.html'):
    raw=read('placements.json'); ex=read('exploded.json')
    paths=dict.fromkeys(Path(path).stem for path,_,_ in raw+ex)
    meshes={}
    for key in paths:
        data=(Path('meshes')/(key+'.bin')).read_bytes()
        assert data and len(data)%36==0, key
        meshes[key]=base64.b64encode(data).decode('ascii')
    def lst(src):
        return [[Path(path).stem,name,t] for path,name,t in src]
    data=json.dumps([lst(raw),lst(ex),meshes],separators=(',',':'),ensure_ascii=True)
    poster=base64.b64encode(Path('render/iso.png').read_bytes()).decode('ascii')
    html=TEMPLATE.replace('@@poster@@',poster).replace('@@mesh@@',data)
    Path(filename).write_text(html,encoding='utf-8')
    print(filename,len(raw),'placements',len(ex),'exploded',len(paths),'parts')
TEMPLATE="""<!doctype html>
<html lang="sr-Latn"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DC-001 | Greda sa šest dozirnih cevi</title>
<style>
*{box-sizing:border-box}
body{margin:0;height:100vh;height:100dvh;background:#f1f5f7;color:#20374a;display:flex;flex-direction:column;font:14px/1.4 "Segoe UI",Arial,sans-serif}
header,nav,footer,.row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
header{padding:13px 22px;color:#fff;background:#123046;justify-content:space-between}
.brand{color:#6cd9c8;font-size:11px;font-weight:bold;letter-spacing:1.3px}
h1{font-size:19px;line-height:1.3;margin:3px 0 0}
.rev{font-size:13px;color:#c5deea;font-variant-numeric:tabular-nums}
nav,.bar{padding:10px 18px;background:white;border-bottom:1px solid #d7e1e7}
button,select,input{font:inherit;accent-color:#0e7b74}
button,select{border:1px solid #cbd9de;border-radius:6px;background:white;padding:6px 11px;cursor:pointer;color:#1c394a}
button:hover,select:hover{background:#ecf6f5;border-color:#83afa9}
button.on{background:#0a756f;color:white;border-color:#0a756f}
main{flex:1;position:relative;overflow:hidden;background:radial-gradient(ellipse at center,#fff,#eaf1f4)}
canvas{display:block;width:100%;height:100%;touch-action:none;cursor:grab}
canvas:active{cursor:grabbing}
#fallback{display:none;background:white;position:absolute;inset:0;text-align:center}
#fallback img{width:100%;height:82%;object-fit:contain}
#tip,#status{position:absolute;pointer-events:none;bottom:12px;left:14px;z-index:1;background:#ffffffdf;border-radius:5px;padding:5px 10px;color:#476478;font-size:12px}
#status{left:auto;bottom:auto;right:12px;top:12px;font-weight:600;color:#0b6d65}
.bar{display:flex;gap:10px 24px;flex-wrap:wrap;justify-content:space-between;border-top:1px solid #d7e1e7}
footer{padding:9px 19px;color:#50677a;font-size:12px;justify-content:space-between}
input[type=range]{width:clamp(100px,16vw,270px)}
output{font-variant-numeric:tabular-nums;font-weight:600}
#coords{font-variant-numeric:tabular-nums;color:#18384b}
#rowX{gap:6px}
#kbd{margin-left:auto}
@media(max-width:800px){header{padding:9px 11px}.brand,.rev{font-size:10px}nav,.bar,footer{padding:6px 9px;gap:5px}body,button,select{font-size:12px}button,select{padding:5px 6px}h1{font-size:15px}#tip{display:none}#kbd{margin:0}#status{font-size:11px}footer{font-size:11px}}
</style>
<header><div><div class="brand">OMNI PROJEKT &nbsp; / &nbsp; AGRO-CHEMIE</div><h1>Greda sa šest dozirnih cevi</h1></div><div class="rev">DC-001 &nbsp; · &nbsp; R04 &nbsp; / &nbsp; Koncept</div></header>
<nav><div class="row" id="modes"></div><div class="row" id="kbd">
<select id="dir" aria-label="Pogled"><option value="iso">Prostorni pogled</option><option value="front">Spreda</option><option value="side">Sa strane</option><option value="top">Odozgo</option><option value="rear">Otpozadi</option></select>
<button id="minus" aria-label="Umanji">−</button><button id="plus" aria-label="Uvećaj">+</button>
<button id="fit">Vrati kadar</button></div></nav>
<main><canvas id="model" aria-label="3D model grede sa dozirnim cevima"></canvas><div id="status"></div>
<div id="tip">Prevuci za rotaciju · Shift + prevlačenje za pomeranje · Točkić za zum · Klik za oznaku dela</div>
<div id="fallback"><img alt="Nominalni sklop" src="data:image/png;base64,@@poster@@"><p>Statički prikaz. Za interaktivni model otvori datoteku u pregledaču sa uključenim WebGL 2.</p></div></main>
<div class="bar"><div class="row" id="rowX"><label for="dc">Mesto</label><select id="dc"></select>
<label for="slide">X</label><input type="range" id="slide" step="1"><output id="pos"></output></div>
<div class="row">Raster <button data-p="300">300</button><button data-p="310">310</button><button data-p="250">250</button><button data-p="200">200</button> mm</div>
<div class="row"><label><input id="screws" type="checkbox" checked> Vijci</label><label><input id="tube" type="checkbox" checked> Cev i glava</label></div></div>
<footer><span id="coords"></span><span>Primeri položaja, bez provere kolizija uživo. Min. korak 110 mm. Gornji sklop je predlog. Zimmer je referentni model.</span></footer>
<script type="application/json" id="dataset">@@mesh@@</script>
<script>
'use strict';
const el=id=>document.getElementById(id),canvas=el('model');
function fail(){el('fallback').style.display='block';el('status').hidden=el('tip').hidden=true;document.querySelectorAll('button,select,input').forEach(b=>b.disabled=true)}
try{run()}catch(e){console.error(e);fail()}
function run(){
const gl=canvas.getContext('webgl2',{alpha:true,antialias:true,preserveDrawingBuffer:false});
if(!gl){fail();return}
const [all,expl,raw]=JSON.parse(el('dataset').textContent);el('dataset').remove();
const colors={'G01':'91a5b6','G02':'778999','G03':'7c909c','G04':'da782d','G05':'aec0c6','V_':'566776','12WN':'365479','HK':'d47c28','N01':'17968e','N02':'3baba4','N03':'48b7ac','U12':'557b9d','U07':'78909e','U13':'537887','U14':'537887','U09':'30867f','01_':'3a8d83','05_':'ff9f38','04_':'caab5e'};
const col=k=>{let h=Object.entries(colors).find(([p])=>k.startsWith(p))?.[1]||'bac9d1';return [0,2,4].map(i=>parseInt(h.slice(i,i+2),16)/255)};
const prog=gl.createProgram();
function shader(kind,s){let a=gl.createShader(kind);gl.shaderSource(a,s);gl.compileShader(a);if(!gl.getShaderParameter(a,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(a));gl.attachShader(prog,a)}
shader(gl.VERTEX_SHADER,`#version 300 es
layout(location=0) in vec3 xyz;
uniform vec3 offset,Right,Up,Dir;
uniform vec2 scale,pan;
out vec3 pos;
void main(){
 vec3 v=xyz+offset;
 pos=vec3(dot(v,Right),dot(v,Up),dot(v,Dir));
 gl_Position=vec4(pos.xy*scale+pan,-pos.z/4000.0,1.0);
}`);
shader(gl.FRAGMENT_SHADER,`#version 300 es
precision highp float;
in vec3 pos;
uniform vec3 tint;
uniform bool picking;
out vec4 color;
void main(){
 vec3 n=normalize(cross(dFdx(pos),dFdy(pos)));
 if(n.z<0.0)n=-n;
 float a=max(0.0,dot(n,normalize(vec3(0.43,0.32,0.85))));
 float b=max(0.0,dot(n,normalize(vec3(-0.64,0.58,0.52))));
 float spec=0.20*pow(max(0.0,dot(n,normalize(vec3(.2,.23,.95)))),19.0)+0.13*pow(b,12.0);
 vec3 lit=tint*(.52+.22*n.z+.22*a+.12*b+.15*n.y)+spec;
 color=vec4(picking?tint:min(lit,vec3(.98)),1.0);
}`);
gl.linkProgram(prog);if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog));
gl.useProgram(prog);gl.enable(gl.DEPTH_TEST);gl.disable(gl.DITHER);
let un={};for(const k of ['offset','Right','Up','Dir','scale','pan','tint','picking'])un[k]=gl.getUniformLocation(prog,k);
let mesh={};for(let [key,data] of Object.entries(raw)){
 let v=Uint8Array.from(atob(data),c=>c.charCodeAt(0)),buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,v,gl.STATIC_DRAW);mesh[key]=[buffer,v.byteLength/12,col(key)];delete raw[key]
}
gl.enableVertexAttribArray(0);
const ranges=[200,500,800,1100,1400,1700],x=[...ranges],dirs={front:[0,1,0],rear:[0,-1,0],side:[1,0,0],top:[0,0,1]};
let focus=0,mode=0,zoom=1,pan=[0,0],az=0,alt=0,ctr,box,listed=[],selected='',raf=0;
const modes=['Cela greda','Jedno mesto','Nosač','Rastavljeno','Gornji sklop','Ventil'];
const norm=a=>a.map(c=>c/Math.hypot(...a)),cross=([a,b,c],[d,e,f])=>[b*f-c*e,c*d-a*f,a*e-b*d];
function config(reset=false){
 const m=x[focus],cfg=[
 [[950,20,-116],[1900,244,797],[-.58,1,.43]],
 [[m,50,-116],[150,195,797],[-.72,1,.24]],
 [[m-12,28,-9],[190,136,135],[-.83,1,.69]],
 [[-9,93,-11],[170,300,130],[-1.8,1,.79]],
 [[m,57,159],[140,159,254],[-.8,1,.33]],
 [[m,54,-479],[50,50,65],[-.75,1,-.24]]
 ][mode]; [ctr,box]=cfg;
 if(reset){zoom=1;pan=[0,0];let d=norm(dirs[el('dir').value]||cfg[2]);az=Math.atan2(d[0],d[1]);alt=Math.asin(d[2])}
 const lo=Math.max(focus<3?114:1014,focus?x[focus-1]+110:0),hi=Math.min(focus<3?909:1809,focus<5?x[focus+1]-110:1900);
 Object.assign(el('slide'),{min:lo,max:hi,value:x[focus]});
 el('slide').disabled=mode===3;
 el('pos').textContent=x[focus]+' mm';el('coords').textContent='Ose X (mm)   '+x.join('  ·  ');
 document.querySelectorAll('[data-p]').forEach(b=>b.classList.toggle('on',x.every((v,i)=>v===950+(i-2.5)*Number(b.dataset.p))));
 [...el('modes').children].forEach((b,i)=>b.classList.toggle('on',i===mode));
 listed=[];selected='';
 for(let [key,id,t] of mode===3?expl:all){
   let j=id.startsWith('DC')?Number(id.slice(2,4))-1:-1;
   if(j<0&&mode!==0&&mode!==2)continue;
   if(j>=0&&mode!==0&&mode!==3&&j!==focus)continue;
   if(!el('screws').checked&&key.startsWith('V_'))continue;
   if(!el('tube').checked&&/^[U0]/.test(key))continue;
   if(mode===3)id=id.replace('DC01',el('dc').value);
   listed.push([key,id,[t[0]+(j<0||mode===3?0:x[j]-ranges[j]),t[1],t[2]]])
 }
 ready()
}
function ready(){if(!raf)raf=requestAnimationFrame(()=>{raf=0;paint()})}
function paint(pick=false){
 let D=[Math.cos(alt)*Math.sin(az),Math.cos(alt)*Math.cos(az),Math.sin(alt)],R=[Math.cos(az),-Math.sin(az),0],U=cross(R,D);
 const w=canvas.width,h=canvas.height,span=v=>v.reduce((t,a,i)=>t+Math.abs(a)*box[i],0);
 let s=1.78*zoom/Math.max(span(R),span(U)*w/h);
 gl.viewport(0,0,w,h);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
 gl.uniform3fv(un.Right,R);gl.uniform3fv(un.Up,U);gl.uniform3fv(un.Dir,D);gl.uniform2f(un.scale,s,s*w/h);gl.uniform2fv(un.pan,pan);gl.uniform1i(un.picking,pick?1:0);
 for(let i=0;i<listed.length;i++){
  const [key,id,t]=listed[i],[buf,count,rgb]=mesh[key],a=i+1;
  gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.vertexAttribPointer(0,3,gl.FLOAT,false,0,0);
  gl.uniform3fv(un.offset,t.map((v,k)=>v-ctr[k]));
  gl.uniform3fv(un.tint,pick?[(a%256)/255,Math.floor(a/256)/255,0]:id===selected?[1,.52,.08]:rgb);gl.drawArrays(gl.TRIANGLES,0,count);
 }
 el('status').textContent=selected||modes[mode]+'   /   '+(mode?el('dc').value:'1 900 mm');
}
function resize(){let d=Math.min(window.devicePixelRatio||1,2);canvas.width=Math.max(1,Math.round(canvas.clientWidth*d));canvas.height=Math.max(1,Math.round(canvas.clientHeight*d));ready()}
new ResizeObserver(resize).observe(canvas);
modes.forEach((t,i)=>{let b=document.createElement('button');b.textContent=t;b.onclick=()=>{mode=i;el('dir').value='iso';if(i>=4||i===1)el('tube').checked=true;config(true)};el('modes').append(b)});
for(let i=0;i<6;i++)el('dc').add(new Option('DC0'+(i+1),'DC0'+(i+1)));
el('dc').onchange=()=>{focus=el('dc').selectedIndex;config()};
el('slide').oninput=()=>{x[focus]=Number(el('slide').value);config()};
for(let b of document.querySelectorAll('[data-p]'))b.onclick=()=>{for(let i=0;i<6;i++)x[i]=950+(i-2.5)*Number(b.dataset.p);mode=0;el('dir').value='iso';config(true)};
for(let id of ['screws','tube'])el(id).onchange=()=>{if(!el('tube').checked&&mode>=4){mode=2;config(true)}else config()};
el('dir').onchange=()=>config(true);el('fit').onclick=()=>{el('dir').value='iso';config(true)};
function magnify(f,X=0,Y=0){let z=Math.min(55,Math.max(.35,zoom*f));pan=[X+(pan[0]-X)*z/zoom,Y+(pan[1]-Y)*z/zoom];zoom=z;ready()}
el('minus').onclick=()=>magnify(.8);el('plus').onclick=()=>magnify(1.25);
canvas.onwheel=e=>{e.preventDefault();let r=canvas.getBoundingClientRect();magnify(Math.exp(-e.deltaY*.0014),2*(e.clientX-r.left)/r.width-1,1-2*(e.clientY-r.top)/r.height)};
let last=null;
canvas.oncontextmenu=e=>e.preventDefault();
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);last=[e.clientX,e.clientY,e.shiftKey||e.button!==0,0]};
canvas.onpointermove=e=>{if(!last)return;let a=e.clientX-last[0],b=e.clientY-last[1];last=[e.clientX,e.clientY,last[2],last[3]+Math.abs(a)+Math.abs(b)];if(last[2]){pan[0]+=2*a/canvas.clientWidth;pan[1]-=2*b/canvas.clientHeight}else{az-=a*.008;alt=Math.max(-1.5708,Math.min(1.5708,alt+b*.008))}ready()};
canvas.onpointercancel=()=>last=null;
canvas.onpointerup=e=>{
 if(last&&last[3]<5&&!last[2]){paint(true);let r=canvas.getBoundingClientRect(),p=new Uint8Array(4);
 gl.readPixels(Math.floor((e.clientX-r.left)*canvas.width/r.width),canvas.height-1-Math.floor((e.clientY-r.top)*canvas.height/r.height),1,1,gl.RGBA,gl.UNSIGNED_BYTE,p);
 let id=listed[p[0]+256*p[1]-1]?.[1]||'';selected=selected===id?'':id;paint()}
 last=null
};
resize();config(true);
}
</script></html>
"""
if __name__=='__main__':build()



