"""India's Hidden Maps #12 (13 Dec 2026 midday): Here, painting your house was once the law (Fontainhas, Panaji, Goa).
Look B Emerald Doc for the generated shots, real daylight Unsplash photos of Goa lanes, series red #FF4B3E as the ONE accent,
D115 caption system. Voice Tara. Built from drafts/2026-12-12-hidden-maps-11/build.py.
Run: SC=2 python3 build.py"""
import os, json, subprocess, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK = (255, 75, 62), (255, 255, 255), (8, 20, 40)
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
M = R + "library/media/2026-12-13-midday-%s-4k.jpg"
STK = R + "library/stock/ty1213-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…\"").replace("...", "")
NUM = []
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

# ---------- anchors ----------
t_this = wt("this"); t_hookend = t_this; t_latin = wt("latin"); t_its = wt("its", t_latin, exact=True); t_spring = wt("spring")
t_in17 = wt("in", t_spring, exact=True); t_coconut = wt("coconut"); t_goan = wt("goan"); t_moz = wt("mozambique")
t_locals = wt("locals"); t_in18 = wt("in", t_locals, exact=True); t_turned = wt("turned"); t_and = wt("and", t_turned + 1.0, exact=True)
t_every = wt("every", t_and); t_rule2 = wt("the", wt("monsoon"), exact=True); t_habit = wt("the", t_rule2 + 0.3, exact=True)
t_yellow = wt("yellow"); t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(this=t_this, latin=t_latin, its=t_its, spring=t_spring, in17=t_in17, coconut=t_coconut, goan=t_goan, moz=t_moz, locals=t_locals,
         in18=t_in18, turned=t_turned, and_=t_and, every=t_every, rule2=t_rule2, habit=t_habit, yellow=t_yellow, send=t_send, follow=t_follow, END=END)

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

def bright(src, out, c=1.12, b=1.06, box=None, ct=1.05):
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    im = ImageEnhance.Color(im).enhance(c); im = ImageEnhance.Brightness(im).enhance(b); im = ImageEnhance.Contrast(im).enhance(ct)
    im.save(out, quality=95); return out
# real photos (Unsplash, Goa): a lane of Portuguese-era houses (Vivek), a green house front (Ashutosh Gupta)
LANE = bright(STK % "goa-lane", "gfx/lane.jpg", 1.06, 1.06)
GREEN = bright(STK % "goa-green", "gfx/green.jpg", 1.04, 1.04)
# generated (look B): 1 yellow paint on an old wall, 2 1770s tidal creek with palms, 3 sailing ship at a palm harbour, 4 stone spring with bird motif
PAINT = bright(M % 1, "gfx/paint.jpg", 1.06, 1.08)
CREEK = bright(M % 2, "gfx/creek.jpg", 1.06, 1.12)
SHIP = bright(M % 3, "gfx/ship.jpg", 1.08, 1.14)
SPRING = bright(M % 4, "gfx/spring.jpg", 1.06, 1.12)

LANE_IMG = Image.open(LANE).convert("RGB")  # 2400x3789
def pin_frame(t, dur):
    z = 1.0 + 0.06 * t / dur
    im = fit(LANE_IMG, W, H, (0.5, 0.5), z).convert("RGBA")
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    cx, cyy = W // 2, int(900 * SC); drop = (1 - ease(t / 0.45)) * 260 * SC; py = cyy - drop
    r = 46 * SC
    d.ellipse((cx - 70 * SC, cyy + 6 * SC, cx + 70 * SC, cyy + 30 * SC), fill=(0, 0, 0, int(110 * ease(t / 0.45))))
    if t > 0.45:
        rr = int((20 + 140 * ease((t - 0.45) / 0.9)) * SC); al = int(200 * max(0, 1 - (t - 0.45) / 0.9))
        d.ellipse((cx - rr, cyy + 18 * SC - rr * 0.35, cx + rr, cyy + 18 * SC + rr * 0.35), outline=RED + (al,), width=5 * SC)
    d.polygon([(cx - r * 0.78, py - r * 1.6), (cx + r * 0.78, py - r * 1.6), (cx, py + 14 * SC)], fill=RED + (255,))
    d.ellipse((cx - r, py - r * 2.6, cx + r, py - r * 0.6), fill=RED + (255,)); d.ellipse((cx - r * 0.4, py - r * 2.0, cx + r * 0.4, py - r * 1.2), fill=WHITE + (255,))
    return Image.alpha_composite(im, o).convert("RGB")

