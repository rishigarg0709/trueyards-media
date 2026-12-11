"""India's Hidden Maps #10 (11 Dec 2026 midday): Gurugram's towers stand on about a hundred villages' fields.
The farms outside each village's old boundary line were sold; the villages inside stayed (about 50 still in the city).
Look C Midnight Gold for the generated shots, real bright daylight Gurugram photo on frame 0, series red #FF4B3E as the ONE accent,
D115 caption system (light white captions, one red box on the key word, chapter label top left, small caps sources).
Voice Tara. Built from drafts/2026-12-10-hidden-maps-9/build.py.
Run: SC=2 python3 build.py"""
import os, json, subprocess, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK = (255, 75, 62), (255, 255, 255), (8, 20, 40)
BLL, CY = (40, 70, 110), (110, 210, 240)
R = "/home/claude/trueyards-media/"
FR = R + "scripts/reel/fonts/"
GL = "/mnt/skills/examples/canvas-design/canvas-fonts/Gloock-Regular.ttf"
def font(p, s): return ImageFont.truetype(p, int(s * SC))
FB = lambda s: font(FR + "InterDisplay-Black.otf", s)
FX = lambda s: font(FR + "InterDisplay-ExtraBold.otf", s)
FS = lambda s: font(FR + "Inter-SemiBold.otf", s)
FM = lambda s: font(FR + "IBMPlexMono-Bold.ttf", s)
FG = lambda s: font(GL, s)
ENC = "-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0"
for d in ("seg", "ov", "gfx"): os.makedirs(d, exist_ok=True)
M = R + "library/media/2026-12-11-midday-%s-4k.jpg"
STK = R + "library/stock/ty1211-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…").replace("...", "")
NUM = [(("nineteen", "sixties"), "1960s"), (("fifty",), "50")]
WORDS = []; i = 0
while i < len(RAW):
    done = False
    for k, v in NUM:
        n = len(k); seg = [norm(w[0]) for w in RAW[i:i + n]]
        if tuple(seg) == k:
            tail = RAW[i + n - 1][0].replace("...", ""); punct = tail[len(tail.rstrip(".,?!")):]
            WORDS.append([v + punct, RAW[i][1], RAW[i + n - 1][2]]); i += n; done = True; break
    if not done: WORDS.append([RAW[i][0].replace("...", ""), RAW[i][1], RAW[i][2]]); i += 1

def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(c)

def wt(word, after=0.0, end=False, exact=False):
    for w in WORDS:
        n_ = norm(w[0])
        if w[1] >= after - 0.01 and (n_ == word.lower() if exact else n_.startswith(word.lower())): return w[2] if end else w[1]
    raise SystemExit("word not found " + word)

# ---------- anchors ----------
t_from = wt("from"); t_hookend = t_from; t_farm = wt("farmland"); t_l3 = wt("the", t_farm, exact=True); t_malls = wt("malls")
t_but = wt("but"); t_line = wt("line", t_but); t_out = wt("outside"); t_ins = wt("inside", t_out + 0.3, exact=True)
t_ab50 = wt("about", t_ins); t_nathu = wt("in", t_ab50 + 0.5, exact=True); t_cars = wt("cars"); t_houses = wt("the", t_cars, exact=True)
t_rented = wt("rented"); t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(frm=t_from, farm=t_farm, l3=t_l3, malls=t_malls, but=t_but, line=t_line, out=t_out, ins=t_ins, ab50=t_ab50, nathu=t_nathu,
         cars=t_cars, houses=t_houses, rented=t_rented, send=t_send, follow=t_follow, END=END)

# ---------- images ----------
def fit(img, w, h, focus=(0.5, 0.5), zoom=1.0, box=None):
    im = img if isinstance(img, Image.Image) else Image.open(img).convert("RGB")
    if box: im = im.crop(box)
    iw, ih = im.size; r = max(w / iw, h / ih) * zoom
    nw, nh = int(iw * r), int(ih * r); im = im.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus[0]); y = int((nh - h) * focus[1]); return im.crop((x, y, x + w, y + h))

def vis(name, t0, t1, img, z0=1.0, z1=1.07, box=None, px=0.5, py=0.5, focus=(0.5, 0.5)):
    n = round((t1 - t0) * FPS); bw, bh = int(W * 1.25), int(H * 1.25)
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    p = f"seg/{name}.png"; fit(img, bw, bh, focus, 1.0, box).save(p)
    zp = (f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)*{px}':y='(ih-ih/zoom)*{py}':d=1:s={W}x{H}:fps={FPS}")
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -loop 1 -i {p} -vf \"{zp},format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4")
    return [name, t0, t1]

