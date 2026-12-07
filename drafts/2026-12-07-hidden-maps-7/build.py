"""India's Hidden Maps #7 (7 Dec 2026 midday): a 190-year-old royal capital lies under this lake (Old Tehri).
Faceless, look B Emerald Doc (deep green-black graphics, white, natural daylight) with the series red #FF4B3E as the ONE
accent per frame (D115: one caption system, light white captions with one red box on the key word, chapter label top
left "01 / 04 THE CAPITAL", source line in small caps). Voice Jessa. Built from drafts/2026-12-06-hidden-maps-6/build.py.
Run: SC=2 python3 build.py"""
import os, json, subprocess, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK = (255, 75, 62), (255, 255, 255), (10, 26, 22)
EMB, EML, RIV = (10, 28, 24), (22, 52, 45), (176, 222, 214)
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
M = R + "library/media/2026-12-07-midday-%s-4k.jpg"
STK = R + "library/stock/d1207md-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…").replace("...", "")
NUM = [(("a", "hundred", "and", "ninety", "year", "old"), "A 190-year-old"), (("hundred", "and", "ninety", "year", "old"), "190-year-old"),
       (("eighteen", "fifteen"), "1815"), (("two", "hundred", "and", "sixty", "metre"), "260-metre"),
       (("two", "thousand", "five"), "2005"), (("a", "hundred", "and", "twenty-five"), "125"), (("thirty-three",), "33")]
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
t_lies = wt("lies"); t_1815 = wt("in", t_lies + 0.5); t_garh = wt("garhwal"); t_where = wt("where", t_garh)
t_then = wt("then"); t_260 = wt("260"); t_right = wt("right", t_260); t_oct = wt("in", t_right + 0.2)
t_tunnel = wt("tunnel"); t_water = wt("the", t_tunnel + 0.3); t_went = wt("went", t_water)
t_shops = wt("shops"); t_homes = wt("homes"); t_streets = wt("streets"); t_all = wt("all", t_streets)
t_around = wt("around"); t_125 = wt("125"); t_33 = wt("33"); t_fam = wt("families"); t_new = wt("new", t_fam + 1.5)
t_today = wt("today"); t_rabove = wt("right", t_today); t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7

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
# midday-1 has a second stitched lake below y about 3330 of the 4K file: every crop stays above it
HA = (380, 0, 2250, 3324)            # hero: lake, boat and the drowned town (frame 0)
HB = (1150, 1500, 2650, 3315)        # close on the clock tower and roofs under the water (wider than tall, fit crops)
HC = (500, 300, 2300, 3200)          # boat path over the old streets (loop back)
H1 = bright(M % 1, "gfx/h1.jpg")
LAKE = bright(STK % "tehrilake", "gfx/lake.jpg", 1.1, 1.04)
HILLS = bright(STK % "tehrihills", "gfx/hills.jpg", 1.1, 1.05)

