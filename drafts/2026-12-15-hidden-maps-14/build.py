"""India's Hidden Maps #14 (15 Dec 2026 midday, YouTube Shorts only, D127): Every other Indian city scrapped its trams. Kolkata never did.
Look D Archive Sepia for the generated shots, real Unsplash Kolkata photos, series red #FF4B3E as the ONE accent, D115 caption system.
Voice George. Built from drafts/2026-12-14-hidden-maps-13/build.py. Run: SC=2 python3 build.py"""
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
M = R + "library/media/2026-12-15-midday-%s-4k.jpg"
STK = R + "library/stock/ty1215-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…\"").replace("...", "")
NUM = [(("eighteen", "seventy-three"), "1873"), (("eighteen", "seventy", "three"), "1873"), (("nineteen", "oh-two"), "1902"), (("nineteen", "oh", "two"), "1902"),
       (("nineteen", "sixty-seven"), "1967"), (("nineteen", "sixty", "seven"), "1967"), (("twenty", "twenty-five"), "2025"), (("twenty", "twenty", "five"), "2025")]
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
t_kol = wt("kolkata"); t_hookend = wt("chennai"); t_chen = t_hookend; t_kols = wt("kolkata's"); t_y73 = wt("1873"); t_with = wt("with", t_y73, exact=True)
t_and1 = wt("and", t_y73, exact=True); t_y02 = wt("1902"); t_by67 = wt("by", t_y02, exact=True); t_hund = wt("hundreds"); t_and2 = wt("and", t_hund, exact=True)
t_state1 = wt("state", t_and2); t_when1 = wt("when", t_state1, exact=True); t_state2 = wt("state", t_when1); t_today = wt("today")
t_two = wt("two", t_today, exact=True); t_when2 = wt("when", t_today, exact=True); t_high = wt("high", t_when2); t_jan = wt("january"); t_it = wt("it", t_jan, exact=True)
t_cult = wt("cultural"); t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.7
A = dict(kol=t_kol, chen=t_chen, kols=t_kols, y73=t_y73, y02=t_y02, by67=t_by67, state1=t_state1, when1=t_when1, today=t_today, when2=t_when2,
         high=t_high, jan=t_jan, it=t_it, send=t_send, follow=t_follow, END=END)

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
# real photos (Unsplash): bright Kolkata street with a yellow taxi (Nilendrajyoti Halder), sepia street with tram tracks (Arnab Dey)
ST = bright(STK % "kol-street", "gfx/st.jpg", 1.10, 1.08, ct=1.05)
VT = bright(STK % "kol-vintage", "gfx/vt.jpg", 1.0, 1.12, ct=1.04)
# generated (look D sepia): 1 antique map, 2 horse tram, 3 depot of 1960s trams, 4 tracks under fresh asphalt
MAP = bright(M % 1, "gfx/map.jpg", 1.04, 1.06, box=(800, 1200, 2600, 4400))
HORSE = bright(M % 2, "gfx/horse.jpg", 1.05, 1.10, box=(90, 90, 2980, 5410))
DEPOT = bright(M % 3, "gfx/depot.jpg", 1.05, 1.12, box=(0, 600, 3072, 5504))
TAR = bright(M % 4, "gfx/tar.jpg", 1.05, 1.08, box=(70, 520, 3000, 5420))

CITY = {"KOLKATA": (0.822, 0.372), "DELHI": (0.322, 0.2625), "MUMBAI": (0.139, 0.4125), "CHENNAI": (0.433, 0.619)}
CITY.update({k: tuple(v) for k, v in json.loads(os.environ.get("PINS", "{}")).items()})
GREY = (120, 112, 100)
def pin(d, cx, cyy, py, r, al=255, col=RED):
    d.polygon([(cx - r * 0.78, py - r * 1.6), (cx + r * 0.78, py - r * 1.6), (cx, py + 14 * SC)], fill=col + (al,))
    d.ellipse((cx - r, py - r * 2.6, cx + r, py - r * 0.6), fill=col + (al,)); d.ellipse((cx - r * 0.4, py - r * 2.0, cx + r * 0.4, py - r * 1.2), fill=WHITE + (al,))
