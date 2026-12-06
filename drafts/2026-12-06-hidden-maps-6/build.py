"""India's Hidden Maps #6 (6 Dec 2026 midday): one canal split Pondicherry by colour.
Faceless, look D Archive Sepia (warm black, paper cream, oxblood stamps) with series red #FF4B3E captions; voice Tara.
Built from drafts/2026-12-04-hidden-maps-4/build.py. Run: SC=2 python3 build.py"""
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK, CREAM = (255, 75, 62), (255, 255, 255), (22, 16, 11), (240, 228, 205)
OX, SEP = (140, 47, 43), (120, 98, 70)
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
M = R + "library/media/2026-12-06-midday-%s-4k.jpg"
STK = R + "library/stock/d1206md-%s.jpg"
B1, B2, B3, B4 = (160, 160, 2910, 4250), (200, 200, 2870, 5300), (350, 350, 2750, 3900), (180, 180, 2890, 5320)
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

NUM = {("seventeen", "sixty-one"): "1761", ("sixteen-nineties",): "1690s"}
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
t_this = wt("this", 1.0); t_east = wt("east"); t_french = wt("french", t_east); t_white = wt("white", t_french)
t_west = wt("west"); t_noire = wt("noire"); t_tamil = wt("tamil", t_west); t_dutch = wt("dutch"); t_1690 = wt("1690s")
t_in = wt("in", t_1690); t_1761 = wt("1761"); t_brit = wt("british"); t_fr2 = wt("french", t_brit); t_keep = wt("keeping")
t_on = wt("on", t_keep); t_inp = wt("in", t_on); t_border = wt("border"); t_look = wt("look"); t_razed = wt("razed"); t_villas = wt("villas")
t_razed = wt("razed"); t_villas = wt("villas"); t_tam2 = wt("tamil", t_look); t_send = wt("send"); t_follow = wt("follow", t_send)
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
    n = round((t1 - t0) * FPS); d = f"gfx/{name}"
    if os.path.isdir(d) and not (os.environ.get("REUSE") and name not in REDO): subprocess.run(f"rm -rf {d}", shell=True)
    os.makedirs(d, exist_ok=True)
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    for i in range(n): fn(i / FPS).save(f"{d}/{i:04d}.jpg", quality=92)
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {d}/%04d.jpg {ENC} seg/{name}.mp4"); return [name, t0, t1]

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

from PIL import ImageEnhance
def bright(src, out, c=1.35, b=1.12, box=None):
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    im = ImageEnhance.Color(im).enhance(c); im = ImageEnhance.Brightness(im).enhance(b); im = ImageEnhance.Contrast(im).enhance(1.06)
    im.save(out, quality=95); return out
H1 = bright(M % 1, "gfx/h1.jpg", box=B1)