def frames(name, t0, t1, fn):
    n = round((t1 - t0) * FPS); d = f"gfx/{name}"
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    subprocess.run(f"rm -rf {d}", shell=True); os.makedirs(d, exist_ok=True)
    for i in range(n): fn(i / FPS).convert("RGB").save(f"{d}/{i:04d}.jpg", quality=92)
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {d}/%04d.jpg {ENC} seg/{name}.mp4"); return [name, t0, t1]

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def bright(src, out, c=1.12, b=1.06, box=None):
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    im = ImageEnhance.Color(im).enhance(c); im = ImageEnhance.Brightness(im).enhance(b); im = ImageEnhance.Contrast(im).enhance(1.05)
    im.save(out, quality=95); return out
STREET = bright(R + "drafts/2026-12-11-hidden-maps-10/street-clean.jpg", "gfx/street.jpg", 1.10, 1.08)
TOWERS = bright(STK % "gurgaon-towers", "gfx/towers.jpg", 1.10, 1.10)
# generated: 1 aerial village ringed by towers, 2 wheat field + skyline, 3 narrow lane, 4 stacked houses + towers at dusk
AER = bright(M % 1, "gfx/aer.jpg", 1.05, 1.12)
LANE = bright(M % 3, "gfx/lane.jpg", 1.05, 1.15)
STACK = bright(M % 4, "gfx/stack.jpg", 1.05, 1.12)
VC = (1380, 2950, 1330)   # village pocket centre x, y and radius in the 3072x5504 aerial (checked on stills)

def smallcaps_on(d, txt, y, size=24, fill=(240, 236, 228)):
    f = FM(size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2; d.text((x, y * SC), txt, font=f, fill=fill)

# ring: the old village boundary draws on around the village pocket
AER_IMG = Image.open(AER).convert("RGB")
def ring_frame(t, dur):
    z = 1.0 + 0.06 * t / dur; cw, ch = 3072 / z, 5461 / z
    x0 = max(0, min(3072 - cw, VC[0] - cw / 2)); y0 = max(0, min(5504 - ch, VC[1] - ch * 0.48))
    im = AER_IMG.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)
    s = W / cw; cx, cy, r = (VC[0] - x0) * s, (VC[1] - y0) * s, VC[2] * s
    o = Image.new("RGBA", (W, H), (6, 10, 20, int(80 * ease(t / 1.0)))); od = ImageDraw.Draw(o)
    od.ellipse((cx - r, cy - r * 0.92, cx + r, cy + r * 0.92), fill=(0, 0, 0, 0))
    im = Image.alpha_composite(im.convert("RGBA"), o); d = ImageDraw.Draw(im)
    arc = 360 * ease(t / 1.2)
    d.arc((cx - r, cy - r * 0.92, cx + r, cy + r * 0.92), -90, -90 + arc, fill=RED + (255,), width=10 * SC)
    return im.convert("RGB")

