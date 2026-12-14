"""India's Hidden Maps #13 (14 Dec 2026 midday, YouTube Shorts only, D127): A city of 2 lakh shrank to 1,500 (Old Goa).
Look D Archive Sepia for the generated shots, real bright Unsplash photos of Old Goa churches, series red #FF4B3E as the ONE accent,
D115 caption system. Voice Jessa. Built from drafts/2026-12-13-hidden-maps-12/build.py.
Run: SC=2 python3 build.py"""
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
M = R + "library/media/2026-12-14-midday-%s-4k.jpg"
STK = R + "library/stock/ty1214-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…\"").replace("...", "")
NUM = [(("two", "lakh"), "2 lakh"), (("fifteen", "hundred"), "1,500"), (("fifteen", "ten"), "1510"), (("fifteen", "forty-three"), "1543"),
       (("sixteen", "hundreds"), "1600s"), (("seventeen", "fifty-nine"), "1759"), (("seventeen", "seventy-five"), "1775"),
       (("eighteen", "forty-three"), "1843"), (("nineteen", "eighty-six"), "1986")]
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
t_this = wt("this"); t_hookend = t_this; t_taken = wt("taken"); t_y10 = wt("1510"); t_by43 = wt("by", t_y10, exact=True); t_y43 = wt("1543"); t_ab1 = wt("about", t_y43, exact=True)
t_they = wt("they", t_y43, exact=True); t_rome = wt("rome"); t_then = wt("then", t_rome, exact=True); t_cholera = wt("cholera")
t_again = wt("again", t_cholera, exact=True); t_off = wt("officials"); t_by59 = wt("by", t_off, exact=True); t_vice = wt("viceroy")
t_by75 = wt("by", t_vice, exact=True); t_about2 = wt("about", t_by75, exact=True); t_in43 = wt("in", t_by75 + 0.5, exact=True)
t_pan2 = wt("panjim", t_in43); t_today = wt("today"); t_world = wt("world", t_today); t_city2 = wt("city", t_world)
t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(this=t_this, taken=t_taken, by43=t_by43, they=t_they, rome=t_rome, then=t_then, cholera=t_cholera, again=t_again, off=t_off,
         by59=t_by59, vice=t_vice, by75=t_by75, in43=t_in43, pan2=t_pan2, today=t_today, world=t_world, city2=t_city2, send=t_send,
         follow=t_follow, END=END)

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
# real photos (Unsplash, Old Goa): white church with tower (Navaf Muhammed), brick basilica on its lawn (Nick), white domed church (Anand Mahajan)
SE = bright(STK % "goa-se", "gfx/se.jpg", 1.10, 1.10, ct=1.06)
BJ = bright(STK % "goa-bomjesus", "gfx/bj.jpg", 1.08, 1.06)
CH = bright(STK % "goa-church", "gfx/ch.jpg", 1.06, 1.10, ct=1.06)
# generated (look D sepia): 1 riverside city with ships, 2b overgrown ruined street, 3 carts leaving along a river road, 4b antique map
CITY = bright(M % 1, "gfx/city.jpg", 1.05, 1.10)
RUIN = bright(M % "2b", "gfx/ruin.jpg", 1.05, 1.10, box=(110, 70, 2960, 5430))
CART = bright(M % 3, "gfx/cart.jpg", 1.05, 1.12, box=(0, 0, 3072, 3900))
MAP = bright(M % "4b", "gfx/map.jpg", 1.04, 1.08)

MAP_IMG = Image.open(MAP).convert("RGB")
P_OLD = tuple(json.loads(os.environ.get("P_OLD", "[0.63, 0.41]")))   # fractions of the frame where Old Goa sits on the map
P_PAN = tuple(json.loads(os.environ.get("P_PAN", "[0.19, 0.47]")))   # Panjim, down river (code-made pin)
def pin(d, cx, cyy, py, r, al=255):
    d.polygon([(cx - r * 0.78, py - r * 1.6), (cx + r * 0.78, py - r * 1.6), (cx, py + 14 * SC)], fill=RED + (al,))
    d.ellipse((cx - r, py - r * 2.6, cx + r, py - r * 0.6), fill=RED + (al,)); d.ellipse((cx - r * 0.4, py - r * 2.0, cx + r * 0.4, py - r * 1.2), fill=WHITE + (al,))
