from PIL import Image,ImageDraw
from pathlib import Path
p=Path('brand/v3'); src=Image.open(r'C:\Users\tanya\AppData\Local\Temp\codex-clipboard-3dfb9596-0a67-46cb-915d-1ddbad25788b.png').convert('RGBA')
# Preserve the selected artwork exactly, including its original dark green tile.
tile=src.crop((142,175,403,438))
for n in [16,24,32,48,64,128,256,512,1024]:
 tile.resize((n,n),Image.Resampling.LANCZOS).save(p/f'icon-{n}.png')
tile.resize((1024,1024),Image.Resampling.LANCZOS).save(p/'Tyaomd.ico',sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
