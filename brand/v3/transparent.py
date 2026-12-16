from pathlib import Path
from PIL import Image
from collections import deque

root = Path(r'D:\AI\Codex\Tyaomd\brand\v3')
src = root / 'icon-1024.png'
im = Image.open(src).convert('RGBA')
w, h = im.size
px = im.load()

def is_bg(r, g, b):
    return r > 190 and g > 185 and b > 175 and abs(r - g) < 30 and abs(g - b) < 30

seen = bytearray(w * h)
q = deque()
for x, y in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
    q.append((x, y)); seen[y * w + x] = 1
while q:
    x, y = q.popleft()
    r, g, b, a = px[x, y]
    if not is_bg(r, g, b):
        continue
    px[x, y] = (r, g, b, 0)
    for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
        if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx]:
            seen[ny * w + nx] = 1
            q.append((nx, ny))

# Soften the outer one-pixel fringe against the cream background.
for y in range(h):
    for x in range(w):
        r, g, b, a = px[x, y]
        if a == 0:
            continue
        near = False
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] == 0:
                near = True; break
        if near and min(r, g, b) > 140:
            # Partial coverage blended with cream.
            alpha = int(max(0, min(255, (255 - min(r, g, b)) * 2.2)))
            px[x, y] = (r, g, b, alpha)

im.save(root / 'icon-1024.png')
for n in [16, 24, 32, 48, 64, 128, 256, 512]:
    im.resize((n, n), Image.Resampling.LANCZOS).save(root / f'icon-{n}.png')
im.save(root / 'Tyaomd.ico', sizes=[(n, n) for n in [16, 24, 32, 48, 64, 128, 256]])
print('alpha corners', [im.getpixel(p)[3] for p in [(0,0),(1023,0),(0,1023),(1023,1023)]])
