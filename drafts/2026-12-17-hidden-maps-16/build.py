"""India's Hidden Maps #16 (17 Dec 2026 midday, YouTube Shorts only, D127): In this town, driving a car is illegal (Matheran).
Real Unsplash Matheran photos first, two generated fills (bungalow, rickshaw/path), one Pixabay cutaway, code cards. Series red #FF4B3E, D115 captions.
Voice Tara. Built from drafts/2026-12-16-hidden-maps-15/build.py. Run: SC=2 python3 build.py"""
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
M = R + "library/media/2026-12-17-midday-%s-4k.jpg"
STK = R + "library/stock/2026-12-17-matheran-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…\"").replace("...", "")
NUM = [(("eighteen", "fifty"), "1850"), (("nineteen", "oh", "seven"), "1907"), (("nineteen", "o", "seven"), "1907"), (("two", "thousand", "three"), "2003"),
       (("twenty", "twenty-five"), "2025"), (("twenty", "twenty", "five"), "2025"), (("two", "thousand", "twenty-five"), "2025"),
       (("eight", "hundred"), "800"), (("twenty",), "20")]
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

t_mat = wt("matheran"); t_hills = wt("hills"); t_y1850 = wt("in", wt("mumbai"), exact=True); t_retreat = wt("summer")
t_y1907 = wt("in", t_retreat, exact=True); t_about20 = wt("about", t_y1907, exact=True); t_then = wt("then", t_about20, exact=True)
t_eco = wt("eco"); t_one = wt("one", t_eco, exact=True); t_novt = wt("no", t_one, exact=True); t_only = wt("only", t_novt, exact=True)
t_so = wt("so", t_only, exact=True); t_and = wt("and", wt("train"), exact=True); t_aug = wt("in", wt("rickshaws", t_and, end=True), exact=True); t_inh = wt("inhuman")
t_ord = wt("ordered", t_inh); t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(mat=t_mat, hills=t_hills, y1850=t_y1850, retreat=t_retreat, y1907=t_y1907, about20=t_about20, then=t_then, eco=t_eco, one=t_one, novt=t_novt,
         only=t_only, so=t_so, and_=t_and, aug=t_aug, inh=t_inh, ord=t_ord, send=t_send, follow=t_follow, END=END)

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
# real photos (Unsplash): Matheran view, valley, cliff point, walkers in the rain, forest road in the rain
VIEW = bright(STK % "view", "gfx/view.jpg", 1.10, 1.14, ct=1.05)
VAL = bright(STK % "road", "gfx/val.jpg", 1.08, 1.12, ct=1.04)
CLIFF = bright(STK % "cliff", "gfx/cliff.jpg", 1.06, 1.10)
WALK = bright(STK % "walk", "gfx/walk.jpg", 1.08, 1.14, ct=1.04)
RAIN = bright(STK % "rain", "gfx/rain.jpg", 1.06, 1.35, ct=1.02)
# generated: 1 sepia hill bungalow (middle panel), 2 rickshaw (middle panel) and empty red path (bottom panel)
BUNG = bright(M % 1, "gfx/bung.jpg", 1.0, 1.04, box=(90, 1660, 2985, 3840))
RICK = bright(M % 2, "gfx/rick.jpg", 1.06, 1.08, box=(0, 1740, 3072, 3770))
PATH = bright(M % 2, "gfx/path.jpg", 1.12, 1.16, box=(0, 3800, 3072, 5504), ct=1.04)
TRAIN = R + "library/stockvideo/ty1217-d-toytrain-1.mp4"

def clip(name, t0, t1, src, ss=0.0):
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    n = round((t1 - t0) * FPS)
    run(f"ffmpeg -y -loglevel error -ss {ss} -i {src} -vf \"scale=-2:{H},crop={W}:{H},eq=saturation=1.08:brightness=0.03,format=yuv420p\" -r {FPS} -frames:v {n} -an {ENC} seg/{name}.mp4")
    return [name, t0, t1]

def blurbg(img, dark=0.55):
    b = fit(img, W, H).filter(ImageFilter.GaussianBlur(16 * SC)); return Image.blend(b, Image.new("RGB", (W, H), (10, 12, 16)), dark)

# map: Neral at the foot, the line winds up to Matheran
MAP_BG = Image.new("RGB", (W, H), (17, 19, 21)); _d = ImageDraw.Draw(MAP_BG)
for k in range(-20, 40): _d.line((k * 70 * SC, 0, k * 70 * SC - 900 * SC, H), fill=(26, 29, 32), width=2 * SC)
for k in range(8):  # contour rings of the hill
    r = (120 + k * 70) * SC; cx, cy = 600 * SC, 640 * SC
    _d.ellipse((cx - r * 1.2, cy - r, cx + r * 1.2, cy + r), outline=(36, 40, 44), width=2 * SC)
