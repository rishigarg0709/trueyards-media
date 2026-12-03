"""India's Hidden Maps #3 (3 Dec 2026 midday): Hussain Sagar, the lake that swallowed a 58-foot Buddha and is older than Hyderabad.
Faceless, look B Emerald Doc (deep green-black, white, #28c39d) with the series red #FF4B3E for captions, stamps and labels; voice Tara.
Word-by-word captions in series red, as in drafts/2026-12-01-before-you-sign-1/build.py. Built from drafts/2026-12-02-hidden-maps-2/build.py.
Run from this folder: SC=2 python3 build.py   (prep: vo.wav + words.json from scripts/reel/vo_align.py, then sped; music.mp3)"""
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK, CREAM = (255, 75, 62), (255, 255, 255), (11, 26, 21), (232, 240, 234)
EM, EMD = (40, 195, 157), (11, 26, 21)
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
M = R + "library/media/2026-12-03-midday-%s-4k.jpg"; ST = R + "library/stock/d1203m-%s.jpg"
HERO = M % "hero" if os.path.exists(M % "hero") else ST % "buddha-dawn"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

# spoken numbers -> digits for captions (merge multi-word years)
NUM = {("fifty-eight-foot",): "58-foot", ("nineteen", "ninety"): "1990", ("nineteen", "ninety-two"): "1992",
       ("fifteen", "sixty-two"): "1562", ("fifteen", "ninety-one"): "1591", ("thirty",): "30"}
WORDS = []; i = 0
while i < len(RAW):
    done = False
    for k, v in NUM.items():
        n = len(k); seg = [w[0].lower().strip(".,?!") for w in RAW[i:i + n]]
        if tuple(seg) == k:
            tail = RAW[i + n - 1][0]; punct = tail[len(tail.rstrip(".,?!")):]
            WORDS.append([v + punct, RAW[i][1], RAW[i + n - 1][2]]); i += n; done = True; break
    if not done: WORDS.append(RAW[i]); i += 1

def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(c)

def wt(word, after=0.0, end=False):
    for w in WORDS:
        if w[1] >= after - 0.01 and w[0].lower().strip(".,?!'").startswith(word.lower()): return w[2] if end else w[1]
    raise SystemExit("word not found " + word)

# ---------- anchors ----------
t_march = wt("march"); t_giant = wt("the", t_march); t_barge = wt("barge"); t_tipped = wt("it", t_barge)
t_sank = wt("sank"); t_ten = wt("ten"); t_for = wt("for", t_ten); t_bottom = wt("bottom"); t_lifted = wt("it", t_bottom)
t_1992 = wt("1992"); t_but = wt("but", t_1992); t_built = wt("it", wt("secret")); t_1562 = wt("1562"); t_drink = wt("drinking")
t_hyd = wt("hyderabad", t_drink); t_1591 = wt("1591"); t_so = wt("so", t_1591); t_today = wt("today")
t_send = wt("send"); t_tank = wt("tank", t_send); t_follow = wt("follow", t_send)
END = VO + 1.6

# ---------- images ----------
def fit(img, w, h, focus=(0.5, 0.5), zoom=1.0, box=None):
    im = Image.open(img).convert("RGB")
    if box: im = im.crop(box)
    iw, ih = im.size; r = max(w / iw, h / ih) * zoom
    nw, nh = int(iw * r), int(ih * r); im = im.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus[0]); y = int((nh - h) * focus[1]); return im.crop((x, y, x + w, y + h))

def vis(name, t0, t1, img, focus=(0.5, 0.5), z0=1.0, z1=1.07, zoom=1.0, box=None, px=0.5, py=0.5):
    n = round((t1 - t0) * FPS); bw, bh = int(W * 1.3), int(H * 1.3)
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    p = f"seg/{name}.png"; fit(img, bw, bh, focus, zoom, box).save(p)
    zp = (f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)*{px}':y='(ih-ih/zoom)*{py}':d=1:s={W}x{H}:fps={FPS}")
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -loop 1 -i {p} -vf \"{zp},format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4")
    return [name, t0, t1]

def frames(name, t0, t1, fn):
    n = round((t1 - t0) * FPS); d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    for i in range(n): fn(i / FPS).save(f"{d}/{i:04d}.jpg", quality=92)
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {d}/%04d.jpg {ENC} seg/{name}.mp4"); return [name, t0, t1]

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