SHIP_IMG = Image.open(SHIP).convert("RGB")
def route_frame(t, dur):
    z = 1.0 + 0.05 * t / dur; cw, ch = 3072 / z, 3072 / z * H / W; x0 = (3072 - cw) / 2; y0 = max(0, min(5504 - ch, 2300 - ch / 2))
    im = SHIP_IMG.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR).convert("RGBA")
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    xa, xb, y = 150 * SC, W - 150 * SC, 560 * SC; p = ease(t / 1.1)
    n = 26
    for k in range(n):
        f0 = k / n
        if f0 > p: break
        xx = xa + (xb - xa) * f0; yy = y - math.sin(math.pi * f0) * 170 * SC
        d.ellipse((xx - 7 * SC, yy - 7 * SC, xx + 7 * SC, yy + 7 * SC), fill=WHITE + (235,))
    for (xx, lab, al) in ((xa, "MOZAMBIQUE", 1.0), (xb, "GOA", p)):
        if al <= 0.02 and lab == "GOA": continue
        d.ellipse((xx - 16 * SC, y - 16 * SC, xx + 16 * SC, y + 16 * SC), fill=RED + (255,), outline=WHITE + (255,), width=4 * SC)
        f = FM(34); tw = d.textlength(lab, font=f); tx = min(max(xx - tw / 2, 40 * SC), W - 40 * SC - tw)
        d.rounded_rectangle((tx - 14 * SC, y + 34 * SC, tx + tw + 14 * SC, y + 92 * SC), 10 * SC, fill=(8, 14, 26, int(200 * al)))
        d.text((tx, y + 42 * SC), lab, font=f, fill=WHITE + (int(255 * al),))
    return Image.alpha_composite(im, o).convert("RGB")

SW = [("YELLOW", (244, 196, 38)), ("BLUE", (38, 104, 196)), ("GREEN", (58, 158, 82))]
def swatch_frame(t, dur, starts):
    z = 1.0 + 0.05 * t / dur
    im = fit(LANE_IMG, W, H, (0.5, 0.5), z).convert("RGBA"); o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    bw, bh = 280 * SC, 380 * SC; gap = 30 * SC; x0 = (W - 3 * bw - 2 * gap) // 2; y0 = 470 * SC
    for k, (lab, col) in enumerate(SW):
        a = ease((t - starts[k]) / 0.3)
        if a <= 0: continue
        x = x0 + k * (bw + gap) + int((1 - a) * 300 * SC); y = y0
        d.rounded_rectangle((x + 6 * SC, y + 14 * SC, x + bw + 6 * SC, y + bh + 14 * SC), 22 * SC, fill=(0, 0, 0, int(90 * a)))
        d.rounded_rectangle((x, y, x + bw, y + bh), 22 * SC, fill=WHITE + (int(255 * a),))
        d.rounded_rectangle((x + 16 * SC, y + 16 * SC, x + bw - 16 * SC, y + bh - 96 * SC), 14 * SC, fill=col + (int(255 * a),))
        f = FM(34); d.text((x + (bw - d.textlength(lab, font=f)) / 2, y + bh - 72 * SC), lab, font=f, fill=INK + (int(255 * a),))
    return Image.alpha_composite(im, o).convert("RGB")

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(LANE, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: Old Goa,", "the lost capital")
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
t_a2 = min(1.9, t_this - 0.5)
S.append(vis("a1", 0, t_a2, LANE, 1.0, 1.07, py=0.55))
S.append(vis("a2", t_a2, t_this, PAINT, 1.12, 1.03, box=(600, 1500, 2900, 3600), py=0.45))
t_fon = wt("fontainhas")
S.append(vis("b1", t_this, t_latin, LANE, 1.12, 1.03, box=(0, 0, 2400, 2100), py=0.4))
S.append(frames("b2", t_latin, t_its, lambda t: pin_frame(t, t_its - t_latin)))
S.append(vis("c1", t_its, t_spring, SPRING, 1.0, 1.07, py=0.5))
S.append(vis("c2", t_spring, t_in17, SPRING, 1.15, 1.04, box=(500, 1500, 2700, 3300), py=0.5))
S.append(vis("d1", t_in17, t_coconut, CREEK, 1.0, 1.07, py=0.5))
S.append(vis("d2", t_coconut, t_goan, CREEK, 1.14, 1.04, box=(0, 1200, 2200, 3300), px=0.3, py=0.5))
S.append(vis("e1", t_goan, t_moz, SHIP, 1.0, 1.07, py=0.45))
S.append(frames("e2", t_moz, t_locals, lambda t: route_frame(t, t_locals - t_moz)))
S.append(vis("e3", t_locals, t_in18, SHIP, 1.16, 1.05, box=(500, 600, 2900, 3000), py=0.4))
S.append(vis("f1", t_in18, t_turned, LANE, 1.0, 1.07, py=0.6))
S.append(vis("f2", t_turned, t_and, LANE, 1.24, 1.10, px=0.15, py=0.3))
S.append(vis("g1", t_and, t_every, PAINT, 1.0, 1.07, py=0.55))
S.append(vis("g2", t_every, t_rule2, PAINT, 1.16, 1.05, box=(600, 1500, 2900, 3600), py=0.5))
S.append(vis("h1", t_rule2, t_habit, GREEN, 1.0, 1.07, py=0.5))
S.append(vis("h1b", t_habit, t_yellow, LANE, 1.14, 1.04, box=(0, 0, 2400, 2100), px=0.5, py=0.5))
SWS = [0.05, wt("blue") - t_yellow, wt("green", t_yellow) - t_yellow]
S.append(frames("h2", t_yellow, t_send, lambda t: swatch_frame(t, t_send - t_yellow, SWS)))
S.append(vis("j1", t_send, mid(t_send, t_follow), LANE, 1.08, 1.0, box=(0, 1700, 2400, 3789), py=0.5))
S.append(vis("j2", mid(t_send, t_follow), t_follow, GREEN, 1.0, 1.06, py=0.5))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #12"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    ff = FB(100); line = "Here, painting"; x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 132 * SC
    ff = FB(100); line = "your house was"; x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 150 * SC
    ff = FB(118); s1 = "once "; s_ = "the law."; tw = d.textlength(s1 + s_, font=ff); x = (W - tw) / 2
    shadow_text(d, (x, y), s1, ff, WHITE, 4); block_word(d, x + d.textlength(s1, font=ff), y, s_, ff, pad=16)
    add(im, "hook", 0, t_this - 0.02)
hook(); tag("tag", 0, t_this - 0.02)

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

def counter(name, a, b, n_to, fmt, sub):
    LBL.append((a, b)); n = max(1, round((b - a) * FPS / 3))
    for k in range(n):
        v = int(n_to * ease((k + 1) / max(1, n * 0.7)))
        im = ov(); d = ImageDraw.Draw(im); f = FG(200 if len(fmt(v)) < 8 else 150); txt = fmt(v)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, 300 * SC), txt, f, WHITE, 3)
        fs = FM(36); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = 560 * SC
        d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
        d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        t0 = a + k * 3 / FPS; t1 = b if k == n - 1 else a + (k + 1) * 3 / FPS
        add(im, f"{name}{k:02d}", t0, t1)