ROUTE = [(250, 1500), (380, 1450), (430, 1390), (380, 1330), (420, 1270), (530, 1230), (580, 1170), (520, 1100), (470, 1040), (520, 980), (620, 940), (660, 880), (610, 820), (570, 760), (600, 690), (600, 640)]
def map_frame(t, dur):
    im = MAP_BG.copy(); d = ImageDraw.Draw(im); p = ease(t / (dur * 0.75))
    seq = []
    for i in range(len(ROUTE) - 1):
        for s in range(8): seq.append(((ROUTE[i][0] + (ROUTE[i + 1][0] - ROUTE[i][0]) * s / 12) * SC, (ROUTE[i][1] + (ROUTE[i + 1][1] - ROUTE[i][1]) * s / 12) * SC))
    seq = seq[:max(2, int(len(seq) * p))]
    d.line(seq, fill=RED, width=12 * SC, joint="curve")
    for (x, y), lab, al in ((ROUTE[0], "NERAL", 1.0), (ROUTE[-1], "MATHERAN", p)):
        if al <= 0.95 and lab == "MATHERAN": continue
        d.ellipse(((x - 20) * SC, (y - 20) * SC, (x + 20) * SC, (y + 20) * SC), fill=RED, outline=WHITE, width=4 * SC)
        f = FX(54); d.text(((x + 40) * SC if lab == "NERAL" else (x - d.textlength(lab, font=f) / SC / 2) * SC, (y + 30) * SC if lab == "NERAL" else (y - 110) * SC), lab, font=f, fill=WHITE)
    if t > 0.4:
        b = ease((t - 0.4) / 0.5); f = FM(40); txt = "1907  ·  2 FT GAUGE  ·  ~20 KM"; x = (W - d.textlength(txt, font=f)) / 2
        d.rounded_rectangle((x - 22 * SC, 1640 * SC, x + d.textlength(txt, font=f) + 22 * SC, 1716 * SC), 12 * SC, fill=tuple(int(v * b) for v in RED))
        d.text((x, 1652 * SC), txt, font=f, fill=tuple(int(v * b) for v in WHITE))
    return im