# map: about 50 villages inside a schematic Gurugram outline
MAPBG = Image.blend(fit(Image.open(STACK).convert("RGB"), W, H).filter(ImageFilter.GaussianBlur(22 * SC)), Image.new("RGB", (W, H), (8, 16, 30)), 0.55)
OUT = [(x, 470 + (y - 500) * 0.7) for x, y in [(250, 560), (520, 500), (800, 560), (900, 760), (930, 1020), (860, 1260), (700, 1380), (430, 1400), (230, 1290), (150, 1050), (170, 780)]]
def inside(x, y):
    c = False; n = len(OUT)
    for i in range(n):
        (x1, y1), (x2, y2) = OUT[i], OUT[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
_r = random.Random(11); VIL = []
while len(VIL) < 50:
    x, y = _r.uniform(160, 920), _r.uniform(470, 1110)
    if inside(x, y) and all((x - a) ** 2 + (y - b) ** 2 > 46 ** 2 for a, b in VIL): VIL.append((x, y))
VIL.sort(key=lambda p: p[1] + 0.3 * p[0])
def map_frame(t):
    im = MAPBG.copy().convert("RGBA"); o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(o)
    od.polygon([(x * SC, y * SC) for x, y in OUT], fill=(30, 44, 70, 170))
    im = Image.alpha_composite(im, o); d = ImageDraw.Draw(im)
    pts = [(x * SC, y * SC) for x, y in OUT]; d.line(pts + [pts[0]], fill=(235, 238, 245, 255), width=4 * SC, joint="curve")
    f = FX(40); tx = "GURUGRAM"; d.text(((W - d.textlength(tx, font=f)) / 2, 395 * SC), tx, font=f, fill=(255, 255, 255, 255))
    n = int(50 * ease((t - 0.2) / 1.6))
    for k, (x, y) in enumerate(VIL[:n]):
        r = 11; d.ellipse(((x - r) * SC, (y - r) * SC, (x + r) * SC, (y + r) * SC), fill=RED + (255,), outline=(255, 255, 255, 255), width=2 * SC)
    if t > 0.2:
        bf = FX(64); tx = "ABOUT 50 VILLAGES"; tw = d.textlength(tx, font=bf); x = (W - tw) / 2; y = 270 * SC
        d.rounded_rectangle((x - 22 * SC, y - 14 * SC, x + tw + 22 * SC, y + 88 * SC), 14 * SC, fill=RED + (255,)); d.text((x, y), tx, font=bf, fill=(255, 255, 255, 255))
    smallcaps_on(d, "Schematic, not to scale  ·  The Tribune, 2019", 1150, 22)
    return im.convert("RGB")

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(TOWERS, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: the hill city India built,", "then left")
def follow_frame(t):
    im = BG_END.copy(); d = ImageDraw.Draw(im); a = ease(t / 0.5); cy = int((700 + 40 * (1 - a)) * SC)
    ic = ICON.resize((170 * SC, 170 * SC)); im.paste(ic, ((W - 170 * SC) // 2, cy - 190 * SC), ic)
    f = FB(72); t1, t2 = "True", "Yards"; tw = d.textlength(t1 + t2, font=f); x = (W - tw) / 2
    d.text((x, cy), t1, font=f, fill=WHITE); d.text((x + d.textlength(t1, font=f), cy), t2, font=f, fill=(40, 195, 157))
    sf = FM(30); st = "INDIA'S HIDDEN MAPS"; d.text(((W - d.textlength(st, font=sf)) / 2, cy + 110 * SC), st, font=sf, fill=RED)
    tapped = t >= 1.35; bw, bh = 460 * SC, 116 * SC; bx, by = (W - bw) // 2, cy + 200 * SC
    sc = 1.0 - 0.06 * math.sin(min(1, max(0, (t - 1.2) / 0.3)) * math.pi); w2, h2 = int(bw * sc), int(bh * sc)
    bx2, by2 = bx + (bw - w2) // 2, by + (bh - h2) // 2
    d.rounded_rectangle((bx2, by2, bx2 + w2, by2 + h2), 30 * SC, fill=(54, 60, 66) if tapped else (0, 149, 246))
    tx = "Following  ✓" if tapped else "Follow"; tf = FX(50 if tapped else 54)
    d.text((bx2 + (w2 - d.textlength(tx, font=tf)) / 2, by2 + (h2 - 62 * SC) / 2), tx, font=tf, fill=WHITE)
    if 1.2 < t < 2.0:
        r = int((30 + 120 * ease((t - 1.2) / 0.8)) * SC); al = int(200 * (1 - (t - 1.2) / 0.8))
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(o); cx, cyy = bx + bw - 90 * SC, by + bh // 2
        od.ellipse((cx - r, cyy - r, cx + r, cyy + r), outline=(255, 255, 255, al), width=6 * SC)
        od.ellipse((cx - 22 * SC, cyy - 22 * SC, cx + 22 * SC, cyy + 22 * SC), fill=(255, 255, 255, min(230, al + 40)))
        im.paste(o, (0, 0), o); d = ImageDraw.Draw(im)
    if t > 1.7:
        b = ease((t - 1.7) / 0.5)
        for k, line in enumerate(("Every afternoon · 1:30 pm",) + NEXT):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); ff = FS(42) if k == 0 else FX(40)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 62 + (14 if k else 0)) * SC), line, font=ff, fill=c)
    return im