def tagbox(d, x, y, lab, al=255, f=None, bg=(8, 14, 26)):
    f = f or FM(36); tw = d.textlength(lab, font=f); tx = min(max(x - tw / 2, 40 * SC), W - 40 * SC - tw)
    d.rounded_rectangle((tx - 14 * SC, y, tx + tw + 14 * SC, y + 60 * SC), 10 * SC, fill=bg + (int(220 * al / 255),))
    d.text((tx, y + 9 * SC), lab, font=f, fill=WHITE + (al,))
def map_frame(t, dur):
    z = 1.0 + 0.05 * t / dur
    im = fit(MAP_IMG, W, H, (0.5, 0.5), z).convert("RGBA"); o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); r = 34 * SC
    pos = {k: (int(W * (0.5 + (v[0] - 0.5) * z)), int(H * (0.5 + (v[1] - 0.5) * z))) for k, v in CITY.items()}
    for i, k in enumerate(("CHENNAI", "DELHI", "MUMBAI")):
        x, y = pos[k]; t0 = 0.15 + i * 0.25; a = ease((t - t0) / 0.3)
        if a <= 0: continue
        g = ease((t - (dur * 0.55)) / 0.4); col = tuple(int(RED[c] + (GREY[c] - RED[c]) * g) for c in range(3))
        drop = (1 - a) * 160 * SC; pin(d, x, y, y - drop, r, 255, col); tagbox(d, x, y + 36 * SC, k, int(255 * a), FM(30))
        if g > 0:
            L = 30 * SC * g; d.line((x - L, y - 60 * SC - L, x + L, y - 60 * SC + L), fill=(20, 20, 20, 255), width=8 * SC)
            d.line((x - L, y - 60 * SC + L, x + L, y - 60 * SC - L), fill=(20, 20, 20, 255), width=8 * SC)
    x, y = pos["KOLKATA"]; a = ease((t - 0.05) / 0.3); pin(d, x, y, y - (1 - a) * 160 * SC, int(r * 1.2), 255)
    if t > dur * 0.55:
        ph = (t - dur * 0.55) % 1.0; rr = int((20 + 120 * ph) * SC); al = int(200 * (1 - ph))
        d.ellipse((x - rr, y + 14 * SC - rr * 0.4, x + rr, y + 14 * SC + rr * 0.4), outline=RED + (al,), width=5 * SC)
    tagbox(d, x, y + 40 * SC, "KOLKATA", int(255 * a), FM(34), RED)
    return Image.alpha_composite(im, o).convert("RGB")
MAP_IMG = Image.open(MAP).convert("RGB")

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(VT, W, H, (0.5, 0.5), 1.0).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 16, 30)), 0.6)
NEXT = ("Next: the Bengaluru lakes that", "became a bus stand")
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
S.append(vis("a1", 0, t_kol, ST, 1.0, 1.06, py=0.55))
S.append(vis("a2", t_kol, t_chen, ST, 1.14, 1.04, box=(300, 900, 2160, 3239), py=0.5))
S.append(frames("b1", t_chen, t_kols, lambda t: map_frame(t, t_kols - t_chen)))
S.append(vis("c1", t_kols, t_with, HORSE, 1.0, 1.07, py=0.5))
S.append(vis("c2", t_with, t_and1, HORSE, 1.18, 1.06, box=(1300, 1500, 2890, 3700), py=0.5))
S.append(vis("c3", t_and1, t_by67, VT, 1.08, 1.0, box=(0, 1500, 2160, 3410), py=0.6))
S.append(vis("d1", t_by67, t_and2, DEPOT, 1.0, 1.07, py=0.5))
S.append(vis("d2", t_and2, t_when1, DEPOT, 1.14, 1.04, box=(0, 1400, 2300, 3800), py=0.5))
S.append(vis("e1", t_when1, t_today, DEPOT, 1.2, 1.08, box=(1100, 1500, 3072, 3600), px=0.3, py=0.5))
S.append(vis("f1", t_today, t_when2, VT, 1.0, 1.07, py=0.7))
S.append(vis("g1", t_when2, t_high, TAR, 1.0, 1.06, py=0.5))
S.append(vis("g2", t_high, t_it, TAR, 1.16, 1.05, box=(0, 1800, 2930, 4900), py=0.5))
S.append(vis("h1", t_it, t_send, VT, 1.12, 1.02, box=(500, 0, 2160, 2900), py=0.4))
S.append(vis("j1", t_send, t_follow, ST, 1.08, 1.0, box=(0, 600, 2160, 3239), py=0.5))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #14"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(95 * min(1, v / 50) * max(0, 1 - max(0, v - 170) / 86)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.52))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (8, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    for line in ("Every other Indian", "city scrapped its trams."):
        ff = FB(80); x = (W - d.textlength(line, font=ff)) / 2; shadow_text(d, (x, y), line, ff, WHITE, 4); y += 112 * SC
    y += 30 * SC; ff = FB(124); s_ = "Kolkata"; s2 = " never did."; ff2 = FB(96); tw = d.textlength(s_, font=ff) + d.textlength(s2, font=ff2)
    x = (W - tw) / 2; block_word(d, x, y, s_, ff, pad=16); shadow_text(d, (x + d.textlength(s_, font=ff), y + 24 * SC), s2, ff2, WHITE, 4)
    add(im, "hook", 0, t_chen - 0.02)
