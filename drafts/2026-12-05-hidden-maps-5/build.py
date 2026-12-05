"""India's Hidden Maps #5 (5 Dec 2026 midday): a harbour wall built Chennai's Marina Beach.
Faceless, look T TrueYards Brand (teal, deep green, white, ink; bright daylight) with series red #FF4B3E label and
captions; voice Tara (D61 stops George). Built from drafts/2026-12-04-hidden-maps-4/build.py. Run: SC=2 python3 build.py"""
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK = (255, 75, 62), (255, 255, 255), (15, 26, 23)
TEAL, DEEP = (40, 195, 157), (14, 107, 80)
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
M = R + "library/media/2026-12-05-midday-%s-4k.jpg"
STK = R + "library/stock/d1205md-%s.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

NUM = {("eighteen", "seventy-six"): "1876", ("twelve",): "12", ("five", "hundred"): "500"}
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
t_when = wt("when"); t_then = wt("then"); t_1876 = wt("1876"); t_with = wt("with", t_1876)
t_heres = wt("here"); t_on = wt("on", t_heres); t_north_e = wt("north", t_heres, end=True); t_l5 = wt("the", t_north_e)
t_so = wt("so", t_l5); t_year = wt("year"); t_marina2 = wt("marina", t_year); t_but = wt("but")
t_starved = wt("starved"); t_pulled = wt("pulled"); t_send = wt("send"); t_follow = wt("follow", t_send)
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

def pill(d, x, y, txt, f, bg=RED, fg=WHITE, pad=14, center=False):
    if center: x = x - d.textlength(txt, font=f) / 2
    bb = d.textbbox((x, y), txt, font=f)
    d.rounded_rectangle((bb[0] - pad * SC, bb[1] - (pad - 4) * SC, bb[2] + pad * SC, bb[3] + pad * SC), 10 * SC, fill=bg)
    d.text((x, y), txt, font=f, fill=fg)

