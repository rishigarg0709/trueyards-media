"""India's Hidden Maps #17 (18 Dec 2026 midday, YouTube Shorts only, D127): One side of this Mumbai field used to be the sea (Oval Maidan).
hero.py makes the two hero frames; real Unsplash photos, code-drawn schematic maps. Voice Tara. Built from #16. Run: SC=2 python3 build.py"""
import os, json, subprocess, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK = (255, 75, 62), (255, 255, 255), (8, 20, 40)
R = "/home/claude/trueyards-media/"
FR = R + "scripts/reel/fonts/"
GL = "/mnt/skills/examples/canvas-design/canvas-fonts/Gloock-Regular.ttf"
if not os.path.exists(GL): GL = FR + "InterDisplay-Black.otf"
def font(p, s): return ImageFont.truetype(p, int(s * SC))
FB = lambda s: font(FR + "InterDisplay-Black.otf", s)
FX = lambda s: font(FR + "InterDisplay-ExtraBold.otf", s)
FS = lambda s: font(FR + "Inter-SemiBold.otf", s)
FM = lambda s: font(FR + "IBMPlexMono-Bold.ttf", s)
FG = lambda s: font(GL, s)
ENC = "-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0"
for d in ("seg", "ov", "gfx"): os.makedirs(d, exist_ok=True)
STK = R + "library/stock/%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…\"").replace("...", "")
NUM = [(("twenty-two",), "22"), (("eighteen", "hundreds"), "1800s")]
WORDS = []; i = 0
while i < len(RAW):
    done = False
    for k, v in NUM:
        n = len(k); seg = [norm(w[0]) for w in RAW[i:i + n]]
        if tuple(seg) == k:
            tail = RAW[i + n - 1][0].replace("...", ""); punct = tail[len(tail.rstrip(".,?!")):]
            WORDS.append([v + punct, RAW[i][1], RAW[i + n - 1][2]]); i += n; done = True; break
    if not done: WORDS.append([RAW[i][0].replace("...", ""), RAW[i][1], RAW[i][2]]); i += 1
WORDS = [w for w in WORDS if w[0].strip()]

def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(c)

def wt(word, after=0.0, end=False, exact=False):
    for w in WORDS:
        n_ = norm(w[0])
        if w[1] >= after - 0.01 and (n_ == word.lower() if exact else n_.startswith(word.lower())): return w[2] if end else w[1]
    raise SystemExit("word not found " + word)

t_this = wt("this", 1.5); t_22 = wt("22"); t_east = wt("on", t_22, exact=True); t_high = wt("the", wt("giants"), exact=True); t_raj = wt("the", wt("university"), exact=True)
t_west = wt("on", t_raj, exact=True); t_waves = wt("waves"); t_then = wt("then"); t_hund = wt("hundreds"); t_and = wt("and", t_hund, exact=True); t_facing = wt("facing")
t_so = wt("so", t_facing, exact=True); t_2018 = wt("in", t_so, exact=True); t_send = wt("send"); t_goth = wt("gothic", t_send); t_follow = wt("follow", t_send)
t_rose = wt("rose"); t_about = wt("about", t_so, exact=True)
END = VO + 1.7
A = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}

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

def shadow_text(dr, xy, txt, f, fill, sw=3, a=255):
    x, y = xy
    for ox, oy, al in ((0, 6, 150), (3, 4, 110), (-3, 4, 110)): dr.text((x + ox * SC, y + oy * SC), txt, font=f, fill=(0, 0, 0, int(al * a / 255)))
    dr.text((x, y), txt, font=f, fill=fill + (a,), stroke_width=sw * SC, stroke_fill=(0, 0, 0, int(220 * a / 255)))
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def bright(src, out, c=1.12, b=1.06, box=None, ct=1.05):
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    im = ImageEnhance.Color(im).enhance(c); im = ImageEnhance.Brightness(im).enhance(b); im = ImageEnhance.Contrast(im).enhance(ct)
    im.save(out, quality=95); return out
def rb(p, x0, y0, x1, y1):
    w_, h_ = Image.open(p).size; return (int(w_ * x0), int(h_ * y0), int(w_ * x1), int(h_ * y1))
