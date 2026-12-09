"""India's Hidden Maps #8 (9 Dec 2026 midday): Kolkata's biggest park was cleared for cannons (the Maidan).
Look D Archive Sepia graphics with series red #FF4B3E as the one accent per frame, D115 caption system. Voice Tara.
Built from drafts/2026-12-07-hidden-maps-7/build.py, whose header was: India's Hidden Maps #7 (7 Dec 2026 midday): a 190-year-old royal capital lies under this lake (Old Tehri).
Faceless, look B Emerald Doc (deep green-black graphics, white, natural daylight) with the series red #FF4B3E as the ONE
accent per frame (D115: one caption system, light white captions with one red box on the key word, chapter label top
left "01 / 04 THE CAPITAL", source line in small caps). Voice Jessa. Built from drafts/2026-12-06-hidden-maps-6/build.py.
Run: SC=2 python3 build.py"""
import os, json, subprocess, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK = (255, 75, 62), (255, 255, 255), (10, 26, 22)
EMB, EML, RIV = (30, 24, 20), (76, 62, 50), (150, 192, 205)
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
M = R + "library/media/2026-12-09-midday-%s-4k.jpg"
STK = R + "library/stock/d1209md-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…").replace("...", "")
NUM = [(("seventeen", "fifty-seven"), "1757")]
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

# ---------- anchors (after the 1773 line was cut from the voice) ----------
t_in = wt("in"); t_hookend = t_in; t_battle = wt("battle"); t_year = wt("a", t_battle + 0.3); t_began = wt("began")
t_beside = wt("beside"); t_but = wt("but"); t_gob = wt("gobindapur"); t_its = wt("its", t_gob); t_flat = wt("flattened")
t_why = wt("why"); t_so = wt("so", t_why); t_nobody = wt("nobody"); t_and1 = wt("and", t_nobody); t_became = wt("became", t_and1)
t_today = wt("today"); t_lungs = wt("lungs"); t_and2 = wt("and", t_lungs); t_still = wt("still", t_and2)
t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(i=t_in, year=t_year, beside=t_beside, but=t_but, gob=t_gob, its=t_its, why=t_why, so=t_so, nobody=t_nobody, and1=t_and1, became=t_became, today=t_today, lungs=t_lungs, and2=t_and2, send=t_send, follow=t_follow, END=END)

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
H1 = bright(M % 1, "gfx/h1.jpg")
H1B = bright(M % 1, "gfx/h1b.jpg", 1.14, 1.16)
POND = bright(STK % "vmpond", "gfx/pond.jpg", 1.1, 1.04)
FLOW = bright(STK % "vmflowers", "gfx/flow.jpg", 1.08, 1.03)
DOME = bright(STK % "vmblue", "gfx/dome.jpg", 1.08, 1.03)

