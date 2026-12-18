from pathlib import Path
import subprocess, tempfile
app=Path('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe')
uri=Path('DC001_Pregled_R04.html').resolve().as_uri()
p=Path(tempfile.mkdtemp(prefix='dc001_render_'))
out=Path('web_test.png').resolve()
test=subprocess.run([str(app),'--headless=new','--no-first-run','--disable-gpu-compositing','--no-default-browser-check','--disable-sync','--disable-background-networking','--user-data-dir='+str(p),'--window-size=1420,910','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-extensions','--virtual-time-budget=3500','--screenshot='+str(out),uri],timeout=22,creationflags=subprocess.CREATE_NO_WINDOW,stdout=subprocess.DEVNULL,stderr=open('edge_launch.txt','wb'))
print(test.returncode,'done')
if out.exists():
 from PIL import Image
 a=Image.open(out);a.thumbnail((840,600));a.save('testmini.png')