def zoom(im, t, dur, z=0.06):
    k = 1 + z * min(1, t / max(dur, 0.1)); w2, h2 = int(W / k), int(H / k)
    return im.crop(((W - w2) // 2, (H - h2) // 2, (W - w2) // 2 + w2, (H - h2) // 2 + h2)).resize((W, H), Image.BILINEAR)
DOC_BG = blurbg(CLIFF, 0.6)
def doc_frame(t, dur):
    im = DOC_BG.copy(); d = ImageDraw.Draw(im); a = ease(t / 0.45); y0 = int((520 + 60 * (1 - a)) * SC)
    x0, x1 = 110 * SC, W - 110 * SC
    d.rounded_rectangle((x0, y0, x1, y0 + 900 * SC), 18 * SC, fill=(246, 242, 232))
    d.text((x0 + 60 * SC, y0 + 60 * SC), "GAZETTE OF INDIA  ·  EXTRAORDINARY", font=FM(28), fill=(110, 104, 96))
    d.text((x0 + 60 * SC, y0 + 120 * SC), "S.O. 133(E)", font=FB(76), fill=(20, 22, 26))
    d.text((x0 + 60 * SC, y0 + 220 * SC), "4 FEB 2003  ·  MATHERAN", font=FM(34), fill=(20, 22, 26))
    d.text((x0 + 60 * SC, y0 + 270 * SC), "ECO-SENSITIVE ZONE", font=FM(34), fill=(20, 22, 26))
    for k in range(3): d.rounded_rectangle((x0 + 60 * SC, y0 + (360 + k * 46) * SC, x1 - (60 + 90 * k) * SC, y0 + (380 + k * 46) * SC), 6 * SC, fill=(214, 208, 196))
    hl = ease((t - (t_one - t_eco)) / 0.6)
    ly = y0 + 520 * SC; f = FX(48)
    if hl > 0: d.rectangle((x0 + 50 * SC, ly - 14 * SC, x0 + 50 * SC + (x1 - x0 - 100 * SC) * hl, ly + 150 * SC), fill=(255, 214, 205))
    d.text((x0 + 60 * SC, ly), "\u201cNo vehicular traffic shall", font=f, fill=(20, 22, 26))
    d.text((x0 + 60 * SC, ly + 66 * SC), "be permitted within the", font=f, fill=(20, 22, 26))
    d.text((x0 + 60 * SC, ly + 132 * SC), "Matheran Municipal limits\u201d", font=f, fill=(20, 22, 26))
    if hl > 0: d.rectangle((x0 + 50 * SC, ly - 14 * SC, x0 + 58 * SC, ly + 210 * SC), fill=RED)
    for k in range(2): d.rounded_rectangle((x0 + 60 * SC, y0 + (770 + k * 46) * SC, x1 - (100 + 120 * k) * SC, y0 + (790 + k * 46) * SC), 6 * SC, fill=(214, 208, 196))
    return zoom(im, t, dur)

EX_BG = blurbg(PATH, 0.5)
def ex_frame(t, dur):
    im = EX_BG.copy(); d = ImageDraw.Draw(im); f = FX(76)
    rows = (("AMBULANCE", True, 0.15), ("FIRE ENGINE", True, 0.55), ("YOUR CAR", False, 1.1))
    for k, (txt, ok, t0) in enumerate(rows):
        b = ease((t - t0) / 0.35)
        if b <= 0: continue
        y = (640 + k * 220) * SC; x = 170 * SC
        box = (x, y, x + 120 * SC, y + 120 * SC); col = (40, 195, 157) if ok else RED
        d.rounded_rectangle(box, 22 * SC, fill=col)
        if ok: d.line(((x + 28 * SC, y + 62 * SC), (x + 52 * SC, y + 88 * SC), (x + 94 * SC, y + 34 * SC)), fill=WHITE, width=14 * SC, joint="curve")
        else:
            d.line((x + 32 * SC, y + 32 * SC, x + 88 * SC, y + 88 * SC), fill=WHITE, width=14 * SC); d.line((x + 88 * SC, y + 32 * SC, x + 32 * SC, y + 88 * SC), fill=WHITE, width=14 * SC)
        shadow_text(d, (x + 170 * SC, y + 14 * SC), txt, f, WHITE if ok else RED, 3)
        if not ok: d.line((x + 170 * SC, y + 64 * SC, x + 170 * SC + d.textlength(txt, font=f) * b, y + 64 * SC), fill=WHITE, width=8 * SC)
    return im

SC_BG = blurbg(WALK, 0.6)
def sc_frame(t, dur):
    im = SC_BG.copy(); d = ImageDraw.Draw(im); a = ease(t / 0.4)
    f = FM(40); s = "SUPREME COURT  ·  AUG 2025"; x = (W - d.textlength(s, font=f)) / 2
    d.rounded_rectangle((x - 22 * SC, 560 * SC, x + d.textlength(s, font=f) + 22 * SC, 636 * SC), 12 * SC, fill=RED)
    d.text((x, 572 * SC), s, font=f, fill=WHITE)
    for k, (ln, ff, t0) in enumerate((("HAND-PULLED", FB(96), 0.1), ("RICKSHAWS", FB(96), 0.2), ("\u201cINHUMAN\u201d", FG(150), t_inh - t_aug - 0.1))):
        b = ease((t - t0) / 0.35)
        if b <= 0: continue
        y = (720 + k * 130 + (30 if k == 2 else 0)) * SC; xx = (W - d.textlength(ln, font=ff)) / 2
        shadow_text(d, (xx, y), ln, ff, RED if k == 2 else WHITE, 3, int(255 * b))
    T = t_ord - t_aug - 0.1
    if t > T:
        b = ease((t - T) / 0.4); s = "\u2192  E-RICKSHAWS"; ff = FX(80); xx = (W - d.textlength(s, font=ff)) / 2; y = 1200 * SC
        d.rounded_rectangle((xx - 30 * SC, y - 20 * SC, xx + d.textlength(s, font=ff) + 30 * SC, y + 110 * SC), 18 * SC, fill=tuple(int(v * b) for v in (40, 195, 157)))
        d.text((xx, y), s, font=ff, fill=tuple(int(v * b) for v in WHITE))
    return zoom(im, t, dur)

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(RAIN, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: the Mumbai ground", "that was once the sea")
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
S.append(vis("a1", 0, t_mat, PATH, 1.0, 1.06, py=0.6))
S.append(vis("a2", t_mat, t_hills, VIEW, 1.0, 1.07, py=0.4))
S.append(vis("a3", t_hills, t_y1850, VAL, 1.04, 1.12, px=0.6, py=0.5))
S.append(vis("b1", t_y1850, t_retreat, BUNG, 1.0, 1.08, px=0.55, py=0.5))
S.append(vis("b2", t_retreat, t_y1907, BUNG, 1.16, 1.06, px=0.3, py=0.6))
S.append(frames("c1", t_y1907, t_about20, lambda t: map_frame(t, t_about20 - t_y1907)))
S.append(clip("c2", t_about20, t_then, TRAIN, 2.0))
S.append(vis("d0", t_then, t_eco, CLIFF, 1.0, 1.08, py=0.45))
S.append(frames("d1", t_eco, t_only, lambda t: doc_frame(t, t_only - t_eco)))
S.append(frames("d2", t_only, t_so, lambda t: ex_frame(t, t_so - t_only)))
S.append(vis("e1", t_so, t_and, WALK, 1.0, 1.07, py=0.5))
S.append(vis("e2", t_and, wt("men", t_and), RICK, 1.0, 1.06, px=0.45, py=0.5))
S.append(vis("e3", wt("men", t_and), t_aug, RICK, 1.22, 1.10, px=0.35, py=0.55))
S.append(frames("f1", t_aug, t_send, lambda t: sc_frame(t, t_send - t_aug)))
S.append(vis("g1", t_send, t_follow, RAIN, 1.0, 1.06, py=0.5))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #16"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    for line in ("In this town,", "driving a car is"):
        ff = FB(100); x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 132 * SC
    y += 34 * SC; ff = FB(132); s_ = "illegal."; x = (W - d.textlength(s_, font=ff)) / 2; block_word(d, x, y, s_, ff, pad=18)
    add(im, "hook", 0, t_mat - 0.02)
hook(); tag("tag", 0, t_mat - 0.02)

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

PH = "Matheran  ·  Photo: Unsplash, %s"
chapter("01", "The retreat", t_mat, t_then - 0.02)
chapter("02", "The rule", t_then, t_so - 0.02)
chapter("03", "The rickshaws", t_so, t_send - 0.02)
smallcaps("i0", "Illustration", 0, t_mat - 0.02, 1560)
label("lmat", "MATHERAN  ·  ~800 M", t_mat, t_hills - 0.02, 330, 66)
smallcaps("p1", PH % "Ashwini Chaudhary", t_mat, t_hills - 0.02, 1620)
smallcaps("p2", PH % "Jordan Fernandes", t_hills, t_y1850 - 0.02, 1620)
year("y1850", "1850", t_y1850, t_retreat - 0.02, "A BRITISH COLLECTOR")
year("y2003", "2003", t_then + 0.15, t_eco - 0.02, "ENVIRONMENT MINISTRY")
label("lret", "A SUMMER RETREAT", t_retreat, t_y1907 - 0.02, 330, 66)
smallcaps("s1", "Illustration  ·  Wikipedia; Live History India", t_y1850, t_y1907 - 0.02, 1620)
smallcaps("s2", "Wikipedia, Matheran Hill Railway; Live History India", t_y1907, t_about20 - 0.02, 1760)
smallcaps("s3", "Representative footage  ·  Pixabay, xat-ch", t_about20, t_then - 0.02, 1620)
smallcaps("p4", "Matheran  ·  Photo: Unsplash", t_then, t_eco - 0.02, 1620)
smallcaps("s4", "MoEF notification S.O. 133(E), 4 Feb 2003  ·  ThePrint, Aug 2025", t_eco, t_so - 0.02, 1640, 19)
smallcaps("p3", "Matheran  ·  Photo: Unsplash", t_so, t_and - 0.02, 1620)
smallcaps("s5", "Illustration  ·  LiveLaw 2023; The Tribune 2025", t_and, t_aug - 0.02, 1620)
smallcaps("s6", "The Tribune, 6 Aug 2025  ·  ThePrint, 7 Aug 2025", t_aug, t_send - 0.02, 1640, 19)
smallcaps("s9", "Sources: MoEF S.O. 133(E); The Tribune; ThePrint; LiveLaw; Wikipedia", t_send, t_follow - 0.02, 1640, 17)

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
def skip(t): return t < t_mat - 0.05 or t >= t_follow - 0.05 or (t_eco - 0.05 <= t < t_so - 0.05) or (t_aug - 0.05 <= t < t_send - 0.05) or (t_y1907 - 0.05 <= t < t_about20 - 0.05)
KEY = {"matheran", "1850", "1907", "twenty", "20", "walk", "horses", "toy", "uphill", "hills", "inhuman", "e-rickshaws", "ambulance"}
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
