// Orthographic raster from STEP face tessellation. Node.js, stdlib only.
const fs=require('fs'),path=require('path');
const data=JSON.parse(fs.readFileSync('placements.json','utf8')), expl=JSON.parse(fs.readFileSync('exploded.json','utf8'))
const meshes={};
const norm=a=>{let n=Math.hypot(...a);return a.map(v=>v/n)}, dot=(a,b)=>a.reduce((t,v,i)=>t+v*b[i],0)
const cross=([a,b,c],[d,e,f])=>[b*f-c*e,c*d-a*f,a*e-b*d]
const col=(a)=>{
  for(let [k,v] of Object.entries({'G01':'91a5b6','G02':'778999','G03':'7c909c','G04':'da782d','G05':'aec0c6','V_':'566776','12WN':'365479','HK':'d47c28','N01':'17968e','N02':'3baba4','N03':'48b7ac','U12':'557b9d','U07':'78909e','U13':'537887','U14':'537887','U09':'30867f','01_':'3a8d83','05_':'ff9f38','04_':'caab5e'}))if (a.startsWith(k))return parseInt(v,16);
  return 0xbac9d1
}
function render(name,items,W,H,dir,ctr,wide,back=0xffffff){
 const D=norm(dir),R=Math.abs(D[2])>.9999?[1,0,0]:norm(cross(D,[0,0,1])),U=norm(cross(R,D)),s=W/wide
 const Z=new Float32Array(W*H);Z.fill(-1e5)
 const A=new Uint32Array(W*H),K=new Uint16Array(W*H)
 const L=norm([.43,.32,.85]),M=norm([-.64,.58,.52])
 const C=[0,0,0,0,0,0,0,0,0]
 let idx=0
 for(let [p,n,[tx,ty,tz]] of items){
   idx++; const stem=path.parse(p).name
   if(!meshes[stem]){const b=fs.readFileSync('meshes/'+stem+'.bin');meshes[stem]=new Float32Array(b.buffer,b.byteOffset,b.byteLength/4)}
   const T=meshes[stem],c=col(stem), r=c>>16,g=(c>>8)&255,b=c&255
   let offset=[tx-ctr[0],ty-ctr[1],tz-ctr[2]],ox=W/2+dot(offset,R)*s,oy=H/2-dot(offset,U)*s,oz=dot(offset,D)*s
   for(let i=0;i<T.length;i+=9){
    for(let k=0;k<9;k+=3){
       let x=T[i+k],y=T[i+k+1],z=T[i+k+2]
       C[k]=ox+(x*R[0]+y*R[1]+z*R[2])*s
       C[k+1]=oy-(x*U[0]+y*U[1]+z*U[2])*s
       C[k+2]=oz+(x*D[0]+y*D[1]+z*D[2])*s
    }
    const [a,h,d,e,f,j,v,w,l]=C
    let x0=Math.max(0,Math.ceil(Math.min(a,e,v))),x1=Math.min(W-1,Math.floor(Math.max(a,e,v)))
    let y0=Math.max(0,Math.ceil(Math.min(h,f,w))),y1=Math.min(H-1,Math.floor(Math.max(h,f,w)))
    if(x0>x1||y0>y1)continue
    let p1=e-a,p2=f-h,p3=j-d,q1=v-a,q2=w-h,q3=l-d,det=p1*q2-p2*q1
    if(Math.abs(det)<1e-7)continue
    let nx=(p2*q3-p3*q2)/det,ny=(p3*q1-p1*q3)/det
    let normal=norm([nx,-ny,1]), a1=dot(normal,L),a2=dot(normal,M)
    let bright=.55+.23*normal[2]+.24*Math.max(0,a1)+.13*Math.max(0,a2)+.16*normal[1]
    let spec=55*Math.pow(Math.max(0,dot(normal,[.2,.23,.95])),19)+36*Math.pow(Math.max(0,a2),12)
    if(stem.startsWith('U12')&&T[i+2]>195&&T[i+2]<250)bright*=1.18
    const val=(Math.min(254,r*bright+spec)<<16)+(Math.min(254,g*bright+spec)<<8)+Math.min(254,b*bright+spec)
    const inv=1/det,du=q2*inv,dv=-p2*inv
    for(let y=y0;y<=y1;y++){
     let m=((x0-a)*q2-(y-h)*q1)*inv,t=(p1*(y-h)-p2*(x0-a))*inv
     for(let x=x0;x<=x1;x++,m+=du,t+=dv){
       if(m<-.00001||t<-.00001||m+t>1.00001)continue
       let pos=y*W+x,zz=d+(x-a)*(-nx)+(y-h)*(-ny)
       if(zz<=Z[pos])continue
       Z[pos]=zz;A[pos]=val;K[pos]=idx
     }
    }
   }
 }
 const out=Buffer.alloc(W*H*3)
 const steps=[1,-1,W,-W,W+1,W-1,-W+1,-W-1]
 for(let i=0;i<Z.length;i++){
   let rgb=back,factor=1
   if(K[i]){
    rgb=A[i]
    let z=Z[i],shade=0,edge=0
    for(let st of steps){
       let p=i+st
       if(K[p]!=K[i]||Math.abs(Z[p]-z)>5)edge+=1
       for(let a of [3,8,18,34]){
        let b=Z[i+st*a]-z
        if(b>a*.38&&b<a*5)shade+=Math.min(1,(b/a-.38))
       }
    }
    factor=(1-shade*.019)*(1-Math.min(.49,edge*.125))
   }
   out[i*3]=(rgb>>16)*factor;out[i*3+1]=((rgb>>8)&255)*factor;out[i*3+2]=(rgb&255)*factor
 }
 fs.writeFileSync('render/'+name+'.ppm',Buffer.concat([Buffer.from('P6\n'+W+' '+H+'\n255\n'),out]))
 console.log(name)
}
fs.mkdirSync('render',{recursive:true})
let station=data.filter(e=>e[1].startsWith('DC01_'))
let group=data.filter(e=>e[1].startsWith('DC01_')||e[1].startsWith('G'))
let isolated=station.filter(e=>!/U0[2-9]|U1|_0[1-5]_/.test(e[1]))
let iso=[-.60,1,.45]
render('iso',data,4200,2630,[-.58,1,.43],[950,20,-116],1860)
render('front',data,4300,1910,[0,1,0],[950,0,-116.5],1970)
render('top',data,4200,570,[0,0,1],[950,31,0],1970)
render('side',data,760,2700,[1,0,0],[950,31,-116.5],244)
render('holder',group,2700,1900,[-.83,1,.69],[190,26,-9],206)
render('exploded',expl,3300,2100,[-1.8,1,.79],[-9,93,-11],338)
render('detail',isolated,2200,1540,[0,1,0],[188,30,-18],148)
render('topview',isolated,2100,1620,[0,0,1],[188,43,0],135)
render('head',station,1400,2350,[-.8,1,.33],[200,63,160],163)
render('rear',isolated,1940,1560,[.50,-1,.42],[188,24,-14],145)
render('naked',data.filter(e=>e[1].startsWith('DC01_')&&!/N0|_0[1-5]_|U|V_|M5|M3/.test(e[1])||e[1].startsWith('G05')),2200,1340,[-.56,1,.59],[180,21,0],142)


render('trueiso',data,3150,2990,[-1,1,1],[950,26,-116],1600)
render('plate',data.filter(e=>e[1]=='DC01_N01_Plate'),2100,1810,[0,1,0],[188.5,26,-18],101)
render('station',station,1290,3200,[-.84,1,.36],[200,55,-116],350)
render('full_exploded',expl,1700,3200,[-1.8,1,.79],[-9,93,-116],462)
render('tip',station,1400,1910,[-.85,1,-.35],[200,54,-485],74)
render('end',group,2200,1830,[-1,.9,.65],[70,0,0],240)