# ---------- graphic: schematic Chennai coast, north up, sea to the east ----------
import numpy as _np
_g = _np.random.default_rng(5).normal(0, 4, (H // 4, W // 4)); _yy, _xx = _np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.18 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
LAND = Image.fromarray(_np.stack([(240 * _v + _g), (236 * _v + _g), (224 * _v + _g)], -1).clip(0, 255).astype("uint8")).resize((W, H), Image.BICUBIC)
HY = H * 0.47                       # harbour latitude
def coast_x(y): return W * 0.46 + 14 * SC * math.sin(y / H * 7.0)
SEA = (150, 214, 200); SEA2 = (120, 196, 182); SAND = (233, 196, 120)
def map_frame(t, phase=1):
    im = LAND.copy(); d = ImageDraw.Draw(im)
    for k in range(-14, 15):
        d.line((W // 2 + k * 100 * SC, 0, W // 2 + k * 100 * SC, H), fill=(226, 221, 206), width=2 * SC)
        d.line((0, H // 2 + k * 100 * SC, W, H // 2 + k * 100 * SC), fill=(226, 221, 206), width=2 * SC)
    # erosion north of the harbour (phase 3): coastline moves landward
    ero = ease((t - 0.2) / 1.2) if phase == 3 else 0.0
    def cx(y):
        x = coast_x(y)
        if y < HY - 40 * SC:
            k = min(1, (HY - 40 * SC - y) / (220 * SC)); x -= 150 * SC * ero * k
        return x
    pts = [(cx(y), y) for y in range(-40, H + 41, 10 * SC)]
    d.polygon(pts + [(W + 50, H + 50), (W + 50, -50)], fill=SEA)
    # sand wedge south of the harbour (phases 2 and 3)
    acc = 1.0 if phase == 3 else (ease((t - 0.25) / 1.3) if phase == 2 else 0.0)
    if acc > 0:
        wedge = [(coast_x(HY + 40 * SC), HY + 40 * SC)]
        for y in range(int(HY + 40 * SC), int(H * 0.95), 10 * SC):
            k = 1 - (y - HY - 40 * SC) / (H * 0.95 - HY - 40 * SC)
            wedge.append((coast_x(y) + 170 * SC * acc * (0.25 + 0.75 * k), y))
        wedge.append((coast_x(H * 0.95), H * 0.95))
        d.polygon(wedge, fill=SAND)
    if ero > 0:  # old 1876 shoreline, dashed
        for y in range(0, int(HY - 40 * SC), 34 * SC):
            d.line((coast_x(y), y, coast_x(y + 17 * SC), y + 17 * SC), fill=INK, width=5 * SC)
    d.line(pts, fill=DEEP, width=7 * SC)
    # harbour: two breakwater arms
    hx = coast_x(HY); arm = 260 * SC
    d.rectangle((hx, HY - 40 * SC, hx + arm, HY - 18 * SC), fill=INK)
    d.rectangle((hx + arm - 22 * SC, HY - 40 * SC, hx + arm, HY + 120 * SC), fill=INK)
    d.rectangle((hx, HY + 40 * SC, hx + arm - 80 * SC, HY + 62 * SC), fill=INK)
    f = FX(40); pill(d, hx + arm / 2, HY - 128 * SC, "MADRAS HARBOUR", f, bg=INK, center=True)
    # labels
    d.text((W * 0.68, H * 0.70), "BAY OF", font=FM(34), fill=DEEP); d.text((W * 0.68, H * 0.70 + 44 * SC), "BENGAL", font=FM(34), fill=DEEP)
    d.text((W * 0.12, H * 0.62), "CHENNAI", font=FB(64), fill=INK)
    nx, ny = W * 0.86, 300 * SC
    d.polygon([(nx, ny - 50 * SC), (nx - 24 * SC, ny + 10 * SC), (nx + 24 * SC, ny + 10 * SC)], fill=INK)
    d.text((nx - 14 * SC, ny + 20 * SC), "N", font=FB(40), fill=INK)
    # arrows: sand drifting north in the surf zone
    for j in range(9):
        y0 = H * 1.02 - ((j / 9 + t * 0.28) % 1) * H * 1.1
        if phase >= 2 and y0 < HY + 140 * SC: continue        # blocked by the wall
        x0 = coast_x(y0) + (60 + (170 * acc if y0 > HY else 0)) * SC + 70 * SC
        d.line((x0, y0 + 60 * SC, x0, y0 - 30 * SC), fill=RED, width=12 * SC)
        d.polygon([(x0, y0 - 64 * SC), (x0 - 26 * SC, y0 - 22 * SC), (x0 + 26 * SC, y0 - 22 * SC)], fill=RED)
    if phase == 1 and t > 0.5:
        pill(d, W * 0.72, H * 0.30, "SAND MOVES NORTH", FX(44), center=True)
    if phase == 2 and acc > 0.5:
        pill(d, W * 0.70, H * 0.25, "WALL TRAPS THE SAND", FX(42), center=True)
        pill(d, W * 0.32, H * 0.72, "BEACH GROWS", FX(42), bg=DEEP, center=True)
    if phase == 3:
        if ero > 0.4:
            pill(d, W * 0.55, H * 0.15, "COAST PULLS BACK", FX(42), center=True)
            yb = H * 0.30; xa, xb = coast_x(yb) - 150 * SC * ero, coast_x(yb)
            d.line((xa, yb, xb, yb), fill=RED, width=8 * SC)
            for xx in (xa, xb): d.line((xx, yb - 24 * SC, xx, yb + 24 * SC), fill=RED, width=8 * SC)
            pill(d, (xa + xb) / 2, yb + 50 * SC, "ABOUT 500 m", FX(40), bg=INK, center=True)
            d.text((coast_x(H * 0.08) + 20 * SC, H * 0.08), "1876 shore", font=FS(30), fill=INK)
        pill(d, W * 0.32, H * 0.72, "MARINA", FX(42), bg=DEEP, center=True)
    f4 = FS(26); l4 = "Schematic map, not to scale"; d.text(((W - d.textlength(l4, font=f4)) / 2, 1610 * SC), l4, font=f4, fill=(90, 90, 80))
    return im
map2 = lambda t: map_frame(t, 2)
map3 = lambda t: map_frame(t, 3)

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(STK % "beach-aerial", W, H, (0.7, 0.5)).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (8, 20, 17)), 0.62)
def follow_frame(t):
    im = BG_END.copy(); d = ImageDraw.Draw(im); a = ease(t / 0.5); cy = int((700 + 40 * (1 - a)) * SC)
    ic = ICON.resize((170 * SC, 170 * SC)); im.paste(ic, ((W - 170 * SC) // 2, cy - 190 * SC), ic)
    f = FB(72); t1, t2 = "True", "Yards"; tw = d.textlength(t1 + t2, font=f); x = (W - tw) / 2
    d.text((x, cy), t1, font=f, fill=WHITE); d.text((x + d.textlength(t1, font=f), cy), t2, font=f, fill=TEAL)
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
        for k, line in enumerate(("Every afternoon · 1:30 pm", "Next: The canal that split Pondicherry in two")):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); s = 42 if k == 0 else 38
            ff = FS(s) if k == 0 else FX(s)
            while d.textlength(line, font=ff) > 960 * SC: s -= 1; ff = FX(s)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 64) * SC), line, font=ff, fill=c)
    return im

# ---------- shots ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_when, M % 1, (0.45, 0.5), 1.0, 1.12, box=(300, 300, 2700, 4080), px=0.45, py=0.55))
b1 = mid(t_when, t_then, 0.55)
S.append(vis("b1", t_when, b1, M % 2, (0.5, 0.5), 1.12, 1.0))
S.append(vis("b2", b1, t_then, M % 2, (0.5, 0.5), 1.0, 1.08, box=(0, 2600, 2200, 5504), py=0.6))
c1 = mid(t_then, t_with, 0.5)
S.append(vis("c1", t_then, c1, M % 3, (0.5, 0.5), 1.0, 1.08, px=0.8))
S.append(vis("c1b", c1, t_with, M % 3, (0.5, 0.5), 1.0, 1.1, box=(1100, 1400, 3072, 4300)))
S.append(vis("c2", t_with, t_heres, M % 3, (0.5, 0.5), 1.08, 1.0, box=(400, 2000, 2700, 5000)))
S.append(vis("d0", t_heres, t_on, M % 4, (0.5, 0.5), 1.1, 1.0, box=(0, 2300, 3072, 5100)))
S.append(frames("d1", t_on, t_l5, map_frame))
S.append(vis("e1", t_l5, t_so, M % 4, (0.5, 0.5), 1.0, 1.1, box=(0, 900, 3072, 4700)))
S.append(frames("e2", t_so, t_year, map2))
S.append(vis("f1", t_year, t_marina2, STK % "chennai-aerial", (0.5, 0.6), 1.0, 1.08, py=0.8))
S.append(vis("f2", t_marina2, t_but, STK % "beach-aerial", (0.62, 0.5), 1.0, 1.08))
S.append(vis("g1", t_but, t_starved, M % 5, (0.5, 0.5), 1.0, 1.08, box=(0, 1300, 3072, 4700), px=0.3))
S.append(vis("g2", t_starved, t_pulled, STK % "chennai-boats", (0.3, 0.5), 1.0, 1.08))
S.append(frames("g3", t_pulled, t_send, map3))
h1 = mid(t_send, t_follow, 0.5)
S.append(vis("h1", t_send, h1, STK % "beach-aerial", (0.8, 0.5), 1.08, 1.0))
S.append(vis("h2", h1, t_follow, M % 1, (0.5, 0.5), 1.0, 1.08, box=(0, 0, 3072, 4080)))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #5"; x, y = 60 * SC, 240 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(120 * min(1, v / 60) * max(0, 1 - max(0, v - 150) / 106)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.50))), (0, int(H * 0.10))); im.paste(Image.new("RGBA", (W, H), (8, 20, 17, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 360 * SC
    for line in ("A harbour wall", "built Chennai's", "Marina Beach."):
        s = 124; ff = FB(s)
        while d.textlength(line, font=ff) > 960 * SC: s -= 2; ff = FB(s)
        x = (W - d.textlength(line, font=ff)) / 2
        shadow_text(d, (x, y), line, ff, WHITE, 4); y += int(s * 1.2) * SC
    ff = FB(150); s = "1876"; x = (W - d.textlength(s, font=ff)) / 2; block_word(d, x, y + 20 * SC, s, ff, pad=16)
    add(im, "hook", 0, t_when - 0.02)
hook(); tag("tag", 0, t_when - 0.02)

def year(name, txt, a, b, sub=None, y=330):
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG(230 * s)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, WHITE, 3)
        if sub:
            fs = FM(38); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 290) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)