FULL = "gfx/full.jpg"; SEA = "gfx/seafield.jpg"
RAJ = bright(STK % "2026-12-18-rajabai", "gfx/raj.jpg", 1.15, 1.22, ct=1.06)
GUL = bright(STK % "2026-12-18-gulmohar", "gfx/gul.jpg", 1.05, 1.06) if os.path.exists(STK % "2026-12-18-gulmohar") else RAJ
EROS = bright(STK % "2026-12-18-eros", "gfx/eros.jpg", 1.05, 1.22, box=(806, 0, 2370, 2780)) if os.path.exists(STK % "2026-12-18-eros") else FULL
MD = bright(STK % "marine-drive-golden", "gfx/md.jpg", 1.08, 1.16)
GOTH = bright(FULL, "gfx/goth.jpg", 1.05, 1.03, box=(60, 1500, 1010, 3189))
DECO = bright(FULL, "gfx/deco.jpg", 1.05, 1.03, box=(1130, 1560, 2110, 3302))

def clip(name, t0, t1, src, ss=0.0):
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    n = round((t1 - t0) * FPS)
    run(f"ffmpeg -y -loglevel error -ss {ss} -i {src} -vf \"scale=-2:{H},crop={W}:{H},eq=saturation=1.08:brightness=0.03,format=yuv420p\" -r {FPS} -frames:v {n} -an {ENC} seg/{name}.mp4")
    return [name, t0, t1]

def blurbg(img, dark=0.55):
    b = fit(img, W, H).filter(ImageFilter.GaussianBlur(16 * SC)); return Image.blend(b, Image.new("RGB", (W, H), (10, 12, 16)), dark)

# schematic map, north up: sea on the west (left), Fort on the east (right)
LAND, LAND2, SEAC, GRASS = (38, 42, 46), (64, 58, 50), (20, 62, 92), (60, 140, 72)
MS = 2
def coast(y): return 452 + 16 * math.sin(y / 90) + 8 * math.sin(y / 37 + 1)
def arc(y): u = (y - 960) / 960; return 150 + 120 * u * u
def map_frame(t, dur, mode, tl=0.0):
    k = SC; im = Image.new("RGB", (W, H), SEAC); d = ImageDraw.Draw(im)
    for r in range(0, 1920, 64):     # moving wave lines
        ph = t * 26 + r * 1.7; pts = [(x * k, (r + 7 * math.sin((x + ph) / 34)) * k) for x in range(0, 620, 8)]; d.line(pts, fill=(34, 84, 118), width=3 * k)
    ys = list(range(0, 1921, 12))
    fill = {"sea": 0, "fill": ease(t / (dur * 0.6)) if dur else 0}.get(mode, 1)
    if fill > 0:
        e = [(coast(y) - (coast(y) - arc(y)) * fill) for y in ys]
        d.polygon([(x * k, y * k) for x, y in zip(e, ys)] + [(coast(y) * k + 4, y * k) for y in reversed(ys)], fill=LAND2)
        d.line([(x * k, y * k) for x, y in zip(e, ys)], fill=RED, width=10 * k, joint="curve")
    d.polygon([(coast(y) * k, y * k) for y in ys] + [(W, H), (W, 0)], fill=LAND)
    if fill <= 0: d.line([(coast(y) * k, y * k) for y in ys], fill=(232, 238, 240), width=8 * k, joint="curve")
    else: d.line([(coast(y) * k, y * k) for y in ys], fill=(120, 124, 126), width=3 * k)
    for y in range(140, 1900, 120): d.line((800 * k, y * k, W, (y + 30) * k), fill=(52, 57, 62), width=5 * k)
    for x in (960, 1040): d.line((x * k, 0, (x + 20) * k, H), fill=(52, 57, 62), width=5 * k)
    ox0, oy0, ox1, oy1 = 505, 650, 725, 1110
    g = 1 + 0.05 * math.sin(t * 3) if mode == "field" else 1
    if mode == "field":
        w = int((10 + 8 * (0.5 + 0.5 * math.sin(t * 5)))); d.rounded_rectangle(((ox0 - w) * k, (oy0 - w) * k, (ox1 + w) * k, (oy1 + w) * k), 100 * k, fill=RED)
    d.rounded_rectangle((ox0 * k, oy0 * k, ox1 * k, oy1 * k), 90 * k, fill=GRASS)
    for q in range(6): d.line(((ox0 + 20) * k, (oy0 + 60 + q * 68) * k, (ox1 - 20) * k, (oy0 + 60 + q * 68) * k), fill=(70, 154, 82), width=14 * k)
    for q in range(4): d.rectangle((765 * k, (665 + q * 115) * k, 850 * k, (745 + q * 115) * k), fill=(196, 154, 104))
    f = FM(30)
    def lab(x, y, s, col=WHITE, ff=f): d.text((x * k - d.textlength(s, font=ff) / 2, y * k), s, font=ff, fill=col)
    lab(615, 800, "OVAL"); lab(615, 840, "MAIDAN"); lab(925, 1128, "GOTHIC SIDE", (226, 190, 142))
    if fill < 0.5: lab(215, 800, "ARABIAN", (170, 208, 230)); lab(215, 845, "SEA", (170, 208, 230))
    elif fill > 0.9: lab(330, 800, "NEW", (255, 190, 180)); lab(330, 845, "LAND", (255, 190, 180))
    d.text((60 * k, 1500 * k), "N \u2191   SCHEMATIC, NOT TO SCALE", font=FM(22), fill=(200, 206, 210))
    return im