# ---------- shots (none longer than about 3 s) ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
t_a2 = min(2.0, t_from - 0.6)
S.append(vis("a1", 0, t_a2, STREET, 1.0, 1.07, focus=(0.42, 0.5), py=0.5))
S.append(vis("a2", t_a2, t_from, AER, 1.10, 1.02, box=(0, 0, 3072, 3400), py=0.3))
S.append(vis("b1", t_from, t_farm, M % 2, 1.0, 1.07, py=0.6))
S.append(vis("b2", t_farm, t_l3, M % 2, 1.15, 1.05, box=(0, 2600, 3072, 5504), px=0.4, py=0.6))
S.append(vis("c1", t_l3, t_malls, TOWERS, 1.0, 1.08, focus=(0.75, 0.5)))
S.append(vis("c2", t_malls, t_but, STREET, 1.12, 1.03, box=(3600, 900, 6000, 4000), px=0.6, py=0.6))
S.append(frames("d1", t_but, t_out, lambda t: ring_frame(t, t_out - t_but)))
S.append(vis("e1", t_out, t_ins, AER, 1.0, 1.08, box=(0, 0, 3072, 2400), py=0.2))
S.append(vis("e2", t_ins, t_ab50, AER, 1.12, 1.02, box=(300, 2000, 2600, 4200), py=0.5))
S.append(frames("f1", t_ab50, t_nathu, map_frame))
S.append(vis("g1", t_nathu, t_cars, LANE, 1.0, 1.08, py=0.7))
S.append(vis("g2", t_cars, t_houses, LANE, 1.16, 1.04, box=(600, 2400, 2600, 5504), py=0.5))
S.append(vis("h1", t_houses, t_rented, STACK, 1.0, 1.07, box=(0, 400, 3072, 5000), py=0.4))
S.append(vis("h2", t_rented, t_send, STACK, 1.15, 1.04, box=(600, 1400, 2600, 4600), px=0.5, py=0.5))
S.append(vis("j1", t_send, mid(t_send, t_follow), TOWERS, 1.08, 1.0, focus=(0.7, 0.5)))
S.append(vis("j2", mid(t_send, t_follow), t_follow, STREET, 1.0, 1.08, focus=(0.6, 0.5)))
S.append(frames("k1", t_follow, END, follow_frame))

# ---------- overlays ----------
OV = []
def ov(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def shadow_text(dr, xy, txt, f, fill, sw=3, a=255):
    x, y = xy
    for ox, oy, al in ((0, 6, 150), (3, 4, 110), (-3, 4, 110)): dr.text((x + ox * SC, y + oy * SC), txt, font=f, fill=(0, 0, 0, int(al * a / 255)))
    dr.text((x, y), txt, font=f, fill=fill + (a,), stroke_width=sw * SC, stroke_fill=(0, 0, 0, int(220 * a / 255)))
def block_word(dr, x, y, txt, f, bg=RED, fg=WHITE, pad=14):
    bb = dr.textbbox((x, y), txt, font=f); p = pad * SC
    dr.rounded_rectangle((bb[0] - p, bb[1] - p, bb[2] + p, bb[3] + p + 4 * SC), 16 * SC, fill=bg + (255,))
    dr.text((x, y), txt, font=f, fill=fg + (255,))
def add(im, name, a, b): p = f"ov/{name}.png"; im.save(p); OV.append((p, a, b))

def tag(name, a, b):
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #10"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    ff = FB(96); line = "Gurugram's towers"; x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 128 * SC
    ff = FB(96); line = "stand on about"; x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 150 * SC
    ff = FB(124); s_ = "100 villages."; x = (W - d.textlength(s_, font=ff)) / 2; block_word(d, x, y, s_, ff, pad=16)
    add(im, "hook", 0, t_from - 0.02)
hook(); tag("tag", 0, t_from - 0.02)

LBL = []
def year(name, txt, a, b, sub=None, y=330):
    LBL.append((a, b))
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG(230 * s)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, WHITE, 3)
        if sub:
            fs = FM(36); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 290) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)

def chapter(num, words_, a, b):
    im = ov(); d = ImageDraw.Draw(im); f = FM(30); x, y = 60 * SC, 170 * SC
    s1 = f"{num} / 03"; s2 = "  " + words_.upper()
    d.rounded_rectangle((x - 14 * SC, y - 12 * SC, x + 24 * SC + d.textlength(s1 + s2, font=f) + 18 * SC, y + 48 * SC), 12 * SC, fill=(8, 14, 26, 150))
    d.rectangle((x, y + 4 * SC, x + 8 * SC, y + 36 * SC), fill=RED + (255,))
    d.text((x + 24 * SC, y), s1, font=f, fill=RED + (255,)); d.text((x + 24 * SC + d.textlength(s1, font=f), y), s2, font=f, fill=WHITE + (255,))
    add(im, f"ch{num}", a, b)