hook(); tag("tag", 0, t_chen - 0.02)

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

PH_ST = "Kolkata  ·  Photo: Unsplash, Nilendrajyoti Halder"; PH_VT = "Kolkata  ·  Photo: Unsplash, Arnab Dey"
chapter("01", "The others", t_chen, t_kols - 0.02)
chapter("02", "The survivor", t_kols, t_today - 0.02)
chapter("03", "The rescue", t_today, t_send - 0.02)
smallcaps("i0", PH_ST, 0, t_chen - 0.02, 1560)
label("lshut", "SHUT DECADES AGO", t_chen + 0.6, t_kols - 0.02, 1330, 66)
smallcaps("s1", "Map not to scale  ·  Wikipedia (Trams in Kolkata)", t_chen, t_kols - 0.02, 1620)
year("y73", "1873", t_y73 - 0.1, t_and1 - 0.02, "HORSE-DRAWN TRAMS")
year("y02", "1902", t_y02 - 0.1, t_by67 - 0.02, "ELECTRIC")
smallcaps("s2", "Illustration  ·  Wikipedia; Reuters", t_kols, t_and1 - 0.02, 1620)
smallcaps("s2b", PH_VT, t_and1, t_by67 - 0.02, 1620)
year("y67", "1967", t_by67 - 0.05, t_and2 - 0.02, "HUNDREDS OF TRAMS A DAY")
label("ltake", "STATE TAKEOVER", t_state1 - 0.1, t_when1 - 0.02, 330, 66)
label("lkept", "KEPT RUNNING", t_state2, t_today - 0.02, 330, 72)
smallcaps("s3", "Illustration  ·  Wikipedia (Trams in Kolkata)", t_by67, t_today - 0.02, 1620)
year("n2", "2", t_two - 0.05, t_when2 - 0.02, "ROUTES LEFT  ·  REUTERS, DEC 2025")
smallcaps("s4", PH_VT, t_today, t_when2 - 0.02, 1620)
label("ltar", "MORE LINES SHUT", t_when2 + 0.2, t_high - 0.02, 330, 62)
year("y25", "2025", t_jan - 0.05, t_it - 0.02, "CALCUTTA HIGH COURT STEPS IN")
smallcaps("s5", "Illustration  ·  Calcutta High Court, 14 Jan 2025, via PTI", t_when2, t_it - 0.02, 1620)
label("lq1", "“PART OF THE", t_cult - 0.4, t_send - 0.02, 330, 70)
label("lq2", "CULTURAL ETHOS”", t_cult - 0.2, t_send - 0.02, 450, 70)
smallcaps("s6", PH_VT + "  ·  Calcutta High Court, 14 Jan 2025 (PTI)", t_it, t_send - 0.02, 1620, 20)
smallcaps("s9", PH_ST + "  ·  Sources: Calcutta HC via PTI; Reuters; Wikipedia", t_send, t_follow - 0.02, 1640, 17)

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
def skip(t): return t < t_kols - 0.05 or t >= t_follow - 0.05
KEY = {"kolkata", "kolkata's", "horses", "electric", "state", "two", "court", "ethos", "running"}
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
