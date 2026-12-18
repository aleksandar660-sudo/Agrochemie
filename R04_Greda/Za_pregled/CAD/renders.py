from pathlib import Path
from PIL import Image
for p in Path('render').glob('*.ppm'):
    a=Image.open(p)
    a.thumbnail((3100,2600),Image.Resampling.LANCZOS)
    a.save(p.with_suffix('.png'))
    a.thumbnail((710,390),Image.Resampling.LANCZOS)
    a.save(p.stem+'.png')