# ---------- graphic 1: timeline, lake 1562 then city 1591, +29 years ----------
import numpy as _np
_g = _np.random.default_rng(3).normal(0, 5, (H // 4, W // 4)); _yy, _xx = _np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.35 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
_base = _np.stack([(16 * _v + _g), (38 * _v + _g), (31 * _v + _g)], -1).clip(0, 255).astype("uint8")
DARK = Image.fromarray(_base).resize((W, H), Image.BICUBIC)
def lake_poly(cx, cy, s, k=1.0):
    pts = []
    for a in range(0, 360, 6):
        r = a * math.pi / 180
        rr = (1 + 0.13 * math.sin(3 * r + 0.6) + 0.08 * math.cos(5 * r)) * s
        pts.append((cx + math.cos(r) * rr * 0.78 * k, cy + math.sin(r) * rr * 1.08 * k))
    return pts

def timeline_frame(t):
    im = DARK.copy(); d = ImageDraw.Draw(im)
    tf = FX(58); tt = "WHICH CAME FIRST?"; d.text(((W - d.textlength(tt, font=tf)) / 2, 300 * SC), tt, font=tf, fill=CREAM)
    x0, x1, y = 230 * SC, W - 230 * SC, int(H * 0.50)
    a = ease(t / 0.6); d.line((x0, y, x0 + (x1 - x0) * a, y), fill=CREAM, width=6 * SC)
    # lake 1562 at the left
    b = ease((t - 0.2) / 0.5)
    if b > 0:
        pts = lake_poly(x0, y - 230 * SC, 95 * SC * b); d.polygon(pts, fill=EM)
        d.ellipse((x0 - 18 * SC, y - 18 * SC, x0 + 18 * SC, y + 18 * SC), fill=EM)
        f = FG(150); s = "1562"; d.text((x0 - d.textlength(s, font=f) / 2 + 30 * SC, y + 40 * SC), s, font=f, fill=WHITE)
        f2 = FM(36); s2 = "THE LAKE"; d.text((x0 - d.textlength(s2, font=f2) / 2 + 30 * SC, y + 230 * SC), s2, font=f2, fill=EM)
    c = ease((t - 0.8) / 0.5)
    if c > 0:
        # city at the right: small blocks grow
        bx = x1; by = y - 120 * SC
        for k, (dx, hh) in enumerate(((-120, 120), (-60, 190), (0, 150), (60, 230), (120, 140))):
            h2 = hh * SC * ease((t - 0.8 - k * 0.06) / 0.4)
            d.rectangle((bx + dx * SC - 24 * SC, by + 120 * SC - h2, bx + dx * SC + 24 * SC, by + 120 * SC), fill=CREAM)
        d.ellipse((x1 - 18 * SC, y - 18 * SC, x1 + 18 * SC, y + 18 * SC), fill=CREAM)
        f = FG(150); s = "1591"; d.text((x1 - d.textlength(s, font=f) / 2 - 30 * SC, y + 40 * SC), s, font=f, fill=WHITE)
        f2 = FM(36); s2 = "HYDERABAD"; d.text((x1 - d.textlength(s2, font=f2) / 2 - 30 * SC, y + 230 * SC), s2, font=f2, fill=CREAM)
    e = ease((t - 1.4) / 0.4)
    if e > 0:
        ym = y + 360 * SC; d.line((x0, ym, x0 + (x1 - x0) * e, ym), fill=RED, width=8 * SC)
        for xx in (x0, x0 + (x1 - x0) * e): d.line((xx, ym - 24 * SC, xx, ym + 24 * SC), fill=RED, width=8 * SC)
        if e > 0.9:
            f = FB(96); s = "+29 YEARS"; x = (W - d.textlength(s, font=f)) / 2; bb = d.textbbox((x, ym + 50 * SC), s, font=f)
            d.rounded_rectangle((bb[0] - 20 * SC, bb[1] - 16 * SC, bb[2] + 20 * SC, bb[3] + 20 * SC), 18 * SC, fill=RED)
            d.text((x, ym + 50 * SC), s, font=f, fill=WHITE)
    return im

# ---------- graphic 2: map, the lake between Hyderabad and Secunderabad, Tank Bund ----------
def map_frame(t):
    im = DARK.copy(); d = ImageDraw.Draw(im); cx, cy = W // 2, int(H * 0.47)
    # faint street grid
    for k in range(-12, 13):
        al = 40
        d.line((cx + k * 90 * SC, 0, cx + k * 90 * SC + 300 * SC, H), fill=(30, 60, 50), width=2 * SC)
        d.line((0, cy + k * 110 * SC, W, cy + k * 110 * SC - 200 * SC), fill=(30, 60, 50), width=2 * SC)
    s = 300 * SC * (0.94 + 0.06 * ease(t / 0.6)); pts = lake_poly(cx, cy, s)
    d.polygon(pts, fill=(28, 120, 100)); d.line(pts + [pts[0]], fill=EM, width=5 * SC)
    f = FM(34); lab = "HUSSAIN SAGAR"; d.text((cx - d.textlength(lab, font=f) / 2, cy - 20 * SC), lab, font=f, fill=WHITE)
    # Tank Bund: red line along the east edge
    a = ease((t - 0.5) / 0.6)
    if a > 0:
        east = [p for p in pts if p[0] > cx + s * 0.35]
        east = sorted(east, key=lambda p: p[1]); n = max(2, int(len(east) * a))
        d.line([(x + 18 * SC, y) for x, y in east[:n]], fill=RED, width=14 * SC)
        if a > 0.9:
            f2 = FX(44); l2 = "TANK BUND"; x2, y2 = cx + s * 0.80 - d.textlength(l2, font=f2) / 2, cy + s * 0.05
            x2 = min(x2, W - 40 * SC - d.textlength(l2, font=f2))
            bb = d.textbbox((x2, y2), l2, font=f2); d.rounded_rectangle((bb[0] - 12 * SC, bb[1] - 10 * SC, bb[2] + 12 * SC, bb[3] + 12 * SC), 10 * SC, fill=RED)
            d.text((x2, y2), l2, font=f2, fill=WHITE)
    b = ease((t - 0.2) / 0.5)
    for i, (lab, yy) in enumerate((("SECUNDERABAD", cy - s * 1.08 - 140 * SC), ("HYDERABAD", cy + s * 1.08 + 60 * SC))):
        bb_ = ease((t - 0.2 - i * 0.35) / 0.5)
        if bb_ <= 0: continue
        f3 = FB(84); c = tuple(int(v * bb_) for v in WHITE)
        d.text(((W - d.textlength(lab, font=f3)) / 2, yy), lab, font=f3, fill=c)
    return im

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(ST % "lake-flag", W, H, (0.5, 0.6)).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 18, 15)), 0.62)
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
        for k, line in enumerate(("Every afternoon · 1:30 pm", "Next: The Kolkata town that was a salt marsh")):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); ff = FS(42) if k == 0 else FX(38)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 64) * SC), line, font=ff, fill=c)
    return im

