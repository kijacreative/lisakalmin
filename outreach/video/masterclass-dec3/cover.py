"""Cover images (9:16 and 4:5) from a frame of the door video. Run after build.py's _work files exist."""
import os, subprocess
from PIL import Image, ImageDraw
import build as b

HERE = b.HERE
src = os.path.join(b.W, 'cover_frame.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.0', '-i', os.path.join(b.W, 'A.mov'), '-frames:v', '1', src], check=True)
photo = Image.open(src).convert('RGBA')

def make(Wd, Ht, yoff, name):
    im = photo.crop((0, yoff, 1080, yoff + Ht))
    # darken the lower part so the headline reads
    grad = Image.new('L', (1, Ht))
    for y in range(Ht):
        grad.putpixel((0, y), int(215 * max(0, (y - Ht * 0.45) / (Ht * 0.55)) ** 1.3))
    shade = Image.new('RGBA', (Wd, Ht), b.DEEP + (255,)); shade.putalpha(grad.resize((Wd, Ht)))
    im.alpha_composite(shade)
    s = Ht / 1920 if Ht > 1500 else 0.7
    bug = b.logo_bug(300); im.alpha_composite(bug, ((Wd - bug.width) // 2, int(200 * s) if Ht > 1500 else 60))
    d = ImageDraw.Draw(im)
    lines = ['Don’t wake up', 'in January with a', 'financial headache']
    f = b.font(int(104 * s), 800); lh = int(118 * s)
    y = Ht - (int(720 * s) if Ht > 1500 else 430)
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=f)
        d.text(((Wd - w) / 2, y + i * lh), ln, font=f, fill=(b.ROSE_L if i == 2 else (255, 255, 255)),
               stroke_width=4, stroke_fill=b.DEEP)
    y += lh * 3 + int(40 * s)
    pill = b.cta_pill('FREE MASTERCLASS · THU, DEC 3')
    im.alpha_composite(pill, ((Wd - pill.width) // 2, y - 30))
    out = os.path.join(HERE, name); im.convert('RGB').save(out, quality=94); print('wrote', name)

make(1080, 1920, 0, 'cover-9x16.jpg')
make(1080, 1350, 300, 'cover-4x5.jpg')
