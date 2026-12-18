from pathlib import Path
import mesh,base64,sys
def enc(which):
    return base64.b64encode(mesh.transform(next(Path('Delovi').glob('*'+which+'*.stp'))).astype('<f4').tobytes()).decode()
a=Path(sys.argv[1]).read_text('utf8')
js=a[a.index('const norm='):a.index("const col=")]+"const col=s=>s=='rail'?0x60768d:0x25938d;\n"+a[a.index('function render('):a.index(' const out=Buffer.alloc')]
js=js[:js.index('   idx++;')] + '   idx++;const stem=p;\n' +js[js.index('   const T=meshes'):]
js=js.replace("if(stem.startsWith('U12')&&T[i+2]>195&&T[i+2]<250)bright*=1.18","")
js+="""
 const out=new Uint8ClampedArray(W*H*4);
 for(let i=0;i<K.length;i++){
  if(!K[i])continue;
  const val=A[i],z=Z[i];let m=1;
  if(K[i-1]!=K[i]||K[i+1]!=K[i]||K[i+W]!=K[i]||K[i-W]!=K[i]||Math.abs(Z[i-1]-z)>6||Math.abs(Z[i+W]-z)>6)m=.61;
  out[i*4]=(val>>16)*m;out[i*4+1]=((val>>8)&255)*m;out[i*4+2]=(val&255)*m;out[i*4+3]=255;
 }
 return out;
}
"""
s=Path('src/template.html').read_text('utf-8-sig').replace('@@RAIL@@',enc('Sina')).replace('@@BLOCK@@',enc('Klizac')).replace('@@DRAW@@',js)
Path('CPC_ST12M_69.html').write_text(s,'utf8')
test=s.split('<script>')[1].split('</script>')[0]
Path('src/check.cjs').write_text(test.split('const c=by')[0]+"""
const fs=require('fs');
for(const dir of [[-.62,.7,.34],[0,1,0],[-1,0,0],[0,-1,0]]){
 for(const z of [-34.5,0,34.5]){
 const img=render('',[['rail','',[0,0,0]],['block','',[0,0,z]]],500,680,dir,[0,6.5,z/2],145*500/680);
 let count=0;
 for(let i=3;i<img.length;i+=4)if(img[i])count++;
 if(count<5500||count>120000)throw new Error('invalid render');
 console.log('PASS',dir,z,count);
 if(dir[0]==-.62)fs.writeFileSync('src/preview'+z+'.raw',img);
 }
}
""",'utf8')
Path('src/all.js').write_text(test,'utf8')