# ---------- shots (none longer than about 3 s) ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_march, HERO, (0.32, 0.08), 1.0, 1.08, zoom=1.2, px=0.32, py=0.6))                                  # real statue, frame 0
b1 = mid(t_march, t_tipped, 0.34); b2 = mid(t_march, t_tipped, 0.68)
S.append(vis("b1", t_march, b1, M % 1, (0.5, 0.5), 1.0, 1.07, px=0.3))
S.append(vis("b2", b1, b2, M % 1, (0.5, 0.5), 1.0, 1.1, box=(300, 1500, 2900, 4400)))
S.append(vis("b3", b2, t_tipped, M % 1, (0.5, 0.5), 1.12, 1.0, box=(0, 2600, 3072, 5504), px=0.6))
S.append(vis("c1", t_tipped, t_ten, M % 2, (0.5, 0.5), 1.0, 1.12))
S.append(vis("c2", t_ten, t_for, M % 2, (0.5, 0.5), 1.1, 1.0, box=(200, 2000, 2900, 5000)))
S.append(vis("d1", t_for, t_bottom, M % 3, (0.5, 0.5), 1.0, 1.08, py=0.3))
S.append(vis("d2", t_bottom, t_lifted, M % 3, (0.5, 0.5), 1.0, 1.08, box=(300, 2200, 2800, 5200)))
S.append(vis("e1", t_lifted, t_1992, ST % "buddha-dawn", (0.5, 0.5), 1.12, 1.0, box=(560, 300, 1180, 1400)))
S.append(vis("e2", t_1992, t_but, HERO, (0.5, 0.5), 1.0, 1.07))
t_older = wt("older", t_but)
S.append(vis("f1", t_but, t_older, ST % "lake-flag", (0.5, 0.6), 1.0, 1.07, py=0.6))
S.append(vis("f2", t_older, t_built, ST % "lake-flag", (0.5, 0.5), 1.1, 1.0, box=(0, 1500, 2400, 3115)))
S.append(vis("g0", t_built, t_1562, M % 4, (0.5, 0.5), 1.08, 1.0, box=(0, 0, 3072, 4600)))
S.append(vis("g1", t_1562, t_drink, M % 4, (0.5, 0.5), 1.0, 1.08))
S.append(vis("g2", t_drink, t_hyd, M % 4, (0.5, 0.5), 1.08, 1.0, box=(400, 2400, 3072, 5504)))
S.append(vis("h0", t_hyd, t_1591, ST % "charminar", (0.5, 0.5), 1.1, 1.0, box=(0, 500, 2400, 3196)))
S.append(vis("h1", t_1591, t_so, ST % "charminar", (0.5, 0.6), 1.0, 1.08, py=0.6))
S.append(frames("h2", t_so, t_today, timeline_frame))
S.append(frames("i1", t_today, t_send, map_frame))
j1 = mid(t_send, t_follow, 0.5)
S.append(vis("j1", t_send, j1, HERO, (0.5, 0.45), 1.1, 1.0))
S.append(vis("j2", j1, t_follow, ST % "lake-flag", (0.5, 0.4), 1.08, 1.0))
S.append(frames("k1", t_follow, END, follow_frame))