def tagbox(d, x, y, lab, al=255, f=None):
    f = f or FM(36); tw = d.textlength(lab, font=f); tx = min(max(x - tw / 2, 40 * SC), W - 40 * SC - tw)
    d.rounded_rectangle((tx - 14 * SC, y, tx + tw + 14 * SC, y + 60 * SC), 10 * SC, fill=(8, 14, 26, int(210 * al / 255)))
    d.text((tx, y + 9 * SC), lab, font=f, fill=WHITE + (al,))
def map_frame(t, dur, mode):
    z = 1.0 + 0.05 * t / dur
    im = fit(MAP_IMG, W, H, (0.5, 0.5), z).convert("RGBA"); o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    ox, oy = int(W * P_OLD[0]), int(H * P_OLD[1]); qx, qy = int(W * P_PAN[0]), int(H * P_PAN[1]); r = 40 * SC
    if mode == "drop":
        drop = (1 - ease(t / 0.45)) * 260 * SC
        if t > 0.45:
            rr = int((20 + 140 * ease((t - 0.45) / 0.9)) * SC); al = int(200 * max(0, 1 - (t - 0.45) / 0.9))
            d.ellipse((ox - rr, oy + 18 * SC - rr * 0.35, ox + rr, oy + 18 * SC + rr * 0.35), outline=RED + (al,), width=5 * SC)
        pin(d, ox, oy, oy - drop, r); tagbox(d, ox, oy + 40 * SC, "OLD GOA", int(255 * ease(t / 0.5)))
    else:  # move: dotted route from Old Goa to Panjim, then the Panjim pin
        p = ease((t - 0.1) / 1.0); n = 22
        for k in range(n):
            f0 = k / n
            if f0 > p: break
            xx = ox + (qx - ox) * f0; yy = oy + (qy - oy) * f0 - math.sin(math.pi * f0) * 60 * SC
            d.ellipse((xx - 7 * SC, yy - 7 * SC, xx + 7 * SC, yy + 7 * SC), fill=WHITE + (235,))
        pin(d, ox, oy, oy, r * 0.8, 150); tagbox(d, ox, oy + 36 * SC, "OLD GOA", 170, FM(30))
        if p > 0.95:
            a = int(255 * ease((t - 1.1) / 0.3)); drop = (1 - ease((t - 1.1) / 0.35)) * 120 * SC
            pin(d, qx, qy, qy - drop, r, a); tagbox(d, qx, qy + 40 * SC, mode, a)
    return Image.alpha_composite(im, o).convert("RGB")

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(CH, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: why Kolkata", "kept its trams")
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
t_a2 = min(1.6, t_this - 0.6)
S.append(vis("a1", 0, t_a2, SE, 1.0, 1.06, py=0.5))
S.append(vis("a2", t_a2, t_this, SE, 1.14, 1.04, box=(400, 300, 3888, 4200), py=0.3))
S.append(frames("b1", t_this, t_taken, lambda t: map_frame(t, t_taken - t_this, "drop")))
S.append(vis("b2", t_taken, t_by43, MAP, 1.18, 1.08, px=P_OLD[0], py=P_OLD[1]))
S.append(vis("c0", t_by43, t_ab1, CITY, 1.18, 1.06, box=(500, 1800, 3072, 4800), py=0.5))
S.append(vis("c1", t_ab1, t_they, CITY, 1.0, 1.07, box=(0, 600, 3072, 5504), py=0.4))
S.append(vis("c2", t_they, t_then, CITY, 1.12, 1.03, box=(0, 1500, 2600, 4200), py=0.4))
S.append(vis("d1", t_then, t_again, RUIN, 1.0, 1.07, py=0.5))
S.append(vis("d2", t_again, t_off, RUIN, 1.16, 1.05, box=(0, 900, 2450, 4600), py=0.5))
S.append(vis("e1", t_off, t_by59, CART, 1.0, 1.07, py=0.6))
S.append(frames("e2", t_by59, t_by75, lambda t: map_frame(t, t_by75 - t_by59, "PANJIM")))
S.append(vis("f1", t_by75, mid(t_by75, t_in43), RUIN, 1.08, 1.0, box=(300, 0, 2850, 4400), py=0.4))
S.append(vis("f2", mid(t_by75, t_in43), t_in43, CART, 1.16, 1.06, box=(800, 1800, 3072, 3900), py=0.5))
S.append(frames("g1", t_in43, t_today, lambda t: map_frame(t + 1.2, t_today - t_in43 + 1.2, "PANJIM")))
S.append(vis("h1", t_today, t_world, CH, 1.0, 1.06, py=0.5))
S.append(vis("h2", t_world, t_city2, BJ, 1.10, 1.02, box=(600, 0, 3700, 2790), py=0.4))
S.append(vis("h3", t_city2, t_send, BJ, 1.0, 1.08, box=(1300, 0, 4245, 2790), px=0.3, py=0.8))
S.append(vis("j1", t_send, mid(t_send, t_follow), SE, 1.08, 1.0, box=(0, 2400, 3888, 5184), py=0.5))
S.append(vis("j2", mid(t_send, t_follow), t_follow, CH, 1.12, 1.03, box=(1000, 0, 5200, 4024), py=0.5))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #13"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    ff = FB(104); line = "A city of 2 lakh"; x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 150 * SC
    ff = FB(118); s1 = "shrank to "; s_ = "1,500."; tw = d.textlength(s1 + s_, font=ff); x = (W - tw) / 2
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

PH_SE = "Old Goa  ·  Photo: Unsplash, Navaf Muhammed"; PH_BJ = "Old Goa  ·  Photo: Unsplash, Nick"; PH_CH = "Old Goa  ·  Photo: Unsplash, Anand Mahajan"
chapter("01", "The capital", t_this, t_then - 0.02)
chapter("02", "The epidemics", t_then, t_today - 0.02)
chapter("03", "What remains", t_today, t_send - 0.02)
smallcaps("i0", PH_SE, 0, t_this - 0.02, 1560)
smallcaps("s1", "Illustration  ·  Map not to scale", t_this, t_by43 - 0.02, 1620)
year("y10", "1510", t_y10 - 0.1, t_by43 - 0.02, "TAKEN BY THE PORTUGUESE")
label("l43", "1543", t_by43, t_ab1 - 0.02, 330, 90)
counter("n43", t_ab1, t_they - 0.02, 0, 200000, inr, "PEOPLE BY 1543  ·  ABOUT")
label("lrome", "“THE ROME OF THE EAST”", t_rome - 0.15, t_then - 0.02, 330, 54)
smallcaps("s2", "Illustration  ·  Wikipedia; Encyclopedia of Western Colonialism", t_by43, t_then - 0.02, 1620)
label("lchol", "CHOLERA  ·  MALARIA", t_cholera, t_again - 0.02, 330, 62)
year("y16", "1600s", t_again, t_off - 0.02, "AGAIN AND AGAIN")
smallcaps("s3", "Illustration  ·  Wikipedia; ItsGoa", t_then, t_off - 0.02, 1620)
label("loff", "OFFICIALS MOVED OUT", t_off, t_by59 - 0.02, 330, 56)
smallcaps("s4", "Illustration", t_off, t_by59 - 0.02, 1620)
year("y59", "1759", t_vice, t_by75 - 0.02, "VICEROY LIVES IN PANJIM")
smallcaps("s5", "Map not to scale  ·  Wikipedia; ItsGoa", t_by59, t_by75 - 0.02, 1620)
counter("n75", t_by75, t_in43 - 0.02, 200000, 1500, inr, "PEOPLE LEFT BY 1775  ·  ABOUT")
smallcaps("s6", "Illustration  ·  Wikipedia (Old Goa)", t_by75, t_in43 - 0.02, 1620)
year("y43", "1843", t_in43, t_today - 0.02, "PANJIM BECOMES THE CAPITAL")
label("lstill", "THE CHURCHES STILL STAND", t_today + 0.2, t_world - 0.02, 330, 52)
smallcaps("s7", PH_CH, t_today, t_world - 0.02, 1620)
year("y86", "1986", t_world, t_city2 - 0.02, "UNESCO WORLD HERITAGE SITE")
smallcaps("s8", PH_BJ, t_world, t_send - 0.02, 1620)
label("lgone", "THE CITY: MOSTLY GONE", t_city2 + 0.3, t_send - 0.02, 330, 58)
smallcaps("s9", PH_SE + "  ·  Sources: Wikipedia; Encyclopedia of Western Colonialism; UNESCO", t_send, mid(t_send, t_follow) - 0.02, 1640, 17)
smallcaps("s10", PH_CH, mid(t_send, t_follow), t_follow - 0.02, 1640)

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
KEY = {"cholera", "malaria", "viceroy", "1,500", "capital", "churches", "gone", "goa", "portuguese", "2 lakh"}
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