def zoom(im, t, dur, z=0.06):
    k = 1 + z * min(1, t / max(dur, 0.1)); w2, h2 = int(W / k), int(H / k)
    return im.crop(((W - w2) // 2, (H - h2) // 2, (W - w2) // 2 + w2, (H - h2) // 2 + h2)).resize((W, H), Image.BILINEAR)
def split_frame(t, dur, q=False):
    im = Image.new("RGB", (W, H), INK); z = 1 + 0.05 * t / max(dur, .1); a = ease(t / 0.35)
    for n, (src, side) in enumerate(((SPL, -1), (SPR, 1))):
        w2, h2 = int(W / 2 / z), int(H / z); p = src.crop(((W // 2 - w2) // 2, (H - h2) // 2, (W // 2 + w2) // 2, (H + h2) // 2)).resize((W // 2, H), Image.BILINEAR)
        im.paste(p, (n * W // 2, int(side * (1 - a) * 260 * SC)))
    d = ImageDraw.Draw(im); d.rectangle((W // 2 - 5 * SC, 0, W // 2 + 5 * SC, H), fill=WHITE)
    for n, (l1, l2) in enumerate((("GOTHIC", "LATE 1800s"), ("ART DECO", "1930s"))):
        f, f2 = FX(64), FM(40); cx = W // 4 + n * W // 2
        shadow_text(d, (cx - d.textlength(l1, font=f) / 2, 560 * SC), l1, f, WHITE); shadow_text(d, (cx - d.textlength(l2, font=f2) / 2, 640 * SC), l2, f2, WHITE, 2)
    if q:
        r = 74 * SC; cy = 900 * SC; d.ellipse((W // 2 - r, cy - r, W // 2 + r, cy + r), fill=RED); f = FB(64); d.text((W / 2 - d.textlength("OR", font=f) / 2, cy - 40 * SC), "OR", font=f, fill=WHITE)
    return im
SPL = fit(RAJ, W // 2, H, (0.5, 0.35), 1.25); SPR = fit(DECO, W // 2, H, (0.62, 0.5), 1.0)

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(MD, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: why big Indian cities", "have garbage mountains")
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

mid = lambda a, b, f=0.5: a + (b - a) * f

S = []
S.append(vis("a1", 0, t_this, SEA, 1.0, 1.08, px=0.5, py=0.75))
S.append(vis("a2", t_this, t_22, FULL, 1.10, 1.02, px=0.5, py=0.75))
S.append(frames("a3", t_22, t_east, lambda t: map_frame(t, t_east - t_22, "field" )))
S.append(vis("b1", t_east, t_high, GUL, 1.0, 1.08, px=0.5, py=0.4))
S.append(vis("b2", t_high, t_raj, GOTH, 1.0, 1.08, px=0.4, py=0.6))
S.append(vis("b3", t_raj, t_west, RAJ, 1.22, 1.06, px=0.5, py=0.12))
S.append(frames("c1", t_west, t_waves, lambda t: map_frame(t, 0, "sea")))
S.append(vis("c2", t_waves, t_then, STK % "2026-12-18-marinelines", 1.0, 1.08, px=0.3, py=0.8, focus=(0.35, 0.5)))
S.append(frames("d1", t_then, t_and, lambda t: map_frame(t, t_and - t_then, "fill")))
S.append(vis("d2", t_and, t_facing, EROS, 1.0, 1.08, px=0.5, py=0.4))
S.append(vis("d3", t_facing, t_so, DECO, 1.08, 1.0, px=0.6, py=0.6))
S.append(frames("e1", t_so, t_2018, lambda t: split_frame(t, t_2018 - t_so)))
S.append(vis("f1", t_2018, t_send, FULL, 1.0, 1.08, px=0.35, py=0.7))
S.append(vis("g1", t_send, t_goth, MD, 1.0, 1.07, px=0.6, py=0.5, focus=(0.75, 0.5)))
S.append(frames("g2", t_goth, t_follow, lambda t: split_frame(t, t_follow - t_goth, True)))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #17"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    for line in ("One side of this", "Mumbai field was"):
        ff = FB(100); x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 132 * SC
    y += 34 * SC; ff = FB(132); s_ = "the sea."; x = (W - d.textlength(s_, font=ff)) / 2; block_word(d, x, y, s_, ff, pad=18)
    add(im, "hook", 0, t_this - 0.02)
hook(); tag("tag", 0, t_this - 0.02)

LBL = []
def year(name, txt, a, b, sub=None, y=330):
    LBL.append((a, b))
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG((230 if len(txt) < 8 else 160) * s)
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

def counter(name, a, b, n_from, n_to, fmt, sub, y=300):
    LBL.append((a, b)); n = max(1, round((b - a) * FPS / 3))
    for k in range(n):
        v = int(n_from + (n_to - n_from) * ease((k + 1) / max(1, n * 0.7)))
        im = ov(); d = ImageDraw.Draw(im); txt = fmt(v); f = FG(200 if len(txt) < 8 else 170)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, WHITE, 3)
        fs = FM(36); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 260) * SC
        d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
        d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        t0 = a + k * 3 / FPS; t1 = b if k == n - 1 else a + (k + 1) * 3 / FPS
        add(im, f"{name}{k:02d}", t0, t1)

def inr(v):  # Indian digit grouping
    s = str(v)
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]; parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    return ",".join(([head] if head else []) + parts) + "," + tail

PH = "Photo: Unsplash, %s"
chapter("01", "The field", t_this, t_west - 0.02)
chapter("02", "The sea", t_west, t_and - 0.02)
chapter("03", "The new side", t_and, t_send - 0.02)
smallcaps("i0", "Illustration", 0, t_this - 0.02, 1560)
label("l1", "OVAL MAIDAN, MUMBAI", t_this, t_22 - 0.02, 330, 66); smallcaps("i1", "Illustration", t_this, t_22 - 0.02, 1560)
label("l2", "22 ACRES", t_22, t_east - 0.02, 330, 90)
year("y1870", "LATE 1800s", t_east, t_high - 0.02, "VICTORIAN GOTHIC")
smallcaps("p1", PH % ("jaikishan patel" if GUL != RAJ else "Rishu Bhosale"), t_east, t_high - 0.02, 1620)
smallcaps("i2", "Illustration", t_high, t_raj - 0.02, 1620)
smallcaps("p2", "Rajabai Clock Tower  \u00b7  " + PH % "Rishu Bhosale", t_raj, t_west - 0.02, 1620)
smallcaps("s1", "Sources: UNESCO / ICOMOS 2018; Scroll.in (M. Dalvi)", t_west, t_waves - 0.02, 1620)
smallcaps("p3", "Marine Lines today  \u00b7  " + PH % "Ayush Kamath", t_waves, t_then - 0.02, 1620)
year("y1920", "1920s", t_then, t_hund - 0.02, "BACKBAY RECLAMATION", 250)
label("l3", "HUNDREDS OF ACRES", t_hund, t_and - 0.02, 330, 66)
smallcaps("s2", "Source: UNESCO / ICOMOS evaluation, 2018", t_then, t_and - 0.02, 1620)
year("y1930", "1930s", t_and, t_facing - 0.02, "ART DECO")
smallcaps("p4", "Eros Cinema  \u00b7  " + PH % "Aditya Menon" if EROS != FULL else "Illustration", t_and, t_facing - 0.02, 1620)
smallcaps("i3", "Illustration", t_facing, t_so - 0.02, 1620)
label("l4", "HALF A CENTURY APART", t_about, t_2018 - 0.02, 330, 76)
year("y2018", "2018", t_2018, t_send - 0.02, "UNESCO WORLD HERITAGE SITE")
smallcaps("s3", "UNESCO, 42nd session  \u00b7  Illustration", t_2018, t_send - 0.02, 1620)
smallcaps("s9", "Sources: UNESCO/ICOMOS 2018; Scroll.in; Wikipedia", t_send, t_goth - 0.02, 1640, 19)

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
def skip(t): return t < t_this - 0.05 or t >= t_follow - 0.05
KEY = {"churchgate", "gothic", "court", "university", "rajabai", "sea", "waves", "bay", "eras", "unesco", "marine"}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0] for w in ph]
    keyi = next((j for j, t_ in enumerate(toks) if norm(t_).strip(":") in KEY), None)
    busy = LBL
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