# ---------- emerald paper base for graphics ----------
_g = np.random.default_rng(7).normal(0, 4, (H // 4, W // 4)); _yy, _xx = np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.45 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
BASE = Image.fromarray(np.stack([(26 * _v + _g), (60 * _v + _g), (52 * _v + _g)], -1).clip(0, 255).astype("uint8")).resize((W, H), Image.BICUBIC)

def smallcaps_on(d, txt, y, size=24, fill=(225, 238, 232)):
    f = FM(size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2; d.text((x, y * SC), txt, font=f, fill=fill)

# map: Bhagirathi and Bhilangana draw on and meet, pin on the confluence
def bez(p0, p1, p2, p3, n=80):
    return [((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0],
             (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1]) for t in [i / n for i in range(n + 1)]]
CON = (520, 900)
RV1 = bez((110, 330), (280, 520), (390, 700), CON)      # Bhagirathi from the north west
RV2 = bez((980, 380), (860, 560), (680, 760), CON)      # Bhilangana from the north east
RV3 = bez(CON, (600, 1180), (470, 1300), (560, 1440))   # downstream
def poly(d, pts, frac, w, col):
    k = max(2, int(len(pts) * frac)); d.line([(x * SC, y * SC) for x, y in pts[:k]], fill=col, width=int(w * SC), joint="curve")
def map_frame(t):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    for gx in range(0, 1081, 90): d.line((gx * SC, 0, gx * SC, H), fill=(34, 70, 61), width=SC)
    for gy in range(0, 1921, 90): d.line((0, gy * SC, W, gy * SC), fill=(34, 70, 61), width=SC)
    a = ease(t / 0.9); poly(d, RV1, a, 26, RIV); poly(d, RV2, a, 20, RIV)
    b = ease((t - 0.7) / 0.6)
    if b > 0: poly(d, RV3, b, 32, RIV)
    f = FM(28)
    if t > 0.4:
        d.text((150 * SC, 300 * SC), "BHAGIRATHI", font=f, fill=(225, 238, 232)); d.text((760 * SC, 360 * SC), "BHILANGANA", font=f, fill=(225, 238, 232))
    p = ease((t - 1.0) / 0.4)
    if p > 0:
        cx, cy = CON[0] * SC, CON[1] * SC; r = int(34 * SC * (0.6 + 0.4 * p))
        d.ellipse((cx - r * 2.2, cy - r * 2.2, cx + r * 2.2, cy + r * 2.2), outline=RED, width=5 * SC)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED)
        lf = FX(56); tx = "TEHRI"; d.text((cx + 90 * SC, cy - 20 * SC), tx, font=lf, fill=WHITE)
        sf = FS(34); tx = "Royal capital from 1815"; d.text((cx + 90 * SC, cy + 50 * SC), tx, font=sf, fill=(225, 238, 232))
    smallcaps_on(d, "GARHWAL HIMALAYA  ·  SCHEMATIC, NOT TO SCALE", 1500, 22)
    return im

# flood: water climbs over the old town (illustration), the line rises with a soft wave
TOWN = fit(M % 2, W, H, (0.5, 0.5), 1.0, (300, 1500, 2700, 5100))
def flood_frame(t):
    z = 1 + 0.05 * t / 3; im = TOWN.resize((int(W * z), int(H * z)), Image.BICUBIC).crop((0, 0, W, H))
    lvl = H * (1.02 - 0.92 * ease(t / 2.4))
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(o)
    pts = [(0, H)] + [(x, lvl + 10 * SC * math.sin(x / (60 * SC) + t * 5)) for x in range(0, W + 1, 8 * SC)] + [(W, H)]
    od.polygon(pts, fill=(26, 150, 146, 175))
    od.line(pts[1:-1], fill=(220, 250, 245, 220), width=4 * SC)
    im = Image.alpha_composite(im.convert("RGBA"), o)
    return im

# villages: 125 dots, then 33 turn red and sink
VR = random.Random(5); DOTS = []
for k in range(125):
    r_, c_ = divmod(k, 11); DOTS.append((140 + c_ * 74 + VR.uniform(-6, 6), 560 + r_ * 66 + VR.uniform(-6, 6)))
DROWN = set(VR.sample(range(125), 33))
def village_frame(t):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    n = int(125 * ease(t / 1.0)); dr_ = ease((t - (t_33 - t_125)) / 0.8)
    for k, (x, y) in enumerate(DOTS[:n]):
        if k in DROWN and dr_ > 0:
            yy = y + 18 * dr_; c = RED; rr = 17 * (1 - 0.3 * dr_)
        else: yy = y; c = (225, 238, 232); rr = 17
        d.ellipse(((x - rr) * SC, (yy - rr) * SC, (x + rr) * SC, (yy + rr) * SC), fill=c)
    f = FB(120); num = str(n); d.text(((W - d.textlength(num, font=f)) / 2, 280 * SC), num, font=f, fill=WHITE)
    sf = FX(40); tx = "VILLAGES HIT"; d.text(((W - d.textlength(tx, font=sf)) / 2, 420 * SC), tx, font=sf, fill=(225, 238, 232))
    if dr_ > 0:
        bf = FX(52); tx = "33 FULLY SUBMERGED"; tw = d.textlength(tx, font=bf); x = (W - tw) / 2; y = 1460 * SC
        d.rounded_rectangle((x - 22 * SC, y - 14 * SC, x + tw + 22 * SC, y + 76 * SC), 14 * SC, fill=RED); d.text((x, y), tx, font=bf, fill=WHITE)
    smallcaps_on(d, "Countercurrents 2006  ·  Himal Southasian 2008", 1600, 22)
    return im

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(H1, W, H, (0.5, 0.5), 1.0, HA).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 20, 17)), 0.6)
NEXT = ("Next: Kolkata's biggest park", "was cleared for cannons")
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
S.append(vis("a1", 0, t_lies, H1, 1.0, 1.10, box=HA, py=0.6))
S.append(vis("a2", t_lies, t_1815, LAKE, 1.0, 1.08, py=0.4))
S.append(vis("b1", t_1815, t_garh + 0.6, M % 2, 1.0, 1.08, box=(0, 600, 3072, 5300)))
S.append(vis("b2", t_garh + 0.6, t_where, M % 2, 1.12, 1.02, box=(700, 1500, 2600, 4300), px=0.4))
S.append(frames("b3", t_where, t_then, map_frame))
S.append(vis("c1", t_then, t_260 + 0.5, M % 3, 1.0, 1.08, box=(0, 1200, 3072, 5504), py=1.0))
S.append(vis("c2", t_260 + 0.5, t_oct, M % 3, 1.1, 1.0, box=(300, 600, 2700, 4300), py=0.2))
S.append(vis("d1", t_oct, t_tunnel, M % 4, 1.0, 1.06, box=(0, 900, 3072, 5300)))
S.append(vis("d2", t_tunnel, t_water, M % 4, 1.0, 1.14, box=(800, 2200, 2400, 5000), py=0.4))
S.append(frames("e1", t_water, t_shops, flood_frame))
S.append(vis("f1", t_shops, t_homes, M % 2, 1.15, 1.05, box=(1200, 2400, 2500, 4700)))
S.append(vis("f2", t_homes, t_streets, M % 2, 1.0, 1.1, box=(1500, 1000, 3072, 3800)))
S.append(vis("f3", t_streets, t_around, H1, 1.0, 1.12, box=(900, 1900, 2700, 3320), py=0.5))
S.append(frames("g1", t_around, t_fam, village_frame))
S.append(vis("h1", t_fam, t_new, M % 5, 1.0, 1.08, box=(0, 400, 3072, 4400)))
S.append(vis("h2", t_new, t_today, M % 5, 1.12, 1.02, box=(200, 1500, 2000, 3600), px=0.3))
S.append(vis("i1", t_today, t_rabove, HILLS, 1.0, 1.08, box=(0, 300, 2400, 2900)))
S.append(vis("i2", t_rabove, t_send, H1, 1.0, 1.12, box=HC, py=0.7))
S.append(vis("j1", t_send, t_follow, LAKE, 1.08, 1.0, py=0.5))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #7"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(140 * min(1, v / 50) * max(0, 1 - max(0, v - 160) / 96)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.5))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (6, 18, 15, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 320 * SC
    ff = FB(136); s = "190-year-old"; x = (W - d.textlength(s, font=ff)) / 2; block_word(d, x, y, s, ff, pad=16); y += 196 * SC
    for line in ("royal capital lies", "under this lake."):
        ff = FB(108); x = (W - d.textlength(line, font=ff)) / 2
        shadow_text(d, (x, y), line, ff, WHITE, 4); y += 128 * SC
    add(im, "hook", 0, t_lies - 0.02)
