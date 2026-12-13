from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, zipfile

ROOT=Path(__file__).parent
INK='#232B27'; PAPER='#F4F1E9'; SAGE='#87A991'; GRAY='#8A998E'; TILE='#E2EAE1'
def font(n):
    return ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
def symbol(d,x,y,s,color='#FFFFFF',lines=GRAY,back=TILE):
    def box(a): return tuple(int(v*s+(x if i%2==0 else y)) for i,v in enumerate(a))
    d.rounded_rectangle(box((198,148,366,364)),radius=int(29*s),fill=color,outline='#ADBCAF',width=max(1,int(2*s)))
    d.polygon([(int(x+a*s),int(y+b*s)) for a,b in [(310,148),(366,148),(366,204)]],fill=back)
    d.polygon([(int(x+a*s),int(y+b*s)) for a,b in [(310,148),(310,190),(324,204),(366,204)]],fill='#CDD9CA')
    d.rounded_rectangle(box((232,242,316,253)),radius=max(1,int(5*s)),fill=lines)
    d.rounded_rectangle(box((232,278,300,289)),radius=max(1,int(5*s)),fill=lines)
    d.line([(int(x+331*s),int(y+264*s)),(int(x+331*s),int(y+312*s))],fill=SAGE,width=max(1,int(2*s)))
    d.rounded_rectangle(box((327,275,335,302)),radius=max(1,int(3*s)),fill=SAGE)
def icon(n=1024):
    im=Image.new('RGBA',(1024,1024)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((24,24,1000,1000),radius=224,fill=TILE)
    symbol(d,-52,0,2)
    return im.resize((n,n),Image.Resampling.LANCZOS)

for folder in ['icons','logos','social','documents']: (ROOT/folder).mkdir(exist_ok=True)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect x="12" y="12" width="488" height="488" rx="112" fill="{TILE}"/><g transform="translate(-26 0)"><path d="M227 148h83l56 56v131q0 29-29 29H227q-29 0-29-29V177q0-29 29-29" fill="#FFFFFF" stroke="#ADBCAF" stroke-width="2"/><path d="M310 148v42q0 14 14 14h42" fill="#CDD9CA"/><path d="M237 247.5h73.5M237 283.5h57.5" stroke="{GRAY}" stroke-width="11" stroke-linecap="round"/><path d="M331 264v48" stroke="{SAGE}" stroke-width="2"/><rect x="327" y="275" width="8" height="27" rx="3" fill="{SAGE}"/></g></svg>'''
(ROOT/'icons/app.svg').write_text(svg,encoding='utf8')
for n in [16,20,24,32,40,48,64,128,256,512,1024]: icon(n).save(ROOT/f'icons/app-{n}.png')
icon().save(ROOT/'icons/app.ico',sizes=[(n,n) for n in [16,24,32,48,64,128,256]])
icon().save(ROOT/'social/avatar-1024.png')
for name,bg,fg in [('light',PAPER,INK),('dark',INK,PAPER),('transparent',None,INK)]:
    im=Image.new('RGBA',(1600,400),bg or (0,0,0,0)); im.alpha_composite(icon(280),(60,60)); d=ImageDraw.Draw(im)
    d.text((390,86),'Tyaomd',font=font(162),fill=fg); im.save(ROOT/f'logos/wordmark-{name}.png')
    content=svg[svg.index('<rect'):svg.rindex('</svg>')]
    (ROOT/f'logos/wordmark-{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 400">'+(f'<rect width="1600" height="400" fill="{bg}"/>' if bg else '')+f'<g transform="translate(60 60) scale(.547)">{content}</g><text x="390" y="263" font-family="Segoe UI, sans-serif" font-size="162" fill="{fg}">Tyaomd</text></svg>',encoding='utf8')
im=Image.new('RGBA',(256,256)); d=ImageDraw.Draw(im); symbol(d,-15,-10,.85,'#FFFFFF',GRAY,(0,0,0,0)); d.text((89,174),'.md',font=font(28),fill=INK); im.save(ROOT/'documents/markdown-256.png'); im.save(ROOT/'documents/markdown.ico',sizes=[(n,n) for n in [16,32,48,64,128,256]])
for name,w,h in [('banner',1500,500),('social-card',1200,630)]:
    im=Image.new('RGB',(w,h),PAPER); im.paste(icon(240),(90,(h-240)//2),icon(240)); d=ImageDraw.Draw(im)
    d.text((390,h//2-88),'Tyaomd',font=font(112),fill=INK); d.text((397,h//2+65),'A quieter place to write.',font=font(29),fill='#64766B'); im.save(ROOT/f'social/{name}.png')
board=Image.new('RGB',(1600,1120),PAPER); d=ImageDraw.Draw(board); d.text((70,35),'Tyaomd / Brand assets',font=font(58),fill=INK)
board.paste(icon(360),(70,160),icon(360)); d.text((500,210),'Tyaomd',font=font(130),fill=INK); d.text((510,385),'A quieter place to write.',font=font(36),fill='#64766B')
for i,(c,label) in enumerate([(TILE,'Soft sage'),(PAPER,'Paper'),(SAGE,'Sage'),(GRAY,'Quiet gray')]):
    x=70+i*375; d.rounded_rectangle((x,580,x+330,710),radius=20,fill=c,outline='#CDD0C7'); d.text((x,730),label+'  '+c,font=font(25),fill=INK)
for i,n in enumerate([16,24,32,48,64,128]):
    x=70+i*180; board.paste(icon(n),(x,850),icon(n)); d.text((x,1000),str(n)+' px',font=font(22),fill=INK)
board.save(ROOT/'preview.png')
manifest=[]
for p in ROOT.rglob('*'):
    if p.suffix=='.png':
        with Image.open(p) as im: im.verify()
        manifest.append(str(p.relative_to(ROOT)))
(ROOT/'validation.json').write_text(json.dumps({'pngs_verified':len(manifest),'files':manifest},indent=2),encoding='utf8')
print('PNG files verified:',len(manifest))
