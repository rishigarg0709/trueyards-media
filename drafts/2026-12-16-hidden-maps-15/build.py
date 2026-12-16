"""India's Hidden Maps #15 (16 Dec 2026 midday, YouTube Shorts only, D127): Bengaluru's main bus stand is built on a lake.
Look B Emerald Doc for the generated shots, real Unsplash Bengaluru photos, series red #FF4B3E as the ONE accent, D115 caption system.
Voice Tara. Built from drafts/2026-12-15-hidden-maps-14/build.py. Run: SC=2 python3 build.py"""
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
M = R + "library/media/2026-12-16-midday-%s-4k.jpg"
STK = R + "library/stock/d1122e-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…\"").replace("...", "")
NUM = [(("nineteen", "sixty-nine"), "1969"), (("nineteen", "sixty", "nine"), "1969"), (("nineteen", "sixty-one"), "1961"), (("nineteen", "sixty", "one"), "1961"),
       (("two", "hundred", "and", "sixty-one"), "261"), (("two", "hundred", "sixty-one"), "261"), (("nineteen", "seventy-three"), "1973"), (("two", "thousand", "seven"), "2007"), (("sixty-one",), "61")]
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

t_lake1 = wt("lake", exact=False); t_majestic = wt("majestic"); t_y69 = wt("1969"); t_on = wt("on", t_y69, exact=True); t_dh = wt("dharmambudhi")
t_the = wt("the", t_dh, exact=True); t_early = wt("early", t_the); t_ground = wt("ground", t_early); t_in61 = wt("in", wt("buses"), exact=True)
t_then = wt("then", t_in61, exact=True); t_samp = wt("sampangi"); t_chal = wt("challaghatta"); t_kora = wt("koramangala"); t_between = wt("between")
t_and3 = wt("and", wt("percent"), exact=True); t_nowhere = wt("nowhere"); t_experts = wt("experts"); t_close = wt("close"); t_y73b = wt("1973"); t_y07 = wt("2007"); t_61 = wt("61", t_y07, exact=True); t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(lake1=t_lake1, majestic=t_majestic, y69=t_y69, on=t_on, dh=t_dh, the=t_the, early=t_early, ground=t_ground, in61=t_in61, then=t_then,
         samp=t_samp, chal=t_chal, kora=t_kora, between=t_between, and3=t_and3, nowhere=t_nowhere, experts=t_experts, send=t_send, follow=t_follow, END=END)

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
# real photos (Unsplash): Sarakkai lake, Bengaluru (Sandeep Vattapparambil); tree-lined Bengaluru road (Shubham Singla)
SAR = bright(STK % "sarakkai-lake", "gfx/sar.jpg", 1.08, 1.08, ct=1.05)
TR = bright(STK % "blr-tree-road", "gfx/tr.jpg", 1.08, 1.08, ct=1.05)
# generated: 1 busy terminus from above, 2 same view as a lake around 1900, 3 stadium and golf course on old lake beds, 4 flooded street
TERM = bright(M % 1, "gfx/term.jpg", 1.08, 1.06)
LAKE = bright(M % 2, "gfx/lake.jpg", 1.04, 1.06)
STAD = bright(M % 3, "gfx/stad.jpg", 1.06, 1.06)
FLOOD = bright(M % 4, "gfx/flood.jpg", 1.04, 1.10)
BAR_BG = fit(SAR, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(14 * SC))
BAR_BG = Image.blend(BAR_BG, Image.new("RGB", (W, H), (8, 16, 30)), 0.55)
def bar_frame(t, dur):
    im = BAR_BG.copy(); d = ImageDraw.Draw(im); a = ease(t / 0.5); x0, x1 = 140 * SC, W - 140 * SC
    f = FM(34); d.text((x0, 560 * SC), "LAKE AREA, GREATER BENGALURU", font=f, fill=(235, 230, 220))
    for k, (yr, ha, frac, col, t0) in enumerate((("1973", "2,342 ha", 1.0, (120, 190, 230), t_y73b - t_between - 0.1), ("2007", "918 ha", 918 / 2342, RED, t_y07 - t_between - 0.1))):
        aa = ease((t - t0) / 0.7)
        if aa <= 0: continue
        y = (700 + k * 260) * SC; L = (x1 - x0) * frac * aa
        d.text((x0, y), yr, font=FX(56), fill=WHITE)
        d.rounded_rectangle((x0, y + 80 * SC, x0 + max(L, 20 * SC), y + 170 * SC), 14 * SC, fill=col)
        d.text((x0 + max(L, 20 * SC) + 24 * SC if frac < 0.7 else x0 + 24 * SC, y + 98 * SC), ha, font=FX(48), fill=WHITE)
    T61 = t_61 - t_between - 0.15
    if t > T61:
        b = ease((t - T61) / 0.4); txt = "-61%"; ff = FG(260 * (1.25 - 0.25 * b))
        x = (W - d.textlength(txt, font=ff)) / 2
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(o); shadow_text(od, (x, 1260 * SC), txt, ff, RED, 3, int(255 * b))
        im = Image.alpha_composite(im.convert("RGBA"), o).convert("RGB")
    return im

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(LAKE, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: the hill town where", "cars are banned")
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
S.append(vis("a1", 0, t_lake1, TERM, 1.0, 1.06, py=0.5))
S.append(vis("a2", t_lake1, t_majestic, LAKE, 1.06, 1.10, py=0.5))
S.append(vis("b1", t_majestic, t_on, TERM, 1.16, 1.06, box=rb(TERM, 0.15, 0.30, 0.95, 0.80), py=0.5))
S.append(vis("b2", t_on, t_the, LAKE, 1.0, 1.07, box=rb(LAKE, 0.0, 0.25, 0.85, 0.95), py=0.5))
S.append(vis("c0", t_the, t_early, LAKE, 1.0, 1.05, box=rb(LAKE, 0.0, 0.0, 1.0, 0.6), py=0.3))
S.append(vis("c1", t_early, t_ground, LAKE, 1.18, 1.08, box=rb(LAKE, 0.2, 0.35, 1.0, 1.0), px=0.4, py=0.6))
S.append(vis("c2", t_ground, t_in61, TERM, 1.0, 1.08, box=rb(TERM, 0.0, 0.35, 0.8, 1.0), py=0.5))
S.append(vis("d1", t_in61, t_close, SAR, 1.0, 1.06, px=0.3, py=0.5))
S.append(vis("d2", t_close, t_then, SAR, 1.15, 1.05, box=rb(SAR, 0.35, 0.0, 1.0, 1.0), px=0.7, py=0.5))
S.append(vis("e0", t_then, t_samp, STAD, 1.0, 1.05, box=rb(STAD, 0.0, 0.0, 0.72, 1.0), py=0.5))
S.append(vis("e1", t_samp, t_chal, STAD, 1.18, 1.06, box=rb(STAD, 0.0, 0.25, 0.72, 0.75), py=0.5))
S.append(vis("e2", t_chal, t_kora, STAD, 1.18, 1.06, box=rb(STAD, 0.25, 0.45, 0.72, 1.0), py=0.5))
S.append(vis("e3", t_kora, t_between, TR, 1.0, 1.08, px=0.5, py=0.5))
S.append(frames("f1", t_between, t_and3, lambda t: bar_frame(t, t_and3 - t_between)))
S.append(vis("g1", t_and3, t_nowhere, FLOOD, 1.0, 1.07, py=0.5))
S.append(vis("g1b", t_nowhere, t_experts, FLOOD, 1.12, 1.04, box=rb(FLOOD, 0.3, 0.4, 1.0, 1.0), py=0.5))
S.append(vis("g2", t_experts, t_send, FLOOD, 1.16, 1.05, box=rb(FLOOD, 0.0, 0.3, 0.85, 1.0), py=0.5))
S.append(vis("j1", t_send, t_follow, TERM, 1.08, 1.0, py=0.5))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #15"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    for line in ("Bengaluru's main", "bus stand is built"):
        ff = FB(92); x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 124 * SC
    y += 30 * SC; ff = FB(112); s1 = "on "; s_ = "a lake."; tw = d.textlength(s1, font=ff) + d.textlength(s_, font=ff)
    x = (W - tw) / 2; shadow_text(d, (x, y), s1, ff, WHITE, 4); block_word(d, x + d.textlength(s1, font=ff), y, s_, ff, pad=16)
    add(im, "hook", 0, t_majestic - 0.02)
hook(); tag("tag", 0, t_majestic - 0.02)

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

PH_SAR = "Bengaluru  ·  Photo: Unsplash, Sandeep Vattapparambil"; PH_TR = "Bengaluru  ·  Photo: Unsplash, Shubham Singla"
chapter("01", "The bus stand", t_majestic, t_in61 - 0.02)
chapter("02", "The lakes", t_in61, t_and3 - 0.02)
chapter("03", "The rain", t_and3, t_send - 0.02)
smallcaps("i0", "Illustration of the terminus today", 0, t_majestic - 0.02, 1560)
year("y69", "1969", t_y69 - 0.1, t_on - 0.02, "MAJESTIC OPENS")
label("ldh", "DHARMAMBUDHI LAKE", t_dh - 0.1, t_the - 0.02, 330, 66)
smallcaps("s1", "Illustration  ·  Wikipedia; Arcadia (2019)", t_majestic, t_the - 0.02, 1620)
year("y19", "1900s", t_early - 0.05, t_ground - 0.02, "THE LAKE DRIES UP")
label("lfill", "FILLED IN FOR BUSES", t_ground, t_in61 - 0.02, 330, 66)
smallcaps("s2", "Illustration  ·  Arcadia, Environment and Society Portal (2019)", t_the, t_in61 - 0.02, 1620)
counter("n261", t_in61 + 0.05, t_then - 0.02, 0, 261, lambda v: f"~{v}", "LAKES IN 1961  ·  THE NEWS MINUTE")
smallcaps("s3", PH_SAR, t_in61, t_then - 0.02, 1620)
label("lsam", "SAMPANGI LAKE → STADIUM", t_samp, t_chal - 0.02, 330, 58)
label("lcha", "CHALLAGHATTA → GOLF COURSE", t_chal, t_kora - 0.02, 330, 54)
label("lkor", "KORAMANGALA → HOUSING", t_kora, t_between - 0.02, 330, 58)
smallcaps("s4", "Illustration  ·  The News Minute (2016)", t_then, t_kora - 0.02, 1620)
smallcaps("s4b", PH_TR, t_kora, t_between - 0.02, 1620)
smallcaps("s5", "Ramachandra and Kumar (2008) via Citizen Matters  ·  Greater Bengaluru tank area", t_between, t_and3 - 0.02, 1620, 18)
label("lnow", "NOWHERE TO GO", t_nowhere - 0.05, t_experts - 0.02, 330, 70)
label("lfl", "LINKED TO FLOODS", t_experts, t_send - 0.02, 330, 70)
smallcaps("s6", "Illustration  ·  Citizen Matters; The News Minute", t_and3, t_send - 0.02, 1620)
smallcaps("s9", "Sources: Wikipedia; Arcadia 2019; The News Minute 2016; Citizen Matters 2016", t_send, t_follow - 0.02, 1640, 17)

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
def skip(t): return t < t_majestic - 0.05 or t >= t_follow - 0.05 or (t_between - 0.05 <= t < t_and3 - 0.05)
KEY = {"lake", "lake.", "1969", "dharmambudhi", "buses", "261", "stadium", "golf", "housing", "61", "nowhere", "floods"}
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
