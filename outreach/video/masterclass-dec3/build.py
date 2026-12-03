"""Masterclass (Dec 3) social cuts from Lisa's two phone videos.

Inputs (made once, see README): _work/A.mov (IMG_6316, by the carved door) and _work/B.mov
(IMG_6317, walking), both graded to SDR with cleaned-up audio, plus Whisper word timings
in _work/tA.json and _work/tB.json.

Run:  python3 build.py            (everything)
      python3 build.py teaser     (one deliverable)
"""
import json, os, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(HERE, '_work')
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FPS = 30
FONT = os.path.expanduser('~/Library/Fonts/Jost-VF.ttf')

# brand tokens (assets/site.css)
ROSE, ROSE_H, ROSE_L = (160, 78, 92), (135, 63, 76), (227, 181, 188)
FOREST, DEEP, OAT, MID = (47, 59, 51), (20, 27, 22), (248, 244, 236), (86, 99, 91)

EVENT = dict(eyebrow='FREE LIVE MASTERCLASS', title1='Opening the Flow of Money',
             title2='Letting Go of Your Stops', date='Thursday, December 3',
             time='5:30 to 7:00 pm PT · Live on Zoom', short='THU, DEC 3 · 5:30 PM PT',
             url='lisakalmin.com/masterclass')
GAIN = {'A': 12.6, 'B': 11.5}  # dB to bring each source to about -14.5 LUFS

# ---------------------------------------------------------------- fonts
_fc = {}
def font(size, weight=700):
    k = (size, weight)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size)
        f.set_variation_by_axes([weight, 0])
        _fc[k] = f
    return _fc[k]

