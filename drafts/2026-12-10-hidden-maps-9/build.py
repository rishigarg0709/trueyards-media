"""India's Hidden Maps #9 (10 Dec 2026 midday): Around this city, about 40,000 buildings broke one law.
Chandigarh's Periphery Control Act 1952: a belt about 16 km wide where building was banned; Mohali and Panchkula grew in it.
Look E Blueprint graphics (ink blue, white line work, cyan) with series red #FF4B3E as the ONE accent per frame,
D115 caption system (light white captions, one red box on the key word, chapter label top left, small caps sources).
Voice Jessa. Built from drafts/2026-12-09-hidden-maps-8/build.py.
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
M = R + "library/media/2026-12-10-midday-%s-4k.jpg"
STK = R + "library/stock/ty1210-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…").replace("...", "")
NUM = [(("nineteen", "fifty-two"), "1952"), (("nineteen", "fifty", "two"), "1952"), (("two", "thousand", "four"), "2004"),
       (("forty", "thousand"), "40,000"), (("sixteen",), "16")]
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

def wt(word, after=0.0, end=False):
    for w in WORDS:
        if w[1] >= after - 0.01 and norm(w[0]).startswith(word.lower()): return w[2] if end else w[1]
    raise SystemExit("word not found " + word)

# ---------- anchors ----------
t_city = wt("the"); t_hookend = t_city; t_law = wt("law", t_city); t_punjab = wt("punjab"); t_wide = wt("wide", t_punjab)
t_inside = wt("inside"); t_dig = wt("dig", t_inside); t_without = wt("without", t_dig); t_break = wt("break")
t_jail = wt("jail"); t_belt2 = wt("the", t_jail + 0.3); t_wall = wt("a", wt("land", t_belt2)); t_but = wt("but", t_wall)
t_mohali = wt("mohali"); t_by = wt("by", t_mohali); t_rough = wt("rough"); t_about = wt("about", t_rough)
t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(city=t_city, law=t_law, punjab=t_punjab, wide=t_wide, inside=t_inside, dig=t_dig, without=t_without, brk=t_break, jail=t_jail,
         belt2=t_belt2, wall=t_wall, but=t_but, mohali=t_mohali, by=t_by, rough=t_rough, about=t_about, send=t_send, follow=t_follow, END=END)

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
CAP = bright(STK % "chandigarh-capitol", "gfx/cap.jpg", 1.08, 1.06)
HAND = bright(STK % "chandigarh-openhand", "gfx/hand.jpg", 1.06, 1.04)
# the generated renders: the model board sits in the middle of a white studio; crop to the board
B1 = (0, 1150, 3072, 4250); B2 = (0, 1150, 3072, 4250); B3 = (0, 800, 3072, 3900)

# ---------- blueprint base (look E) ----------
_g = np.random.default_rng(10).normal(0, 3, (H // 4, W // 4)); _yy, _xx = np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.42 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
BASE = Image.fromarray(np.stack([(16 * _v + _g), (36 * _v + _g), (70 * _v + _g)], -1).clip(0, 255).astype("uint8")).resize((W, H), Image.BICUBIC)
PAPER = (226, 238, 250)

def smallcaps_on(d, txt, y, size=24, fill=PAPER):
    f = FM(size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2; d.text((x, y * SC), txt, font=f, fill=fill)

CX, CYY = 540, 790          # city centre
CITY = (150, 210)           # half width / height of the planned city (rotated grid look)
RING = 400                  # belt radius (schematic)
TR = random.Random(5)
def blobs(cx, cy, rx, ry, n, seed):
    rr = random.Random(seed); out = []
    while len(out) < n:
        x, y = rr.uniform(-1, 1), rr.uniform(-1, 1)
        if x * x + y * y < 1: out.append((cx + x * rx, cy + y * ry, rr.random()))
    return out
MOH = blobs(300, 1010, 120, 110, 140, 1); PAN = blobs(820, 900, 110, 130, 120, 2)
DOTS = [(CX + math.cos(a) * r, CYY + math.sin(a) * r * 1.05, TR.random()) for a, r in
        ((TR.uniform(0, 2 * math.pi), TR.uniform(CITY[0] + 70, RING - 20)) for _ in range(260))]
def map_frame(t, phase):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    for gx in range(0, 1081, 60): d.line((gx * SC, 0, gx * SC, H), fill=BLL, width=1 if gx % 180 else SC)
    for gy in range(0, 1921, 60): d.line((0, gy * SC, W, gy * SC), fill=BLL, width=1 if gy % 180 else SC)
    # belt fill
    fa = ease((t - 0.2) / 0.8) if phase == 0 else 1
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(o)
    od.ellipse(((CX - RING) * SC, (CYY - RING * 1.05) * SC, (CX + RING) * SC, (CYY + RING * 1.05) * SC), fill=(70, 170, 110, int(90 * fa)))
    im = Image.alpha_composite(im.convert("RGBA"), o).convert("RGB"); d = ImageDraw.Draw(im)
    # ring draws on
    arc = 360 * (ease(t / 0.9) if phase == 0 else 1)
    d.arc(((CX - RING) * SC, (CYY - RING * 1.05) * SC, (CX + RING) * SC, (CYY + RING * 1.05) * SC), -90, -90 + arc, fill=CY, width=6 * SC)
    # planned city: sector grid
    x0, y0, x1, y1 = CX - CITY[0], CYY - CITY[1], CX + CITY[0], CYY + CITY[1]
    d.rectangle((x0 * SC, y0 * SC, x1 * SC, y1 * SC), fill=(24, 52, 92), outline=WHITE, width=3 * SC)
    for k in range(1, 6): d.line(((x0 + k * (x1 - x0) / 6) * SC, y0 * SC, (x0 + k * (x1 - x0) / 6) * SC, y1 * SC), fill=(150, 180, 215), width=2 * SC)
    for k in range(1, 8): d.line((x0 * SC, (y0 + k * (y1 - y0) / 8) * SC, x1 * SC, (y0 + k * (y1 - y0) / 8) * SC), fill=(150, 180, 215), width=2 * SC)
    f = FX(40); tx = "CHANDIGARH"; d.text(((CX - d.textlength(tx, font=f) / SC / 2) * SC, (y0 - 58) * SC), tx, font=f, fill=WHITE)
    if phase == 0:
        dm = ease((t - 0.8) / 0.6)
        if dm > 0:   # dimension line from city edge to ring edge
            xa, xb = x1, x1 + (CX + RING - x1) * dm; yy = CYY + 30
            d.line((xa * SC, yy * SC, xb * SC, yy * SC), fill=RED, width=6 * SC)
            for xx in (xa, xb): d.line((xx * SC, (yy - 22) * SC, xx * SC, (yy + 22) * SC), fill=RED, width=6 * SC)
        if t > 1.2:
            bf = FX(60); tx = "16 KM BELT"; tw = d.textlength(tx, font=bf); x = (W - tw) / 2; y = 260 * SC
            d.rounded_rectangle((x - 22 * SC, y - 14 * SC, x + tw + 22 * SC, y + 82 * SC), 14 * SC, fill=RED); d.text((x, y), tx, font=bf, fill=WHITE)
    else:
        g = ease(t / 1.6)
        for pts, nm, lx, ly in ((MOH, "MOHALI", 70, 1080), (PAN, "PANCHKULA", 760, 1060)):
            for k, (x, y, r) in enumerate(pts[:int(len(pts) * g)]):
                s = 7 + 5 * r; d.rectangle(((x - s) * SC, (y - s) * SC, (x + s) * SC, (y + s) * SC), fill=(236, 226, 206), outline=(90, 80, 70))
            if g > 0.5: d.text((lx * SC, ly * SC), nm, font=FX(40), fill=WHITE, stroke_width=3 * SC, stroke_fill=INK)
        for k, (x, y, r) in enumerate(DOTS[:int(len(DOTS) * ease((t - 0.6) / 1.6))]):
            d.rectangle(((x - 4) * SC, (y - 4) * SC, (x + 4) * SC, (y + 4) * SC), fill=(236, 226, 206))
        if t > 0.5:
            bf = FX(56); tx = "BUILT INSIDE THE BELT"; tw = d.textlength(tx, font=bf); x = (W - tw) / 2; y = 260 * SC
            d.rounded_rectangle((x - 22 * SC, y - 14 * SC, x + tw + 22 * SC, y + 78 * SC), 14 * SC, fill=RED); d.text((x, y), tx, font=bf, fill=WHITE)
    smallcaps_on(d, "PERIPHERY, 1952  ·  SCHEMATIC, NOT TO SCALE", 1540, 22)
    return im

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(CAP, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: Gurugram's Cyber City", "was a village")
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
S.append(vis("a1", 0, t_city, CAP, 1.0, 1.08, py=0.45))
S.append(vis("b1", t_city, t_law, HAND, 1.0, 1.08, py=0.4))
S.append(vis("b2", t_law, t_punjab, CAP, 1.18, 1.06, box=(0, 600, 2400, 3000), px=0.7))
S.append(frames("c1", t_punjab, t_inside, lambda t: map_frame(t, 0)))
S.append(vis("d1", t_inside, t_dig, M % 3, 1.0, 1.08, box=B3, py=0.5))
S.append(vis("d1b", t_dig, t_without, M % 3, 1.12, 1.02, box=(700, 1300, 3072, 3900), px=0.8))
S.append(vis("d2", t_without, t_break, M % 3, 1.15, 1.04, box=(0, 1500, 2400, 3900), px=0.3))
S.append(vis("e1", t_break, t_jail, M % 3, 1.05, 1.18, box=(400, 1500, 2600, 3900), px=0.5, py=0.6))
S.append(vis("e1b", t_jail, t_belt2, M % 3, 1.18, 1.08, box=(800, 1900, 3000, 3700), px=0.5, py=0.5))
S.append(vis("f1", t_belt2, t_wall, M % 1, 1.14, 1.04, box=(0, 2200, 2200, 4250), px=0.2))
S.append(vis("f2", t_wall, t_but, M % 1, 1.0, 1.07, box=B1))
S.append(frames("g1", t_but, t_by, lambda t: map_frame(t, 1)))
S.append(vis("h1", t_by, t_about, M % 2, 1.0, 1.08, box=B2))
S.append(vis("h2", t_about, t_send, M % 2, 1.16, 1.05, box=(900, 1300, 3072, 3900), px=0.6))
S.append(vis("j1", t_send, mid(t_send, t_follow), HAND, 1.08, 1.0, box=(0, 400, 2400, 3600)))
S.append(vis("j2", mid(t_send, t_follow), t_follow, CAP, 1.0, 1.08, py=0.6))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #9"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 320 * SC
    ff = FB(80); line = "Around this city,"; x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 112 * SC
    ff = FB(118); line = "40,000 buildings"; x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 160 * SC
    ff = FB(118); s = "broke one law."; x = (W - d.textlength(s, font=ff)) / 2; block_word(d, x, y, s, ff, pad=16)
    add(im, "hook", 0, t_city - 0.02)
hook(); tag("tag", 0, t_city - 0.02)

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

chapter("01", "The law", t_city, t_but - 0.02)
chapter("02", "The belt", t_but, t_by - 0.02)
chapter("03", "The count", t_by, t_send - 0.02)
smallcaps("i0", "Palace of Assembly, Chandigarh  ·  Photo: Unsplash, Ankit Pai N", 0, t_city - 0.02, 1560)
smallcaps("s1", "Open Hand Monument  ·  Photo: Unsplash, Ankit Pai N", t_city, t_law - 0.02)
year("y1952", "1952", t_law, t_punjab - 0.02, "PERIPHERY CONTROL ACT")
smallcaps("s2", "Punjab New Capital (Periphery) Control Act, 1952  ·  India Code", t_law, t_punjab - 0.02, 1620)
smallcaps("s3", "Act s. 1(2): ten miles  ·  The Tribune, 2004", t_wide, t_inside - 0.02, 1600)
label("lperm", "WRITTEN PERMISSION ONLY", t_without, t_break - 0.02, 330, 54)
smallcaps("s4", "Illustration  ·  Act s. 5", t_inside, t_break - 0.02)
label("ljail", "UP TO 2 YEARS IN JAIL", t_jail, t_belt2 - 0.02, 330, 60)
smallcaps("s5", "Illustration  ·  Act s. 12(1)", t_break, t_belt2 - 0.02)
label("lgreen", "FARMS AND GREEN LAND", t_belt2 + 0.3, t_wall - 0.02, 330, 54)
smallcaps("s6", "Illustration  ·  The Tribune, 2004", t_belt2, t_but - 0.02)
smallcaps("s7", "The Tribune, 2004  ·  Prosperiti", t_but + 1.0, t_by - 0.02, 1620)
year("y2004", "2004", t_by, t_about - 0.02)
counter("cnt", t_about, t_send - 0.02)
smallcaps("s8", "Illustration  ·  Rough surveys, The Tribune, 2004", t_by, t_send - 0.02)
smallcaps("s9", "Open Hand Monument  ·  Photo: Unsplash, Ankit Pai N", t_send, mid(t_send, t_follow) - 0.02, 1640)
smallcaps("s10", "Palace of Assembly  ·  Photo: Unsplash, Ankit Pai N", mid(t_send, t_follow), t_follow - 0.02, 1640)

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
KEY = {"chandigarh", "1952", "belt", "permission", "jail", "farms", "wall", "mohali", "panchkula", "40,000", "illegal", "tricity"}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0] for w in ph]
    keyi = next((j for j, t_ in enumerate(toks) if norm(t_).strip(":") in KEY), None)
    busy = [(t_punjab + 1.2, t_inside), (t_but + 0.5, t_by)] + LBL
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