# ---------- overlays ----------
OV = []
def ov(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def shadow_text(dr, xy, txt, f, fill, sw=3):
    x, y = xy
    for ox, oy, al in ((0, 7, 150), (4, 5, 110), (-4, 5, 110)): dr.text((x + ox * SC, y + oy * SC), txt, font=f, fill=(0, 0, 0, al))
    dr.text((x, y), txt, font=f, fill=fill + (255,), stroke_width=sw * SC, stroke_fill=(0, 0, 0, 255))
def block_word(dr, x, y, txt, f, bg=RED, fg=WHITE, pad=14):
    bb = dr.textbbox((x, y), txt, font=f); p = pad * SC
    dr.rounded_rectangle((bb[0] - p, bb[1] - p, bb[2] + p, bb[3] + p + 4 * SC), 18 * SC, fill=bg + (255,))
    dr.text((x, y), txt, font=f, fill=fg + (255,))
def add(im, name, a, b): p = f"ov/{name}.png"; im.save(p); OV.append((p, a, b))

def tag(name, a, b):
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #3"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(150 * min(1, v / 70) * max(0, 1 - max(0, v - 130) / 126)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.55))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (6, 16, 13, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    for line, hi in (("This lake", None), ("swallowed a", None), ("58-foot Buddha.", True)):
        ff = FB(150) if not hi else FB(122)
        x = (W - d.textlength(line, font=ff)) / 2
        if hi: block_word(d, x, y, line, ff)
        else: shadow_text(d, (x, y), line, ff, WHITE, 4)
        y += 180 * SC
    add(im, "hook", 0, t_march - 0.02)
hook(); tag("tag", 0, t_march - 0.02)

def year(name, txt, a, b, sub=None, y=330):
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG(230 * s)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, WHITE, 3)
        if sub:
            fs = FM(38); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 290) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)
year("y1990", "1990", t_march - 0.05, t_barge - 0.02, "10 MARCH · HUSSAIN SAGAR")
year("y1992", "1992", t_1992 - 0.05, t_but - 0.02, "LIFTED OUT AND INSTALLED")
year("y1562", "1562", t_1562 - 0.05, t_hyd - 0.02, "THE LAKE IS BUILT")
year("y1591", "1591", t_1591 - 0.05, t_so - 0.02, "HYDERABAD IS FOUNDED")