# ---------- sepia base for graphics (look D) ----------
_g = np.random.default_rng(9).normal(0, 4, (H // 4, W // 4)); _yy, _xx = np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.45 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
BASE = Image.fromarray(np.stack([(58 * _v + _g), (46 * _v + _g), (36 * _v + _g)], -1).clip(0, 255).astype("uint8")).resize((W, H), Image.BICUBIC)
PAPER = (236, 226, 206)

def smallcaps_on(d, txt, y, size=24, fill=PAPER):
    f = FM(size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2; d.text((x, y * SC), txt, font=f, fill=fill)

def bez(p0, p1, p2, p3, n=80):
    return [((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0],
             (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1]) for t in [i / n for i in range(n + 1)]]
def poly(d, pts, frac, w, col):
    k = max(2, int(len(pts) * frac)); d.line([(x * SC, y * SC) for x, y in pts[:k]], fill=col, width=int(w * SC), joint="curve")
RIVER = bez((230, 300), (120, 700), (300, 1100), (170, 1620))
FORT = (330, 960)
def star(cx, cy, r1, r2, n=5, rot=-math.pi / 2):
    pts = []
    for k in range(n * 2):
        r = r1 if k % 2 == 0 else r2; a = rot + k * math.pi / n; pts.append(((cx + r * math.cos(a)) * SC, (cy + r * math.sin(a)) * SC))
    return pts
HR = random.Random(11); HUTS = []
while len(HUTS) < 70:
    x, y = HR.uniform(400, 960), HR.uniform(560, 1400)
    if math.hypot(x - FORT[0], y - FORT[1]) > 120: HUTS.append((x, y, HR.random()))
def map_frame(t, phase):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    for gx in range(0, 1081, 90): d.line((gx * SC, 0, gx * SC, H), fill=EML, width=SC)
    for gy in range(0, 1921, 90): d.line((0, gy * SC, W, gy * SC), fill=EML, width=SC)
    poly(d, RIVER, ease(t / 0.6) if phase == 0 else 1, 70, RIV)
    if phase == 0 or True:
        f = FM(26); d.text((40 * SC, 1230 * SC), "HOOGHLY", font=f, fill=PAPER)
    clear = 0 if phase == 0 else ease((t - 0.5) / 1.6)
    if clear > 0:   # cleared ground: the future Maidan
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(o); R_ = 700 * clear
        od.ellipse(((FORT[0] - R_) * SC, (FORT[1] - R_) * SC, (FORT[0] + R_) * SC, (FORT[1] + R_) * SC), fill=(118, 160, 92, 120))
        im = Image.alpha_composite(im.convert("RGBA"), o).convert("RGB"); d = ImageDraw.Draw(im)
        poly(d, RIVER, 1, 70, RIV)
    # huts of Gobindapur
    na = len(HUTS) if phase == 1 else int(len(HUTS) * ease((t - 0.3) / 0.9))
    for k, (x, y, r) in enumerate(HUTS[:na]):
        gone = phase == 1 and math.hypot(x - FORT[0], y - FORT[1]) < 700 * clear
        if gone:
            s = 10; d.line(((x - s) * SC, (y - s) * SC, (x + s) * SC, (y + s) * SC), fill=RED, width=4 * SC); d.line(((x - s) * SC, (y + s) * SC, (x + s) * SC, (y - s) * SC), fill=RED, width=4 * SC)
        else:
            d.polygon([((x - 14) * SC, y * SC), (x * SC, (y - 14) * SC), ((x + 14) * SC, y * SC)], fill=(196, 160, 110)); d.rectangle(((x - 11) * SC, y * SC, (x + 11) * SC, (y + 14) * SC), fill=(170, 136, 96))
    # range rings and rays
    if phase == 1:
        for k in range(3):
            rr = 700 * ease((t - 0.2 - k * 0.35) / 1.4) * (k + 1) / 3
            if rr > 5: d.ellipse(((FORT[0] - rr) * SC, (FORT[1] - rr) * SC, (FORT[0] + rr) * SC, (FORT[1] + rr) * SC), outline=RED, width=4 * SC)
        ry = ease((t - 0.1) / 1.0)
        for ang in (-50, -25, 0, 25, 50):
            a_ = math.radians(ang); L = 680 * ry
            d.line((FORT[0] * SC, FORT[1] * SC, (FORT[0] + L * math.cos(a_)) * SC, (FORT[1] + L * math.sin(a_)) * SC), fill=(255, 120, 100), width=3 * SC)
    d.polygon(star(*FORT, 78, 44), fill=PAPER, outline=INK)
    f = FX(40); d.text(((FORT[0] - 60) * SC, (FORT[1] + 96) * SC), "FORT WILLIAM", font=f, fill=WHITE)
    if phase == 0 and t > 0.35:
        bf = FX(60); tx = "GOBINDAPUR"; tw = d.textlength(tx, font=bf); x = (W - tw) / 2; y = 380 * SC
        d.rounded_rectangle((x - 22 * SC, y - 14 * SC, x + tw + 22 * SC, y + 82 * SC), 14 * SC, fill=RED); d.text((x, y), tx, font=bf, fill=WHITE)
    if phase == 1 and t > 0.9:
        bf = FX(56); tx = "CLEAR LINE OF FIRE"; tw = d.textlength(tx, font=bf); x = (W - tw) / 2; y = 380 * SC
        d.rounded_rectangle((x - 22 * SC, y - 14 * SC, x + tw + 22 * SC, y + 78 * SC), 14 * SC, fill=RED); d.text((x, y), tx, font=bf, fill=WHITE)
    smallcaps_on(d, "CALCUTTA, 1758  ·  SCHEMATIC, NOT TO SCALE", 1560, 22)
    return im
# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(H1, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (20, 14, 10)), 0.6)
NEXT = ("Next: India's glass towers", "stand on old wheat fields")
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
def split(name, a, b, fn_list):
    n = len(fn_list); out = []
    for k, f in enumerate(fn_list): out.append(f(f"{name}{k}", a + (b - a) * k / n, a + (b - a) * (k + 1) / n))
    return out
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_in, H1B, 1.0, 1.10, py=0.6))
S.append(vis("b1", t_in, mid(t_in, t_year), M % 2, 1.0, 1.09, py=0.5))
S.append(vis("b2", mid(t_in, t_year), t_year, M % 2, 1.15, 1.05, box=(200, 2800, 2600, 5300), px=0.3))
S.append(vis("c1", t_year, t_beside, M % 3, 1.0, 1.08, box=(0, 400, 3072, 5300)))
S.append(vis("c2", t_beside, t_but, M % 3, 1.14, 1.03, box=(500, 1400, 2600, 4400), px=0.4))
S.append(vis("d1", t_but, t_gob, M % 4, 1.0, 1.08, box=(0, 600, 3072, 5300)))
S.append(frames("d2", t_gob, t_its, lambda t: map_frame(t, 0)))
S.append(vis("e1", t_its, t_why, M % 5, 1.0, 1.09, box=(0, 600, 3072, 5300), py=0.6))
S.append(vis("e2", t_why, t_so, M % 6, 1.0, 1.08))
S.append(frames("f1", t_so, t_nobody, lambda t: map_frame(t, 1)))
S.append(vis("f2", t_nobody, t_and1, M % 6, 1.12, 1.02, box=(600, 1200, 3072, 4600), px=0.7))
S.append(vis("g1", t_and1, t_became, H1, 1.12, 1.0, box=(0, 0, 3072, 3600), py=0.3))
S.append(vis("g2", t_became, t_today, POND, 1.0, 1.08))
S.append(vis("h1", t_today, t_lungs, FLOW, 1.0, 1.07, py=0.3))
S.append(vis("h2", t_lungs, t_and2, DOME, 1.06, 1.0))
S.append(vis("i1", t_and2, t_still, M % 3, 1.0, 1.08, box=(0, 1800, 3072, 5504), py=0.7))
S.append(vis("i2", t_still, t_send, M % 3, 1.12, 1.02, box=(900, 1500, 2700, 4600)))
S.append(vis("j1", t_send, mid(t_send, t_follow), POND, 1.1, 1.0, px=0.3))
S.append(vis("j2", mid(t_send, t_follow), t_follow, H1, 1.0, 1.08, py=0.7))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #8"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(105 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (14, 10, 8, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 320 * SC
    for line in ("Kolkata's biggest park", "was cleared"):
        ff = FB(84); x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 104 * SC
    y += 26 * SC; ff = FB(132); s = "for cannons."; x = (W - d.textlength(s, font=ff)) / 2; block_word(d, x, y, s, ff, pad=16)
    add(im, "hook", 0, t_in - 0.02)
hook(); tag("tag", 0, t_in - 0.02)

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
    d.rounded_rectangle((x - 14 * SC, y - 12 * SC, x + 24 * SC + d.textlength(s1 + s2, font=f) + 18 * SC, y + 48 * SC), 12 * SC, fill=(14, 10, 8, 150))
    d.rectangle((x, y + 4 * SC, x + 8 * SC, y + 36 * SC), fill=RED + (255,))
    d.text((x + 24 * SC, y), s1, font=f, fill=RED + (255,)); d.text((x + 24 * SC + d.textlength(s1, font=f), y), s2, font=f, fill=WHITE + (255,))
    add(im, f"ch{num}", a, b)

def smallcaps(name, txt, a, b, y=1580, size=22):
    im = ov(); d = ImageDraw.Draw(im); f = FM(size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2
    for ox, oy in ((0, 2), (2, 2)): d.text((x + ox * SC, y * SC + oy * SC), txt, font=f, fill=(0, 0, 0, 190))
    d.text((x, y * SC), txt, font=f, fill=(244, 238, 228, 240)); add(im, name, a, b)

LBL = []
def label(name, txt, a, b, y, size=44):
    LBL.append((a, b))
    im = ov(); d = ImageDraw.Draw(im); f = FX(size); x = (W - d.textlength(txt, font=f)) / 2
    block_word(d, x, y * SC, txt, f, pad=14); add(im, name, a, b)

chapter("01", "The fort", t_in, t_but - 0.02)
chapter("02", "The village", t_but, t_and1 - 0.02)
chapter("03", "Today", t_and1, t_send - 0.02)
smallcaps("i0", "Illustration", 0, t_in - 0.02, 1560)
year("y1757", "1757", t_in - 0.03, t_year - 0.02, "BATTLE OF PLASSEY")
smallcaps("s1", "Reconstruction  ·  Britannica  ·  Wikipedia", t_in, t_year - 0.02)
year("y1758", "1758", t_year - 0.03, t_beside - 0.02, "A NEW FORT BEGINS")
label("lfw", "FORT WILLIAM", t_beside + 0.2, t_but - 0.02, 330, 60)
smallcaps("s2", "Reconstruction  ·  Wikipedia  ·  Puronokolkata", t_year, t_but - 0.02)
smallcaps("s3", "Reconstruction", t_but, t_gob - 0.02)
label("lflat", "FLATTENED", t_flat, t_why - 0.02, 330, 64)
smallcaps("s4", "Reconstruction  ·  Lonely Planet  ·  Britannica", t_its, t_why - 0.02)
smallcaps("s5", "Illustration", t_why, t_so - 0.02)
smallcaps("s5b", "Lonely Planet  ·  Puronokolkata  ·  ESPNcricinfo", t_so, t_nobody - 0.02, 1600)
smallcaps("s6", "Illustration", t_nobody, t_became - 0.02)
label("lmd", "THE MAIDAN", t_became + 0.15, t_today - 0.02, 330, 64)
smallcaps("s7", "Victoria Memorial on the Maidan  ·  Photo: Unsplash, Barun Ghosh", t_became, t_today - 0.02)
smallcaps("s8", "Kolkata  ·  Photo: Unsplash, Shuvam Mitra", t_today, t_lungs - 0.02)
label("llung", "\"THE LUNGS OF KOLKATA\"", t_lungs, t_and2 - 0.02, 330, 50)
smallcaps("s9", "Photo: Unsplash, Srinivas Sahu  ·  Wikipedia  ·  ESPNcricinfo", t_lungs, t_and2 - 0.02)
label("larmy", "ARMY: EASTERN COMMAND HQ", t_still, t_send - 0.02, 330, 48)
smallcaps("s10", "Reconstruction  ·  Wikipedia  ·  ESPNcricinfo", t_and2, t_send - 0.02)
smallcaps("s11", "Victoria Memorial, Kolkata  ·  Photo: Unsplash, Barun Ghosh", t_send, mid(t_send, t_follow) - 0.02, 1640)
smallcaps("s12", "Illustration", mid(t_send, t_follow), t_follow - 0.02, 1640)

# captions: one system (D115). Light white, spoken words full, unspoken dimmed, one red box on the key word.
CF0 = FS(72); CFS = FX(84)
def band(yc, h, al):
    g = Image.new("L", (1, 256)); g.putdata([int(al * math.sin(math.pi * v / 255)) for v in range(256)])
    im = ov(); mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(h * SC))), (0, int((yc - h / 2) * SC)))
    im.paste(Image.new("RGBA", (W, H), (14, 10, 8, 255)), (0, 0), mk); return im
BAND = band(1240, 420, 120); BANDS = band(1060, 480, 130)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!,:" and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return t < t_hookend - 0.05 or t >= t_follow - 0.05
KEY = {"cannons", "1757", "plassey", "fort", "village", "gobindapur", "flattened", "fire", "unseen", "maidan", "lungs", "army", "send"}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0] for w in ph]
    keyi = next((j for j, t_ in enumerate(toks) if norm(t_).strip(":") in KEY), None)
    busy = [(t_gob, t_its), (t_so, t_nobody)] + LBL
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