PH_L = "Goa  ·  Photo: Unsplash, Vivek"; PH_G = "Goa  ·  Photo: Unsplash, Ashutosh Gupta"
SRC = "Wikipedia (Murphy 1989)  ·  Live History India  ·  Herald Goa"
chapter("01", "The name", t_this, t_in17 - 0.02)
chapter("02", "The plantation", t_in17, t_in18 - 0.02)
chapter("03", "The rule", t_in18, t_send - 0.02)
smallcaps("i0", PH_L, 0, t_a2 - 0.02, 1560)
smallcaps("i1", "Illustration", t_a2, t_this - 0.02, 1560)
label("lfon", "FONTAINHAS", t_fon, t_latin - 0.02, 330, 64)
smallcaps("s1", PH_L, t_this, t_its - 0.02, 1620)
label("lpan", "LATIN QUARTER  ·  PANAJI, GOA", t_latin + 0.1, t_its - 0.02, 330, 50)
label("lfp", "FONTE PHOENIX", t_spring, t_in17 - 0.02, 330, 60)
smallcaps("s2", "Illustration  ·  Name: Wikipedia; Herald Goa", t_its, t_in17 - 0.02, 1620)
year("y17", "1770s", t_in17, t_coconut - 0.02, "A COCONUT PLANTATION")
label("lcreek", "BESIDE THE OUREM CREEK", t_coconut, t_goan - 0.02, 330, 52)
smallcaps("s3", "Illustration  ·  Live History India; Herald Goa", t_in17, t_goan - 0.02, 1620)
smallcaps("s4", "Illustration  ·  Wikipedia; Herald Goa", t_goan, t_in18 - 0.02, 1620)
label("lmoss", "LOCALS CALLED HIM “MOSSMIKAR”", t_locals, t_in18 - 0.02, 330, 48)
year("y18", "1800s", t_in18, t_turned - 0.02, "LANES LAID OUT")
smallcaps("s5", PH_L, t_in18, t_turned - 0.02, 1620)
smallcaps("s6", PH_L, t_turned, t_and - 0.02, 1620)
label("lrule", "UNDER PORTUGUESE RULE", t_and, t_every - 0.02, 330, 56)
label("lrep", "REPAINT AFTER EVERY MONSOON", t_every, t_rule2 - 0.02, 330, 50)
smallcaps("s7", "Illustration  ·  " + SRC, t_and, t_rule2 - 0.02, 1620)
label("lhab", "THE HABIT STAYED", t_habit, t_yellow - 0.02, 330, 60)
smallcaps("s8", PH_G, t_rule2, t_habit - 0.02, 1620)
smallcaps("s8b", PH_L, t_habit, t_yellow - 0.02, 1620)
smallcaps("s9", PH_L + "  ·  " + "Sources: Wikipedia; Live History India; Herald Goa", t_yellow, t_send - 0.02, 1640, 18)
smallcaps("s10", PH_L, t_send, mid(t_send, t_follow) - 0.02, 1640)
smallcaps("s11", PH_G, mid(t_send, t_follow), t_follow - 0.02, 1640)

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
KEY = {"law", "spring", "coconut", "mozambique", "portuguese", "repaint", "habit", "goa"}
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