def counter():  # 0 -> 2 years on the lake bed
    a, b = t_for, t_lifted - 0.02; n = 8
    for k in range(n):
        v = min(24, int(round(24 * ease((k + 1) / n))))
        im = ov(); d = ImageDraw.Draw(im); f = FB(170); txt = f"{v} months" if v < 24 else "2 years"
        x = (W - d.textlength(txt, font=f)) / 2; y = 360 * SC
        if v >= 24: block_word(d, x, y, txt, f, pad=16)
        else: shadow_text(d, (x, y), txt, f, WHITE, 4)
        f3 = FM(34); s3 = "ON THE LAKE BED"; shadow_text(d, ((W - d.textlength(s3, font=f3)) / 2, y + 240 * SC), s3, f3, CREAM, 2)
        ka = a + (min(b, t_bottom + 0.6) - a) * k / n; kb = a + (min(b, t_bottom + 0.6) - a) * (k + 1) / n if k < n - 1 else b
        add(im, f"cnt{k}", ka, kb)
counter()

def label(name, txt, a, b, y, size=26, bg=(0, 0, 0, 130)):
    im = ov(); d = ImageDraw.Draw(im); f = FS(size) if size < 30 else FM(size); x = (W - d.textlength(txt, font=f)) / 2
    bb = d.textbbox((x, y * SC), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 10 * SC, bb[2] + 16 * SC, bb[3] + 10 * SC), 12 * SC, fill=bg)
    d.text((x, y * SC), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)
label("rec1", "Reconstruction", t_march, t_for - 0.02, 1530, 26)
label("rec2", "Reconstruction", t_for, t_lifted - 0.02, 1530, 26)
label("rec3", "Reconstruction", t_built, t_hyd - 0.02, 1530, 26)
label("hs", "HUSSAIN SAGAR · HYDERABAD", t_but, t_built - 0.02, 560, 40)
label("tall", "58 FT · WHITE GRANITE", t_lifted, t_1992 - 0.07, 1440, 40)
label("src", "Sources: Wikipedia; The South First, 2025; The News Minute", t_march, t_lifted - 0.02, 1580, 24)
label("src2", "Sources: Britannica; Wikipedia. Photos: Unsplash", t_built, t_today - 0.02, 1580, 24)

# captions: phrases of up to 4 words, spoken word in series red; off during hook, counter, year slams' top zone is clear (captions sit lower)
CF = FB(76)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!," and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return (t < t_march - 0.05 or (t_so - 0.05 <= t < t_send - 0.05) or t >= t_follow - 0.05)
KEY = {"sank.", "died.", "older", "secret.", "bottom", "drinking", "divides", "barge."}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0].replace("...", "") for w in ph]
    send = ph[0][1] >= t_send - 0.05
    for ti in range(len(ph)):
        a = ph[ti][1]; b = ph[ti + 1][1] if ti + 1 < len(ph) else t_end
        if skip(a): continue
        im = ov(); d = ImageDraw.Draw(im); lines, c2 = [], []
        for t_ in toks:
            if c2 and d.textlength(" ".join(c2 + [t_]), font=CF) > 900 * SC: lines.append(c2); c2 = []
            c2.append(t_)
        lines.append(c2); lh = 96 * SC; yc = 1080 if send else 1230
        y = yc * SC - lh * len(lines) / 2; idx = 0
        for ln in lines:
            x = (W - d.textlength(" ".join(ln), font=CF)) / 2
            for t_ in ln:
                act = idx == ti
                if act and (t_.lower() in KEY or any(ch.isdigit() for ch in t_)): block_word(d, x, y, t_, CF, pad=10)
                else: shadow_text(d, (x, y), t_, CF, RED if act else WHITE, 3)
                x += d.textlength(t_ + " ", font=CF); idx += 1
            y += lh
        add(im, f"c{pi:03d}_{ti}", a, b)

print("anchors", {k: round(v, 2) for k, v in dict(march=t_march, barge=t_barge, tipped=t_tipped, ten=t_ten, for_=t_for, lifted=t_lifted, but=t_but, built=t_built, hyd=t_hyd, so=t_so, today=t_today, send=t_send, follow=t_follow, END=END).items()})
if os.environ.get("ANCHORS"): raise SystemExit
# ---------- assemble ----------
parts = []
for name, a, b in S:
    mine = [(p, max(x, a) - a, min(y, b) - a) for p, x, y in OV if x < b and y > a]
    if not mine: parts.append(f"seg/{name}.mp4"); continue
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}_o.mp4') and name not in REDO: parts.append(f'seg/{name}_o.mp4'); continue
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