hook(); tag("tag", 0, t_lies - 0.02)

def year(name, txt, a, b, sub=None, y=330):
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
    s1 = f"{num} / 04"; s2 = "  " + words_.upper()
    d.rounded_rectangle((x - 14 * SC, y - 12 * SC, x + 24 * SC + d.textlength(s1 + s2, font=f) + 18 * SC, y + 48 * SC), 12 * SC, fill=(6, 18, 15, 150))
    d.rectangle((x, y + 4 * SC, x + 8 * SC, y + 36 * SC), fill=RED + (255,))
    for ox, oy in ((0, 2), (2, 2)): d.text((x + 24 * SC + ox * SC, y + oy * SC), s1 + s2, font=f, fill=(0, 0, 0, 160))
    d.text((x + 24 * SC, y), s1, font=f, fill=RED + (255,)); d.text((x + 24 * SC + d.textlength(s1, font=f), y), s2, font=f, fill=WHITE + (255,))
    add(im, f"ch{num}", a, b)

def smallcaps(name, txt, a, b, y=1580, size=22):
    im = ov(); d = ImageDraw.Draw(im); f = FM(size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2
    for ox, oy in ((0, 2), (2, 2)): d.text((x + ox * SC, y * SC + oy * SC), txt, font=f, fill=(0, 0, 0, 190))
    d.text((x, y * SC), txt, font=f, fill=(238, 244, 240, 240)); add(im, name, a, b)

def label(name, txt, a, b, y, size=44):
    im = ov(); d = ImageDraw.Draw(im); f = FX(size); x = (W - d.textlength(txt, font=f)) / 2
    block_word(d, x, y * SC, txt, f, pad=14); add(im, name, a, b)

chapter("01", "The capital", t_lies, t_then - 0.02)
chapter("02", "The dam", t_then, t_oct - 0.02)
chapter("03", "The flood", t_oct, t_fam - 0.02)
chapter("04", "Today", t_fam, t_send - 0.02)
smallcaps("i0", "Illustration", 0, t_lies - 0.02, 1560)
smallcaps("s1", "Tehri Dam lake, Uttarakhand  ·  Photo: Unsplash, Travel With Enfield", t_lies, t_1815 - 0.02)
year("y1815", "1815", t_1815 - 0.03, t_where - 0.02, "TEHRI BECOMES THE CAPITAL")
smallcaps("s2", "Illustration  ·  The Tribune  ·  Tehri Garhwal district (NIC)", t_1815, t_where - 0.02)
label("l260", "ABOUT 260 M HIGH", t_260 + 0.3, t_oct - 0.02, 330, 52)
smallcaps("s3", "Illustration  ·  Down To Earth  ·  Himal Southasian", t_then, t_oct - 0.02)
year("y2005", "2005", t_oct - 0.03, t_water - 0.02, "OCTOBER: TUNNEL 2 SHUT")
smallcaps("s4", "Illustration  ·  Countercurrents 2006  ·  Himal Southasian 2008", t_oct, t_water - 0.02)
label("lund", "TOWN UNDER", t_went, t_shops - 0.02, 330, 60)
smallcaps("s5", "Illustration", t_water, t_around - 0.02)
label("lnt", "NEW TEHRI", t_new, t_today - 0.02, 330, 56)
smallcaps("s6", "Illustration  ·  Down To Earth  ·  Incredible India", t_fam, t_today - 0.02)
smallcaps("s7", "Uttarakhand hills  ·  Photo: Unsplash, Mayank Raj", t_today, t_rabove - 0.02)
smallcaps("s8", "Illustration", t_rabove, t_send - 0.02)
label("l43", "LAKE: ABOUT 43 SQ KM", t_send - 1.6 if t_send - 1.6 > t_rabove else t_rabove, t_send - 0.02, 330, 46)

# captions: one system (D115). Light white, spoken words full, unspoken dimmed, one red box on the key word.
CF0 = FS(72); CFS = FX(84)
def band(yc, h, al):
    g = Image.new("L", (1, 256)); g.putdata([int(al * math.sin(math.pi * v / 255)) for v in range(256)])
    im = ov(); mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(h * SC))), (0, int((yc - h / 2) * SC)))
    im.paste(Image.new("RGBA", (W, H), (4, 14, 12, 255)), (0, 0), mk); return im
BAND = band(1240, 420, 120); BANDS = band(1060, 480, 130)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!,:" and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return t < t_lies - 0.05 or (t_around - 0.05 <= t < t_fam - 0.05) or t >= t_follow - 0.05
KEY = {"capital", "1815", "260-metre", "dam", "2005", "tunnel", "under", "125", "33", "uphill", "new", "boats", "send", "streets", "shops", "homes", "all", "lake"}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0] for w in ph]
    keyi = next((j for j, t_ in enumerate(toks) if norm(t_) in KEY), None)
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

print("anchors", {k: round(v, 2) for k, v in dict(lies=t_lies, i1815=t_1815, where=t_where, then=t_then, oct=t_oct, water=t_water, shops=t_shops, around=t_around, fam=t_fam, today=t_today, send=t_send, follow=t_follow, END=END).items()})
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