def smallcaps(name, txt, a, b, y=1580, size=22):
    im = ov(); d = ImageDraw.Draw(im); f = FM(size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2
    for ox, oy in ((0, 2), (2, 2)): d.text((x + ox * SC, y * SC + oy * SC), txt, font=f, fill=(0, 0, 0, 190))
    d.text((x, y * SC), txt, font=f, fill=(244, 238, 228, 240)); add(im, name, a, b)

def label(name, txt, a, b, y, size=44):
    LBL.append((a, b))
    im = ov(); d = ImageDraw.Draw(im); f = FX(size); x = (W - d.textlength(txt, font=f)) / 2
    block_word(d, x, y * SC, txt, f, pad=14); add(im, name, a, b)

def counter(name, a, b, n_to=40000):
    LBL.append((a, b)); n = max(1, round((b - a) * FPS / 3))
    for k in range(n):
        v = int(n_to * ease((k + 1) / max(1, n * 0.7)))
        im = ov(); d = ImageDraw.Draw(im); f = FG(230); txt = f"{v:,}"
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, 300 * SC), txt, f, WHITE, 3)
        fs = FM(36); sub = "ILLEGAL STRUCTURES"; bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = 590 * SC
        d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
        d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        t0 = a + k * 3 / FPS; t1 = b if k == n - 1 else a + (k + 1) * 3 / FPS
        add(im, f"{name}{k:02d}", t0, t1)

chapter("01", "The fields", t_from, t_but - 0.02)
chapter("02", "The line", t_but, t_ab50 - 0.02)
chapter("03", "The villages", t_nathu, t_send - 0.02)
smallcaps("i0", "Gurugram  ·  Photo: Unsplash, Richard Khuptong", 0, t_a2 - 0.02, 1560)
smallcaps("i1", "Illustration", t_a2, t_from - 0.02, 1560)
year("y60", "1960s", t_from, t_l3 - 0.02, "FARMLAND BOUGHT FROM FARMERS")
smallcaps("s1", "Illustration  ·  The Tribune, 2012 and 2019", t_from, t_l3 - 0.02, 1620)
smallcaps("s2", "Gurugram  ·  Photo: Unsplash, Ishaan Sen", t_l3, t_malls - 0.02)
smallcaps("s3", "Gurugram  ·  Photo: Unsplash, Richard Khuptong", t_malls, t_but - 0.02)
label("lline", "THE OLD VILLAGE BOUNDARY", t_line, t_out - 0.02, 330, 54)
smallcaps("s4", "Illustration  ·  Line drawn about a century ago: The Tribune, 2012", t_but, t_out - 0.02, 1620)
label("lout", "OUTSIDE THE LINE: SOLD", t_out, t_ins - 0.02, 330, 58)
label("lin", "INSIDE THE LINE: STAYED", t_ins, t_ab50 - 0.02, 330, 58)
smallcaps("s5", "Illustration  ·  The Tribune, 2012 and 2019", t_out, t_ab50 - 0.02, 1620)
label("lcar", "TOO NARROW FOR CARS", t_cars, t_houses - 0.02, 330, 58)
smallcaps("s6", "Illustration  ·  Nathupur lanes: The Tribune, 2019", t_nathu, t_houses - 0.02, 1620)
label("lroom", "BUILT UP FOR TENANTS", t_rented, t_send - 0.02, 330, 58)
smallcaps("s7", "Illustration  ·  The Tribune, 2019; Millennium Post, 2016", t_houses, t_send - 0.02, 1620)
smallcaps("s9", "Gurugram  ·  Photo: Unsplash, Ishaan Sen", t_send, mid(t_send, t_follow) - 0.02, 1640)
smallcaps("s10", "Gurugram  ·  Photo: Unsplash, Richard Khuptong", mid(t_send, t_follow), t_follow - 0.02, 1640)

# captions: one system (D115). Light white, spoken words full, unspoken dimmed, one red box on the key word.
CF0 = FS(72); CFS = FX(84)
def band(yc, h, al):
    g = Image.new("L", (1, 256)); g.putdata([int(al * math.sin(math.pi * v / 255)) for v in range(256)])
    im = ov(); mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(h * SC))), (0, int((yc - h / 2) * SC)))
    im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk); return im