year("y1876", "1876", t_1876 - 0.05, t_heres - 0.02, "HARBOUR WORKS BEGIN")

def label(name, txt, a, b, y, size=26, bg=(0, 0, 0, 130)):
    im = ov(); d = ImageDraw.Draw(im); f = FS(size) if size < 30 else FM(size); x = (W - d.textlength(txt, font=f)) / 2
    bb = d.textbbox((x, y * SC), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 10 * SC, bb[2] + 16 * SC, bb[3] + 10 * SC), 12 * SC, fill=bg)
    d.text((x, y * SC), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)
label("rec0", "Reconstruction", 0, t_when - 0.02, 1530, 26)
label("rec1", "Reconstruction", t_when, t_heres - 0.02, 1530, 26)
label("rec2", "Reconstruction", t_l5, t_so - 0.02, 1530, 26)
label("rec3", "Reconstruction", t_but, t_starved - 0.02, 1530, 26)
label("fort", "MADRAS · BEFORE THE HARBOUR", t_when, t_then - 0.02, 420, 40)
label("mar", "MARINA BEACH · CHENNAI", t_year, t_marina2 - 0.02, 420, 44, bg=RED + (255,))
label("km", "MARINA · ABOUT 12 km", t_marina2, t_but - 0.02, 420, 46, bg=RED + (255,))
label("nor", "NORTH OF THE HARBOUR", t_but, t_pulled - 0.02, 420, 40)
label("src", "Sources: IIT Madras; Mani (2001) coastal study; Wikipedia", t_l5, t_so - 0.02, 1580, 24)
label("src2", "Photos: Unsplash (Karthick Gislen, Naveena V)", t_year, t_but - 0.02, 1580, 24)

CF = FB(76)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!,:" and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return (t < t_when - 0.05 or (t_on - 0.05 <= t < t_l5 - 0.05) or (t_so - 0.05 <= t < t_year - 0.05) or (t_pulled - 0.05 <= t < t_send - 0.05) or t >= t_follow - 0.05)
KEY = {"wall", "north.", "blocked", "south", "wider...", "marina,", "starved", "sand,"}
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

print("anchors", {k: round(v, 2) for k, v in dict(when=t_when, then=t_then, y1876=t_1876, heres=t_heres, l5=t_l5, so=t_so, year=t_year, marina2=t_marina2, but=t_but, starved=t_starved, pulled=t_pulled, send=t_send, follow=t_follow, END=END).items()})
if os.environ.get("ANCHORS"): raise SystemExit
if os.environ.get("STILLS"):
    for name, a, b in S:
        pass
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