def tracked(draw, xy, text, f, fill, track=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + track
def tracked_w(text, f, track):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    return sum(d.textlength(c, font=f) for c in text) + track * (len(text) - 1)

# ---------------------------------------------------------------- words
def load_words(src):
    r = json.load(open(os.path.join(W, f't{src}.json')))
    return [dict(w=x['word'].strip(), s=x['start'], e=x['end'], src=src)
            for seg in r['segments'] for x in seg['words']]
WORDS = {'A': load_words('A'), 'B': load_words('B')}

TITLE_CASE = {'opening': 'Opening', 'flow': 'Flow', 'money,': 'Money,', 'letting': 'Letting',
              'go': 'Go', 'your': 'Your', 'stops.': 'Stops.'}
OVERRIDE = {('A', 50.10): 'me.', ('B', 11.50): 'Monday…', ('B', 13.62): 'spending.',
            ('B', 24.62): 'If', ('B', 30.76): 'come', ('B', 27.02): 'up', ('B', 46.24): 'There’s',
            ('B', 21.60): 'you', ('A', 30.48): 'an', ('A', 28.48): 'I',
            ('A', 39.44): 'Opening', ('B', 51.26): 'can'}
KEY = {'b+.', 'free', 'masterclass', 'thursday', 'thursday.', 'january.', 'january', 'headache,',
       '5:30', 'flow', 'stops.', 'money', 'money.', 'money,', 'stops', 'join', 'b+'}

def fix_tokens(ws):
    out = []
    i = 0
    while i < len(ws):
        w = dict(ws[i])
        nxt = ws[i + 1] if i + 1 < len(ws) else None
        if w['w'] == '5' and nxt and nxt['w'] in ('30', '.30'):
            w['w'] = '5:30'; w['e'] = nxt['e']; i += 1
        elif w['w'] == 'p' and nxt and nxt['w'] == '.m.':
            w['w'] = 'p.m.'; w['e'] = nxt['e']; i += 1
        o = OVERRIDE.get((w['src'], round(w['s'], 2)))
        if o: w['w'] = o
        if w['src'] == 'A' and 39.4 <= w['s'] <= 41.3:
            w['w'] = TITLE_CASE.get(w['w'].lower(), w['w'])
        out.append(w); i += 1
    return out

# ---------------------------------------------------------------- timeline
def fr(t): return round(t * FPS) / FPS

def build_timeline(segs):
    """segs: list of (src, start, end, zoom). Returns segs with output offsets and remapped words."""
    t = 0.0; out = []; words = []
    for src, s, e, z in segs:
        s, e = fr(s), fr(e)
        out.append(dict(src=src, s=s, e=e, z=z, o=t))
        for w in WORDS[src]:
            mid = (w['s'] + w['e']) / 2
            if s <= mid <= e and w['w'].lower().strip(',.') not in ('uh', 'um'):
                words.append(dict(w, os=t + max(w['s'], s) - s, oe=t + min(w['e'], e) - s, seg=len(out) - 1))
        t += e - s
    return out, fix_tokens(words), t

def omap(segs, src, srct):
    for g in segs:
        if g['src'] == src and g['s'] - 0.05 <= srct <= g['e'] + 0.05:
            return g['o'] + max(0, srct - g['s'])
    mine = [g for g in segs if g['src'] == src]
    if srct < mine[0]['s']: return -99.0              # before this cut
    later = [g for g in mine if g['s'] > srct]
    return later[0]['o'] if later else 999.0           # in a gap: snap to the next kept piece

def chunk(words, maxc=22):
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        txt = ' '.join(x['w'] for x in cur)
        nxt = words[i + 1] if i + 1 < len(words) else None
        brk = (nxt is None or w['w'][-1] in '.?!…' or (w['w'][-1] == ',' and len(txt) > 10)
               or nxt['seg'] != w['seg'] and nxt['os'] - w['oe'] > 0.25
               or len(txt + ' ' + nxt['w']) > maxc)
        if brk: chunks.append(cur); cur = []
    merged = []
    for c in chunks:  # fold a tiny tail like "PST." or "Money." back into the line before it
        t = ' '.join(x['w'] for x in c)
        if merged and len(t) <= 7 and len(' '.join(x['w'] for x in merged[-1] + c)) <= 26 and c[0]['seg'] == merged[-1][-1]['seg']:
            merged[-1] = merged[-1] + c
        else: merged.append(c)
    chunks = merged
    res = []
    for i, c in enumerate(chunks):
        end = c[-1]['oe'] + 0.35
        if i + 1 < len(chunks): end = min(end, chunks[i + 1][0]['os'])
        res.append(dict(words=c, s=c[0]['os'], e=max(end, c[-1]['oe'])))
    return res

def srt(chunks, path):
    def ts(t):
        ms = int(round(t * 1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
    with open(path, 'w') as f:
        for i, c in enumerate(chunks, 1):
            f.write(f"{i}\n{ts(c['s'])} --> {ts(c['e'])}\n{' '.join(w['w'] for w in c['words'])}\n\n")

# ---------------------------------------------------------------- drawing helpers
def rrect(size, r, fill):
    im = Image.new('RGBA', size, (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=fill)
    return im

def shadowed(im, blur=18, alpha=110, off=(0, 8)):
    pad = blur * 2
    sh = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    a = im.getchannel('A').point(lambda v: v * alpha // 255)
    blk = Image.new('RGBA', im.size, (0, 0, 0, 255)); blk.putalpha(a)
    sh.alpha_composite(blk, (pad + off[0], pad + off[1]))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    sh.alpha_composite(im, (pad, pad))
    return sh, pad

def fade(im, k):
    if k >= 0.999: return im
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * max(0, k)))); return im

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def env(t, a, b, fin=0.25, fout=0.2):
    if t < a or t > b: return 0
    return min(ease((t - a) / fin), ease((b - t) / fout))

def recolor(path, color, width):
    im = Image.open(path).convert('RGBA')
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    c = Image.new('RGBA', im.size, color + (255,)); c.putalpha(im.getchannel('A')); return c

# ---------------------------------------------------------------- caption chunk image
_cap = {}
def caption_img(ch, active, maxw=860, size=74):
    key = (id(ch), active, size)
    if key in _cap: return _cap[key]
    f = font(size, 700); d = ImageDraw.Draw(Image.new('L', (1, 1)))
    sp = d.textlength(' ', font=f); lh = int(size * 1.28)
    lines, cur, cw = [], [], 0
    for i, w in enumerate(ch['words']):
        ww = d.textlength(w['w'], font=f)
        if cur and cw + sp + ww > maxw: lines.append(cur); cur, cw = [], 0
        cur.append((i, w['w'], ww)); cw += (sp if len(cur) > 1 else 0) + ww
    lines.append(cur)
    H = lh * len(lines) + 40; im = Image.new('RGBA', (maxw + 80, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for li, ln in enumerate(lines):
        tw = sum(x[2] for x in ln) + sp * (len(ln) - 1); x = (im.width - tw) / 2; y = 20 + li * lh
        for i, t, ww in ln:
            if i == active:
                dr.rounded_rectangle([x - 14, y + 4, x + ww + 14, y + lh - 2], 16, fill=ROSE + (255,))
            x += ww + sp
    for li, ln in enumerate(lines):
        tw = sum(x[2] for x in ln) + sp * (len(ln) - 1); x = (im.width - tw) / 2; y = 20 + li * lh
        for i, t, ww in ln:
            kw = t.lower() in KEY and i != active
            dr.text((x, y + 2), t, font=f, fill=(ROSE_L if kw else (255, 255, 255)) + (255,),
                    stroke_width=0 if i == active else 6, stroke_fill=DEEP + (235,))
            x += ww + sp
    im, _ = shadowed(im, blur=14, alpha=90, off=(0, 6))
    _cap[key] = im; return im

# ---------------------------------------------------------------- graphic elements
_el = {}
def top_card(eyebrow, line1, line2=None, maxw=900):
    key = ('card', eyebrow, line1, line2)
    if key in _el: return _el[key]
    fe, f1, f2 = font(30, 600), font(58, 700), font(40, 500)
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    ew = tracked_w(eyebrow, fe, 5) if eyebrow else 0
    w1 = d.textlength(line1, font=f1); w2 = d.textlength(line2, font=f2) if line2 else 0
    w = int(min(maxw, max(ew, w1, w2) + 90)); h = 40 + (52 if eyebrow else 0) + 70 + (56 if line2 else 0) + 26
    im = rrect((w, h), 30, FOREST + (240,)); dr = ImageDraw.Draw(im); y = 34
    if eyebrow:
        tracked(dr, ((w - ew) / 2, y), eyebrow, fe, ROSE_L, 5); y += 52
    dr.text(((w - w1) / 2, y - 6), line1, font=f1, fill=OAT); y += 70
    if line2: dr.text(((w - w2) / 2, y - 4), line2, font=f2, fill=ROSE_L)
    _el[key] = shadowed(im, 20, 120)[0]; return _el[key]

def badge(text='B+'):
    key = ('badge', text)
    if key in _el: return _el[key]
    D = 230; im = Image.new('RGBA', (D, D), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.ellipse([0, 0, D - 1, D - 1], fill=OAT + (255,)); dr.ellipse([9, 9, D - 10, D - 10], fill=ROSE + (255,))
    f = font(108, 800); tw = dr.textlength(text, font=f)
    dr.text(((D - tw) / 2, D / 2 - 72), text, font=f, fill=OAT)
    fs = font(24, 600); lab = 'MY GRADE'; lw = tracked_w(lab, fs, 3)
    tracked(dr, ((D - lw) / 2, D - 70), lab, fs, ROSE_L, 3)
    _el[key] = shadowed(im, 18, 120)[0]; return _el[key]

def cta_pill(text, sub=None):
    key = ('cta', text, sub)
    if key in _el: return _el[key]
    f = font(46, 700); fs = font(36, 500); d = ImageDraw.Draw(Image.new('L', (1, 1)))
    tw = tracked_w(text, f, 2); w = int(tw + 110); h = 104
    pill = rrect((w, h), h // 2, ROSE + (255,)); dr = ImageDraw.Draw(pill)
    tracked(dr, ((w - tw) / 2, 22), text, f, OAT, 2)
    sw = d.textlength(sub, font=fs) if sub else 0
    W2 = max(w, int(sw) + 40); im = Image.new('RGBA', (W2, h + (66 if sub else 0)), (0, 0, 0, 0))
    im.alpha_composite(pill, ((W2 - w) // 2, 0))
    if sub:
        dr = ImageDraw.Draw(im)
        dr.text(((W2 - sw) / 2, h + 12), sub, font=fs, fill=(255, 255, 255), stroke_width=5, stroke_fill=DEEP + (220,))
    _el[key] = shadowed(im, 16, 120)[0]; return _el[key]

def logo_bug(width=300):
    key = ('bug', width)
    if key not in _el:
        _el[key] = shadowed(fade(recolor(os.path.join(ROOT, 'img/logo.png'), (255, 255, 255), width), 0.92), 10, 140, (0, 3))[0]
    return _el[key]

# ---------------------------------------------------------------- end card
def end_card_layers(Wd, Ht, mode):
    """Returns list of (image, x, y, delay). mode: 'reel' | 'story' | 'feed'."""
    key = ('end', Wd, Ht, mode)
    if key in _el: return _el[key]
    L = []; s = Ht / 1920 if mode != 'feed' else 0.80
    def center(im, y, delay): L.append((im, (Wd - im.width) // 2, int(y), delay))
    def text_im(t, f, col, track=0):
        w = int(tracked_w(t, f, track)) + 8; im = Image.new('RGBA', (w, int(f.size * 1.4)), (0, 0, 0, 0))
        tracked(ImageDraw.Draw(im), (4, 0), t, f, col, track); return im
    top = 230 if mode == 'reel' else (260 if mode == 'story' else 170)
    lg = recolor(os.path.join(ROOT, 'img/logo-stacked.png'), FOREST, int(440 * s)); center(lg, top, 0.0)
    y = top + lg.height + int(90 * s)
    center(text_im(EVENT['eyebrow'], font(int(34 * s), 600), ROSE, 6), y, 0.10); y += int(70 * s)
    center(text_im('Opening the Flow', font(int(92 * s), 700), FOREST), y, 0.18); y += int(108 * s)
    center(text_im('of Money', font(int(92 * s), 700), FOREST), y, 0.18); y += int(120 * s)
    center(text_im(EVENT['title2'], font(int(50 * s), 500), ROSE_H), y, 0.26); y += int(100 * s)
    rule = rrect((int(120 * s), 4), 2, ROSE_L + (255,)); center(rule, y, 0.3); y += int(46 * s)
    center(text_im(EVENT['date'], font(int(52 * s), 600), FOREST), y, 0.34); y += int(72 * s)
    center(text_im(EVENT['time'], font(int(40 * s), 400), MID), y, 0.38); y += int(100 * s)
    btn_text = 'RESERVE YOUR FREE SEAT'
    f = font(int(44 * s), 700); tw = tracked_w(btn_text, f, 2); bw, bh = int(tw + 120 * s), int(110 * s)
    btn = rrect((bw, bh), bh // 2, ROSE + (255,)); tracked(ImageDraw.Draw(btn), ((bw - tw) / 2, (bh - f.size * 1.25) / 2), btn_text, f, OAT, 2)
    btn = shadowed(btn, 14, 70)[0]; L.append((btn, (Wd - btn.width) // 2, y - 28, 0.46, 'pulse')); y += bh + int(40 * s)
    center(text_im(EVENT['url'], font(int(46 * s), 600), FOREST), y, 0.54); y += int(70 * s)
    if mode == 'story':
        arrow = Image.new('RGBA', (80, 90), (0, 0, 0, 0)); ad = ImageDraw.Draw(arrow)
        ad.line([(40, 0), (40, 70)], fill=ROSE, width=8); ad.polygon([(10, 50), (70, 50), (40, 88)], fill=ROSE)
        center(text_im('TAP THE LINK BELOW TO REGISTER', font(32, 600), ROSE_H, 3), y + 10, 0.6)
        center(arrow, y + 70, 0.62)  # the sticker goes under this arrow (about y 1500 to 1640)
    else:
        center(text_im('Link in bio', font(int(38 * s), 500), MID), y, 0.6)
    L = [l if len(l) == 5 else l + (None,) for l in L]
    _el[key] = L; return L

def lotus_bg(Wd, Ht):
    key = ('lotus', Wd, Ht)
    if key not in _el:
        bg = Image.new('RGBA', (Wd, Ht), OAT + (255,))
        lo = fade(recolor(os.path.join(ROOT, 'img/lotus.png'), ROSE_L, 900), 0.35)
        bg.alpha_composite(lo, (Wd - 620, Ht - lo.height + 120))
        _el[key] = bg
    return _el[key]

def draw_end(frame, t, t0, Wd, Ht, mode):
    k = ease((t - t0) / 0.35)
    if k <= 0: return
    frame.alpha_composite(fade(lotus_bg(Wd, Ht), k))
    for im, x, y, delay, fx in end_card_layers(Wd, Ht, mode):
        a = ease((t - t0 - 0.15 - delay) / 0.4)
        if a <= 0: continue
        if fx == 'pulse':
            p = 1 + 0.035 * max(0, math.sin((t - t0 - 0.9) * 2 * math.pi / 1.4)) if t - t0 > 0.9 else 1
            if p != 1:
                im2 = im.resize((int(im.width * p), int(im.height * p)), Image.BICUBIC)
                x, y, im = x - (im2.width - im.width) // 2, y - (im2.height - im.height) // 2, im2
        frame.alpha_composite(fade(im, a), (x, int(y + 30 * (1 - a))))

# ---------------------------------------------------------------- deliverables
# segments: (source, start, end, zoom). Times are in source seconds from the Whisper words.
B_HOOK = [('B', 7.98, 12.04, 1.00), ('B', 13.56, 14.16, 1.14), ('B', 14.20, 16.98, 1.00),
          ('B', 17.12, 20.50, 1.14), ('B', 21.00, 23.30, 1.00)]
B_INVITE = [('B', 24.56, 27.30, 1.14), ('B', 27.66, 30.30, 1.00), ('B', 30.70, 33.66, 1.14)]
B_CLOSE = [('B', 39.40, 41.66, 1.00), ('B', 42.56, 45.54, 1.14), ('B', 46.18, 51.62, 1.00),
           ('B', 51.88, 52.92, 1.14), ('B', 53.16, 54.06, 1.00)]
B_TEASE = [('B', 24.60, 27.26, 1.00), ('B', 27.68, 30.24, 1.14), ('B', 30.74, 33.62, 1.00)]
A_PROMO = [('A', 28.40, 34.16, 1.00), ('A', 34.50, 39.30, 1.12), ('A', 39.38, 41.30, 1.18),
           ('A', 41.40, 48.80, 1.00), ('A', 48.96, 50.56, 1.12)]
FACE = {'A': (540, 980), 'B': (560, 1080)}  # zoom anchor near the mouth so punch-ins don't push the face into the captions

def g_primary(segs, mode):
    m = lambda src, x: omap(segs, src, x)
    return [
        ('card', 0.0, m('B', 15.30), ('', 'Grading my Black Friday', 'and Cyber Monday spending')),
        ('badge', m('B', 15.40), m('B', 20.45), 'B+'),
        ('card', m('B', 21.05), m('B', 23.30), ('', 'What’s your grade?', None)),
        ('card', m('B', 31.50), m('B', 42.50), (EVENT['eyebrow'], EVENT['short'], None)),
        ('card', m('B', 42.60), m('B', 45.50), ('THE CLASS', EVENT['title1'], EVENT['title2'])),
        ('cta', m('B', 46.20), None, ('RESERVE YOUR FREE SEAT', 'Link in bio · ' + EVENT['url'])),
    ]

def g_teaser(segs, mode):
    m = lambda src, x: omap(segs, src, x)
    return [('card', 0.0, m('B', 30.70), ('', 'Don’t wake up in January', 'with a financial headache')),
            ('card', m('B', 30.75), None, (EVENT['eyebrow'], EVENT['short'], None))]

def g_promo(segs, mode):
    m = lambda src, x: omap(segs, src, x)
    cta = 'Link in bio · ' + EVENT['url'] if mode != 'story' else None
    return [('card', 0.0, m('A', 34.50), ('', 'Don’t just bite the bullet', 'in January')),
            ('card', m('A', 34.55), m('A', 39.38), (EVENT['eyebrow'], EVENT['short'], None)),
            ('card', m('A', 39.40), m('A', 41.40), ('THE CLASS', EVENT['title1'], EVENT['title2'])),
            ('cta', m('A', 41.40), None, ('RESERVE YOUR FREE SEAT', cta))]

def no_gfx(segs, mode):
    return []  # door cuts: no cards over the face; the end card carries the event info and CTA

DELIV = {
    'primary-reel':   dict(segs=B_HOOK + B_INVITE + B_CLOSE, gfx=g_primary, mode='reel', end=4.0),
    'feed-4x5':       dict(segs=B_HOOK + B_INVITE + B_CLOSE, gfx=g_primary, mode='feed', end=4.0),
    # opens on "Hi everybody, it's Lisa. It's Cyber Monday."; captions sit above her head, cards over the sweater
    'short-promo':    dict(segs=[('A', 0.00, 2.90, 1.12)] + A_PROMO, gfx=no_gfx, mode='reel', end=4.0,
                           lay=dict(cap_y=255, card_y=1330, bug=None), face={'A': (540, 300)}),
    'teaser':         dict(segs=B_TEASE, gfx=g_teaser, mode='reel', end=1.9),
    'story-1':        dict(segs=A_PROMO[:2], gfx=no_gfx, mode='story', end=0,
                           lay=dict(cap_y=285, card_y=1330), face={'A': (540, 300)}),
    'story-2':        dict(segs=A_PROMO[2:], gfx=no_gfx, mode='story', end=3.5,
                           lay=dict(cap_y=285, card_y=1330), face={'A': (540, 300)}),
}

def layout(mode):
    if mode == 'feed': return dict(Wd=1080, Ht=1350, yoff=200, cap_y=1170, card_y=70, bug=None, cta_y=880, badge=(800, 260))
    if mode == 'story': return dict(Wd=1080, Ht=1920, yoff=0, cap_y=1260, card_y=270, bug=None, cta_y=1400, badge=(800, 640))
    return dict(Wd=1080, Ht=1920, yoff=0, cap_y=1430, card_y=290, bug=(195,), cta_y=1140, badge=(800, 640))

def render(name, variant):
    cfg = DELIV[name]; mode = cfg['mode']; L = dict(layout(mode), **cfg.get('lay', {})); Wd, Ht = L['Wd'], L['Ht']
    face = dict(FACE, **cfg.get('face', {}))  # zoom anchor; near the top of the head keeps punch-ins clear of top captions
    segs, words, dur = build_timeline(cfg['segs'])
    chunks = chunk(words)
    endlen = cfg['end'] if variant != 'clean' else 0
    total = dur + endlen
    gfx = cfg['gfx'](segs, mode); _cap.clear()
    if name == 'story-1': gfx = [g for g in gfx if g[1] < dur and g[0] != 'cta']
    if name == 'story-2': gfx = [g for g in gfx if g[0] == 'cta' or (g[2] or 0) > 0.1]
    srt(chunks, os.path.join(HERE, f'{name}.srt'))
    out = os.path.join(HERE, f'{name}' + {'captions': '', 'nocaptions': '-no-captions', 'clean': '-clean'}[variant] + '.mp4')

    # ---- ffmpeg graph
    inputs = ['-i', os.path.join(W, 'A.mov'), '-i', os.path.join(W, 'B.mov')]
    fc = []; idx = {'A': 0, 'B': 1}
    for i, g in enumerate(segs):
        z = g['z']; cw, chh = 1080 / z, 1920 / z; cx, cy = face[g['src']]
        x = min(max(cx - cw / 2, 0), 1080 - cw); y = min(max(cy - chh / 2, 0), 1920 - chh)
        n = idx[g['src']]; d = g['e'] - g['s']
        fc.append(f"[{n}:v]trim=start={g['s']:.4f}:end={g['e']:.4f},setpts=PTS-STARTPTS,"
                  f"crop={int(cw)//2*2}:{int(chh)//2*2}:{int(x)}:{int(y)},scale=1080:1920:flags=lanczos,setsar=1[v{i}]")
        fc.append(f"[{n}:a]atrim=start={g['s']:.4f}:end={g['e']:.4f},asetpts=PTS-STARTPTS,volume={GAIN[g['src']]}dB,"
                  f"afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.04):.4f}:d=0.04[a{i}]")
    cat = ''.join(f'[v{i}][a{i}]' for i in range(len(segs)))
    n = len(segs)
    if endlen:
        fc.append(f"color=c=0xF8F4EC:s=1080x1920:r={FPS}:d={endlen},setsar=1[vend]")
        fc.append(f"anullsrc=r=48000:cl=mono,atrim=0:{endlen}[aend]")
        cat += '[vend][aend]'; n += 1
    fc.append(f"{cat}concat=n={n}:v=1:a=1[vc][ac]")
    vlast = '[vc]'
    if mode == 'feed':
        fc.append(f"[vc]crop=1080:1350:0:{L['yoff']}[vcr]"); vlast = '[vcr]'
    if variant != 'clean':
        inputs += ['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{Wd}x{Ht}', '-r', str(FPS), '-i', 'pipe:0']
        fc.append(f"{vlast}[2:v]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[vo]"); vlast = '[vo]'
    else:
        fc.append(f"{vlast}format=yuv420p[vo]"); vlast = '[vo]'
    fc.append("[ac]alimiter=limit=0.84:level=false,aresample=48000[ao]")
    cmd = ['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', vlast, '-map', '[ao]',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '10M', '-bufsize', '20M', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
           '-r', str(FPS), '-movflags', '+faststart', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
           '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', f'{total:.3f}', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE if variant != 'clean' else None)
    if variant != 'clean':
        nframes = int(round(total * FPS))
        for fi in range(nframes):
            t = fi / FPS
            frame = Image.new('RGBA', (Wd, Ht), (0, 0, 0, 0))
            draw_frame(frame, t, dur, endlen, gfx, chunks if variant == 'captions' else [], L, mode)
            p.stdin.write(frame.tobytes())
        p.stdin.close()
    p.wait()
    if p.returncode: raise SystemExit(f'ffmpeg failed for {out}')
    print('wrote', os.path.relpath(out, HERE), f'{total:.1f}s')
    return out

def draw_frame(frame, t, dur, endlen, gfx, chunks, L, mode):
    Wd = L['Wd']
    on_end = endlen and t >= dur
    if not on_end or t < dur + 0.35:
        if L['bug']:
            b = logo_bug(260); frame.alpha_composite(b, ((Wd - b.width) // 2, L['bug'][0] - b.height // 2))
        for kind, a, b_, arg in gfx:
            end = b_ if b_ is not None else dur
            k = env(t, a, end, 0.25, 0.2)
            if k <= 0: continue
            if kind == 'card':
                im = top_card(*arg); frame.alpha_composite(fade(im, k), ((Wd - im.width) // 2, int(L['card_y'] - 30 * (1 - k))))
            elif kind == 'badge':
                im = badge(arg); pk = ease((t - a) / 0.3); sc = 0.6 + 0.5 * pk - 0.1 * ease((t - a - 0.3) / 0.2)
                im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
                cx, cy = L['badge']; frame.alpha_composite(fade(im2, k), (cx - im2.width // 2 + 60, cy - im2.height // 2))
            elif kind == 'cta':
                im = cta_pill(*arg); p = 1 + 0.03 * max(0, math.sin((t - a) * 2 * math.pi / 1.3))
                if p > 1.001: im = im.resize((int(im.width * p), int(im.height * p)), Image.BICUBIC)
                yy = L['card_y'] + 80
                frame.alpha_composite(fade(im, k), ((Wd - im.width) // 2, int(yy - im.height // 2 + 20 * (1 - k))))
        for c in chunks:
            if c['s'] <= t < c['e']:
                act = -1
                for i, w in enumerate(c['words']):
                    if w['os'] <= t: act = i
                im = caption_img(c, act)
                frame.alpha_composite(im, ((Wd - im.width) // 2, L['cap_y'] - im.height // 2))
                break
    if endlen:
        draw_end(frame, t, dur, Wd, L['Ht'], mode)

if __name__ == '__main__':
    names = sys.argv[1:] or list(DELIV)
    for nm in names:
        for v in ('captions', 'nocaptions', 'clean'):
            render(nm, v)