# ---------- graphic: schematic town plan, sea to the east, the canal as the line ----------
import numpy as _np
_g = _np.random.default_rng(6).normal(0, 6, (H // 4, W // 4)); _yy, _xx = _np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.35 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
_base = _np.stack([(214 * _v + _g), (196 * _v + _g), (164 * _v + _g)], -1).clip(0, 255).astype("uint8")
PAPER = Image.fromarray(_base).resize((W, H), Image.BICUBIC)
def plan_frame(t):
    im = PAPER.copy(); d = ImageDraw.Draw(im)
    top, bot = 470 * SC, 1450 * SC; sea = 860 * SC; cx = 520 * SC; left = 130 * SC
    d.rectangle((sea, top - 60 * SC, W, bot + 60 * SC), fill=(118, 140, 146))
    f = FM(30); rl = Image.new("RGBA", (400 * SC, 50 * SC), (0, 0, 0, 0)); ImageDraw.Draw(rl).text((0, 0), "BAY OF BENGAL", font=f, fill=(240, 236, 226, 255))
    rl = rl.rotate(90, expand=True); im.paste(rl, (int(sea + 70 * SC), int(top + 260 * SC)), rl); d = ImageDraw.Draw(im)
    g = ease(t / 0.9); step = 62 * SC
    ys = list(range(int(top), int(bot) + 1, int(step)))
    for k, y in enumerate(ys):
        if k / len(ys) > g: break
        d.line((left, y, sea - 30 * SC, y), fill=(70, 52, 40), width=4 * SC)
    for k, x in enumerate(range(int(left), int(sea - 20 * SC), int(step))):
        if k / 12 > g: break
        d.line((x, top, x, bot), fill=(70, 52, 40), width=4 * SC)
    r = ease((t - 0.25) / 0.6)
    if r > 0:
        y1 = top - 80 * SC + (bot - top + 160 * SC) * r
        d.line((cx, top - 80 * SC, cx, y1), fill=RED, width=22 * SC)
    a = ease((t - 0.75) / 0.45)
    if a > 0:
        c = tuple(int(255 * a + 214 * (1 - a)) for _ in range(1))
        for txt, x, bg in (("VILLE NOIRE", (left + cx) / 2, OX), ("VILLE BLANCHE", (cx + sea) / 2, OX)):
            ff = FX(40); w2 = d.textlength(txt, font=ff); y2 = (top + bot) / 2 - 30 * SC
            bb = (x - w2 / 2 - 14 * SC, y2 - 10 * SC, x + w2 / 2 + 14 * SC, y2 + 58 * SC)
            d.rounded_rectangle(bb, 10 * SC, fill=bg); d.text((x - w2 / 2, y2), txt, font=ff, fill=WHITE)
        ff = FM(30); tx = "THE CANAL"; d.text((cx - d.textlength(tx, font=ff) / 2, bot + 90 * SC), tx, font=ff, fill=RED)
    kf = FM(32); kt = "PONDICHERRY  ·  THE OLD TOWN"; d.text(((W - d.textlength(kt, font=kf)) / 2, 330 * SC), kt, font=kf, fill=(90, 70, 50))
    f4 = FS(26); l4 = "Schematic plan, not to scale"; d.text(((W - d.textlength(l4, font=f4)) / 2, 1580 * SC), l4, font=f4, fill=(90, 70, 50))
    return im

# burnt map: sepia map with an oxblood burn and flicker
MAPB = fit(M % 3, W, H, (0.5, 0.5), 1.0, B3)
SCORCH = Image.new("L", (W, H), 0)
_sd = ImageDraw.Draw(SCORCH)
import random as _r
_rr = _r.Random(11)
for _ in range(90):
    _x, _y = _rr.uniform(-0.1, 1.1) * W, _rr.uniform(-0.15, 1.15) * H
    _s = _rr.uniform(120, 460) * SC
    _edge = max(0, 1 - min(_x, W - _x) / (W * 0.45)) + max(0, 1 - min(_y, H - _y) / (H * 0.45))
    _sd.ellipse((_x - _s, _y - _s * 0.7, _x + _s, _y + _s * 0.7), fill=int(min(255, 70 + 120 * _edge)))
SCORCH = SCORCH.filter(ImageFilter.GaussianBlur(70 * SC))
def burn_frame(t):
    im = MAPB.copy(); a = ease(t / 1.4)
    o = Image.new("RGB", (W, H), (70, 30, 16)); im = Image.blend(im, o, 0.26 * a)
    if a > 0:
        mk = SCORCH.point(lambda v: int(v * 0.55 * min(1.0, a * 1.15)))
        im.paste(Image.new("RGB", (W, H), (34, 16, 9)), (0, 0), mk)
    sx = int(12 * SC * math.sin(t * 34)) if 0.75 < t < 1.6 else 0
    if sx: im = im.transform(im.size, Image.AFFINE, (1, 0, sx, 0, 1, 0))
    return im

# split screen: today, French side vs Tamil side, wipe along the canal line
LFT = fit(STK % "frenchquarter", W // 2, H, (0.45, 0.5)); RGT = fit(M % 2, W // 2, H, (0.5, 0.5), 1.0, B2)
def split_frame(t):
    im = Image.new("RGB", (W, H)); a = ease(t / 0.5); z = 1 + 0.04 * t / 4
    l = LFT.resize((int(W // 2 * z), int(H * z))).crop((0, 0, W // 2, H)); r = RGT.resize((int(W // 2 * z), int(H * z))).crop((0, 0, W // 2, H))
    im.paste(l, (0, 0)); im.paste(r, (W // 2, 0))
    d = ImageDraw.Draw(im); hh = int(H * a); d.line((W // 2, 0, W // 2, hh), fill=RED, width=12 * SC)
    return im

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(H1, W, H, (0.5, 0.5)).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (18, 12, 8)), 0.62)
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
        for k, line in enumerate(("Every afternoon · 1:30 pm", "Next: The town that sank under a dam lake")):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); ff = FS(42) if k == 0 else FX(38)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 64) * SC), line, font=ff, fill=c)
    return im


# ---------- shots (none longer than about 3 s) ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_this, H1, (0.5, 0.5), 1.0, 1.12, box=None, px=0.5, py=0.5))
S.append(vis("b1", t_this, t_east, STK % "frenchquarter", (0.5, 0.5), 1.0, 1.08))
S.append(vis("b2", t_east, t_french, H1, (0.5, 0.5), 1.15, 1.05, box=(1300, 300, 2850, 3100), px=0.6))
S.append(vis("b3", t_french, t_white, STK % "whitetown", (0.5, 0.5), 1.0, 1.08, px=0.2))
S.append(vis("b4", t_white, t_west, H1, (0.5, 0.5), 1.0, 1.1, box=(1500, 1800, 2700, 3900), px=0.6))
S.append(vis("c1", t_west, t_tamil, M % 2, (0.5, 0.5), 1.0, 1.07, box=B2))
S.append(vis("c2", t_tamil, t_dutch, M % 2, (0.5, 0.5), 1.08, 1.0, box=(200, 2400, 2000, 5300)))
d1 = mid(t_dutch, t_in, 0.5)
S.append(vis("d1", t_dutch, d1, M % 3, (0.5, 0.5), 1.0, 1.08, box=B3))
S.append(vis("d2", d1, t_in, M % 3, (0.5, 0.5), 1.0, 1.12, box=(900, 700, 2700, 3100), px=0.7))
S.append(vis("e0", t_in, t_1761, M % 3, (0.5, 0.5), 1.0, 1.06, box=(400, 1400, 2500, 3600)))
S.append(frames("e1", t_1761, t_razed, lambda t: burn_frame(t * 0.45)))
S.append(frames("e1b", t_razed, t_fr2, lambda t: burn_frame(t + 0.9)))
S.append(frames("f1", t_fr2, t_on, plan_frame))
S.append(vis("g1", t_on, mid(t_on, t_inp, 0.55), M % 4, (0.5, 0.5), 1.0, 1.1, box=B4))
S.append(vis("g1b", mid(t_on, t_inp, 0.55), t_inp, M % 4, (0.5, 0.5), 1.1, 1.0, box=(900, 2600, 2500, 4800), px=0.4))
S.append(vis("g2", t_inp, t_look, M % 4, (0.5, 0.5), 1.12, 1.02, box=(500, 2300, 2600, 5300)))
S.append(frames("h1", t_look, t_villas, split_frame))
S.append(vis("h1b", t_villas, t_tam2, STK % "whitetown", (0.5, 0.5), 1.0, 1.08, box=(0, 400, 2400, 3300)))
S.append(vis("h2", t_tam2, t_send, M % 2, (0.5, 0.5), 1.0, 1.08, box=(200, 1800, 2400, 5300)))
i1 = mid(t_send, t_follow, 0.52)
S.append(vis("i1", t_send, i1, M % 4, (0.5, 0.5), 1.0, 1.08, box=B4, px=0.5))
S.append(vis("i2", i1, t_follow, H1, (0.5, 0.5), 1.12, 1.0))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #6"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(150 * min(1, v / 60) * max(0, 1 - max(0, v - 150) / 106)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.55))), (0, int(H * 0.08))); im.paste(Image.new("RGBA", (W, H), (20, 13, 8, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 330 * SC
    for line in ("One canal", "split this city"):
        ff = FB(128); x = (W - d.textlength(line, font=ff)) / 2
        shadow_text(d, (x, y), line, ff, WHITE, 4); y += 152 * SC
    ff = FB(140); s = "by colour."; x = (W - d.textlength(s, font=ff)) / 2; block_word(d, x, y + 24 * SC, s, ff, pad=16)
    add(im, "hook", 0, t_this - 0.02)
hook(); tag("tag", 0, t_this - 0.02)
def year(name, txt, a, b, sub=None, y=330):
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG(230 * s)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, WHITE, 3)
        if sub:
            fs = FM(38); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 290) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)

def stamp(name, txt, a, b, y=980):
    for i, s in enumerate((1.6, 1.15, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FB(int(132 * s))
        w2 = d.textlength(txt, font=f); x = (W - w2) / 2
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle((x - 46 * SC, y * SC - 30 * SC, x + w2 + 46 * SC, y * SC + 150 * SC * s), 16 * SC, outline=OX + (255,), width=int(10 * SC))
        ld.text((x, y * SC), txt, font=f, fill=OX + (255,))
        lay = lay.rotate(-7, resample=Image.BICUBIC, center=(W // 2, int(y * SC)))
        im.alpha_composite(lay)
        add(im, f"{name}{i}", a + i * 0.045, a + (i + 1) * 0.045 if i < 2 else b)
stamp("rz", "RAZED", t_razed + 0.05, t_fr2 - 0.02)

year("y1690", "1690s", t_1690 - 0.05, t_in - 0.02, "DUTCH STREET GRID")
year("y1761", "1761", t_1761 - 0.05, t_fr2 - 0.02, "BRITISH RAZE THE TOWN")
def label(name, txt, a, b, y, size=26, bg=(0, 0, 0, 130)):
    im = ov(); d = ImageDraw.Draw(im); f = FS(size) if size < 30 else FM(size); x = (W - d.textlength(txt, font=f)) / 2
    bb = d.textbbox((x, y * SC), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 10 * SC, bb[2] + 16 * SC, bb[3] + 10 * SC), 12 * SC, fill=bg)
    d.text((x, y * SC), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

label("rec0", "Illustration", 0, t_this - 0.02, 1530, 26)
label("pd", "PONDICHERRY · PUDUCHERRY", t_this, t_east - 0.02, 400, 44, bg=RED + (255,))
label("vb", "VILLE BLANCHE · WHITE TOWN", t_french, t_west - 0.02, 400, 42, bg=RED + (255,))
label("vn", "VILLE NOIRE · TAMIL TOWN", t_west, t_dutch - 0.02, 400, 42, bg=RED + (255,))
label("rec1", "Illustration", t_west, t_dutch - 0.02, 1530, 26)
label("src", "Sources: Sahapedia; Govt of Puducherry; Wikipedia", t_dutch, t_in - 0.02, 1580, 24)
label("rb", "FRENCH REBUILD · SAME PLAN", t_fr2 + 1.7, t_on - 0.02, 330, 40, bg=OX + (255,))
label("wc", "ON PAPER: A WATER CHANNEL", t_on, t_inp - 0.02, 420, 42, bg=(0, 0, 0, 150))
label("bd", "IN PRACTICE: A BORDER", t_inp, t_look - 0.02, 420, 46, bg=RED + (255,))
label("rec2", "Illustration", t_on, t_look - 0.02, 1530, 26)
def sides(name, a, b2):
    im = ov(); d = ImageDraw.Draw(im); f = FM(34)
    for txt, cx, bg in (("FRENCH SIDE", W * 0.25, (0, 0, 0, 170)), ("TAMIL SIDE", W * 0.75, RED + (255,))):
        w2 = d.textlength(txt, font=f); x = cx - w2 / 2; y = 300 * SC
        d.rounded_rectangle((x - 16 * SC, y - 10 * SC, x + w2 + 16 * SC, y + 52 * SC), 10 * SC, fill=bg)
        d.text((x, y), txt, font=f, fill=WHITE + (255,))
    add(im, name, a, b2)
sides("sides", t_look + 0.45, t_villas - 0.02)
label("fs", "FRENCH SIDE", t_villas, t_tam2 - 0.02, 300, 36, bg=(0, 0, 0, 150))
label("ts", "TAMIL SIDE · THINNAI BENCHES", t_tam2, t_send - 0.02, 400, 40, bg=RED + (255,))
label("src2", "Photos: Unsplash (Prathamesh Ugale, Nermal kumar). Illustrations marked", t_look, t_send - 0.02, 1580, 22)

CF = FB(76)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!,:" and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return (t < t_this - 0.05 or (t_1761 - 0.05 <= t < t_razed - 0.05) or t >= t_follow - 0.05)
KEY = {"border.", "canal,", "blanche", "noire,", "razed", "channel.", "thinnai"}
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

print("anchors", {k: round(v, 2) for k, v in dict(this=t_this, east=t_east, west=t_west, dutch=t_dutch, i1761=t_1761, fr2=t_fr2, on=t_on, inp=t_inp, look=t_look, tam2=t_tam2, send=t_send, follow=t_follow, END=END).items()})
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