BAND = band(1240, 420, 120); BANDS = band(1060, 480, 130)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!,:" and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return t < t_hookend - 0.05 or t >= t_follow - 0.05
KEY = {"farmland", "towers", "boundary", "century", "sold", "stayed", "50", "nathupur", "cars", "upward", "glass"}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0] for w in ph]
    keyi = next((j for j, t_ in enumerate(toks) if norm(t_).strip(":") in KEY), None)
    busy = [(t_ab50, t_nathu)] + LBL
    if any(x < t_end and y > ph[0][1] for x, y in busy): keyi = None
    send = ph[0][1] >= t_send - 0.05
    for ti in range(len(ph)):
        a = ph[ti][1]; b = ph[ti + 1][1] if ti + 1 < len(ph) else t_end
        im = BAND.copy() if not send else BANDS.copy(); d = ImageDraw.Draw(im); lines, c2 = [], []
        CF = CFS if send else CF0
        for t_ in toks:
            if c2 and d.textlength(" ".join(c2 + [t_]), font=CF) > 900 * SC: lines.append(c2); c2 = []
            c2.append(t_)
        lines.append(c2); lh = (104 if send else 92) * SC; yc = 1060 if send else 1240
        y = yc * SC - lh * len(lines) / 2; idx = 0
        for ln in lines:
            x = (W - d.textlength(" ".join(ln), font=CF)) / 2
            for t_ in ln:
                spoken = idx <= ti
                if idx == keyi and spoken: block_word(d, x, y, t_, CF, pad=10)
                else: shadow_text(d, (x, y), t_, CF, WHITE, 2, 255 if spoken else 205)
                x += d.textlength(t_ + " ", font=CF); idx += 1
            y += lh
        add(im, f"c{pi:03d}_{ti}", a, b)

print("anchors", {k: round(v, 2) for k, v in A.items()})
if os.environ.get("ANCHORS"): raise SystemExit
if os.environ.get("STILLS"):
    # composite stills at given times for QA (no video build)
    for ts in [float(x) for x in os.environ["STILLS"].split(",")]:
        sh = next(s for s in S if s[1] <= ts < s[2])
        run(f"ffmpeg -y -loglevel error -ss {ts - sh[1]:.3f} -i seg/{sh[0]}.mp4 -frames:v 1 gfx/_st.png")
        im = Image.open("gfx/_st.png").convert("RGBA")
        for p, x, y in OV:
            if x <= ts < y: o = Image.open(p); im.alpha_composite(o)
        im.convert("RGB").save(f"st_{ts:05.2f}.jpg", quality=88)
    raise SystemExit
# ---------- assemble ----------
parts = []
for name, a, b in S:
    mine = [(p, max(x, a) - a, min(y, b) - a) for p, x, y in OV if x < b and y > a]
    if not mine: parts.append(f"seg/{name}.mp4"); continue
    ins = " ".join(f"-i {p}" for p, _, _ in mine); ch, last = [], "[0:v]"
    for i, (p, x, y) in enumerate(mine, 1):
        ch.append(f"{last}[{i}:v]overlay=0:0:enable='between(t,{x:.3f},{y - 0.001:.3f})'[v{i}]"); last = f"[v{i}]"
    open(f"ov/f_{name}.txt", "w").write(";".join(ch))
    run(f"ffmpeg -y -loglevel error -i seg/{name}.mp4 {ins} -filter_complex_script ov/f_{name}.txt -map \"{last}\" {ENC} seg/{name}_o.mp4")
    parts.append(f"seg/{name}_o.mp4")
open("seg/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
run("cd seg && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy ../video.mp4")
run(f"ffmpeg -y -loglevel error -i vo.wav -i music.mp3 -filter_complex "
    f"\"[0:a]apad=whole_dur={END},asplit=2[vo][vk];[1:a]aloop=loop=-1:size=2e9,atrim=0:{END},volume=0.16,afade=t=out:st={END - 1.6}:d=1.6[m];"
    f"[m][vk]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[md];"
    f"[vo][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]\" -map [a] -ar 48000 -c:a aac -b:a 192k mix.m4a")
run("ffmpeg -y -loglevel error -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest reel-master.mp4")
print("done", END, [(s[0], round(s[2] - s[1], 2)) for s in S])
