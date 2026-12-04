"""India's Hidden Maps #4 (4 Dec 2026 midday): Salt Lake (Bidhannagar), Kolkata, the IT hub pumped out of a river.
Faceless, look D Archive Sepia (warm black, paper cream, oxblood stamps) with series red #FF4B3E captions; voice Jessa.
Built from drafts/2026-12-03-hidden-maps-3/build.py. Run: SC=2 python3 build.py"""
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
M = R + "library/media/2026-12-04-midday-%s-4k.jpg"
UP = "/tmp/claude-0/-home-claude/8c9e8f01-cef1-5079-9ffb-976cf98c495c/scratchpad/up/"
def ST(n):
    p = UP + n + "-4k.jpg"
    return p if os.path.exists(p) else UP + n + ".png"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

NUM = {("nineteen", "sixty-two"): "1962", ("seventy",): "70", ("sixteenth",): "16"}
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
t_salt = wt("salt"); t_about = wt("about"); t_kol = wt("kolkata", t_about); t_needed = wt("needed")
t_so = wt("so", t_needed); t_1962 = wt("1962"); t_chief = wt("chief"); t_it2 = wt("it", wt("pipeline"))
t_hooghly = wt("hooghly"); t_straight = wt("straight"); t_yugo = wt("yugoslav"); t_planned = wt("planned")
t_roy2 = wt("roy", t_planned); t_town2 = wt("the", wt("july")); t_bidh = wt("bidhannagar"); t_saltg = wt("the", t_bidh + 0.1)
t_needed2 = wt("it", t_kol + 1.5); t_gone = wt("gone"); t_send = wt("send"); t_follow = wt("follow", t_send)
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

# ---------- graphic: schematic map, Kolkata, the Hooghly and the marsh to the east; phase 2 draws the pipeline ----------
import numpy as _np
_g = _np.random.default_rng(4).normal(0, 6, (H // 4, W // 4)); _yy, _xx = _np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.35 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
_base = _np.stack([(214 * _v + _g), (196 * _v + _g), (164 * _v + _g)], -1).clip(0, 255).astype("uint8")
PAPER = Image.fromarray(_base).resize((W, H), Image.BICUBIC)
def river_x(y): return W * 0.20 + 70 * SC * math.sin(y / H * 5.0) + 40 * SC * math.sin(y / H * 11)
def marsh_poly(cx, cy, s):
    pts = []
    for a in range(0, 360, 6):
        r = a * math.pi / 180; rr = (1 + 0.12 * math.sin(3 * r + 1.1) + 0.07 * math.cos(5 * r)) * s
        pts.append((cx + math.cos(r) * rr * 0.85, cy + math.sin(r) * rr * 1.15))
    return pts
def map_frame(t, phase=1):
    im = PAPER.copy(); d = ImageDraw.Draw(im)
    for k in range(-14, 15):
        d.line((W // 2 + k * 100 * SC, 0, W // 2 + k * 100 * SC, H), fill=(200, 182, 150), width=2 * SC)
        d.line((0, H // 2 + k * 100 * SC, W, H // 2 + k * 100 * SC), fill=(200, 182, 150), width=2 * SC)
    # river
    pts = [(river_x(y), y) for y in range(-40, H + 41, 20 * SC)]
    d.line(pts, fill=(96, 122, 132), width=70 * SC)
    rf = FM(34); rl = Image.new("RGBA", (700 * SC, 60 * SC), (0, 0, 0, 0)); ImageDraw.Draw(rl).text((0, 0), "HOOGHLY RIVER", font=rf, fill=(240, 236, 226, 255))
    rl = rl.rotate(80, expand=True); im.paste(rl, (int(river_x(H * 0.70) - 30 * SC), int(H * 0.52)), rl); d = ImageDraw.Draw(im)
    # city blocks east of the river
    cx, cy = W * 0.42, H * 0.47
    a0 = ease(t / 0.6)
    for k, (dx, dy) in enumerate(((-60, -200), (30, -140), (-30, -40), (60, 40), (-50, 130), (40, 210), (0, 300), (-80, -320))):
        s = 42 * SC * a0; x, y = cx + dx * SC, cy + dy * SC
        d.rectangle((x - s, y - s * 0.7, x + s, y + s * 0.7), fill=(70, 52, 40))
    f = FB(76); lab = "KOLKATA"; d.text((cx - d.textlength(lab, font=f) / 2, cy - 520 * SC), lab, font=f, fill=INK)
    # marsh to the east
    mx, my = W * 0.74, H * 0.47; b = ease((t - 0.3) / 0.6)
    if phase == 1:
        if b > 0:
            pts = marsh_poly(mx, my, 230 * SC * (0.8 + 0.2 * b)); col = (int(214 - 120 * b), int(196 - 40 * b), int(164 - 10 * b))
            d.polygon(pts, fill=col); d.line(pts + [pts[0]], fill=(60, 110, 120), width=4 * SC)
            for k in range(-6, 7):
                y = my + k * 36 * SC; d.line((mx - 120 * SC, y, mx - 60 * SC, y), fill=(200, 220, 215), width=3 * SC); d.line((mx + 20 * SC, y + 14 * SC, mx + 90 * SC, y + 14 * SC), fill=(200, 220, 215), width=3 * SC)
        c = ease((t - 0.9) / 0.5)
        if c > 0:
            f2 = FX(46); l2 = "SALT MARSH"; x2 = mx - d.textlength(l2, font=f2) / 2; y2 = my + 320 * SC
            bb = d.textbbox((x2, y2), l2, font=f2); d.rounded_rectangle((bb[0] - 14 * SC, bb[1] - 10 * SC, bb[2] + 14 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED)
            d.text((x2, y2), l2, font=f2, fill=WHITE)
            f3 = FM(30); l3 = "LAKES · FISH PONDS"; d.text((mx - d.textlength(l3, font=f3) / 2, y2 + 90 * SC), l3, font=f3, fill=INK)
    else:
        pts = marsh_poly(mx, my, 230 * SC)
        fill = ease((t - 0.45) / 0.6)
        col = (int(94 + (176 - 94) * fill), int(156 + (150 - 156) * fill), int(154 + (110 - 154) * fill))
        d.polygon(pts, fill=col); d.line(pts + [pts[0]], fill=(110, 80, 50), width=4 * SC)
        # pipeline: dashed red line from river across the city to the marsh
        x0, y0 = river_x(H * 0.40) + 30 * SC, H * 0.40; x1, y1 = mx - 120 * SC, my - 40 * SC
        p = ease(t / 0.5); n = 24
        for k in range(n):
            if k / n > p: break
            if k % 2 == 0:
                ax, ay = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n; bx, by = x0 + (x1 - x0) * (k + 1) / n, y0 + (y1 - y0) * (k + 1) / n
                d.line((ax, ay, bx, by), fill=RED, width=16 * SC)
        if p > 0.95:
            f2 = FX(44); l2 = "PIPELINE · 1962"; x2 = (x0 + x1) / 2 - d.textlength(l2, font=f2) / 2; y2 = (y0 + y1) / 2 - 150 * SC
            bb = d.textbbox((x2, y2), l2, font=f2); d.rounded_rectangle((bb[0] - 14 * SC, bb[1] - 10 * SC, bb[2] + 14 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED)
            d.text((x2, y2), l2, font=f2, fill=WHITE)
        if fill > 0.5:
            f3 = FX(46); l3 = "NEW LAND"; d.text((mx - d.textlength(l3, font=f3) / 2, my - 20 * SC), l3, font=f3, fill=WHITE, stroke_width=2 * SC, stroke_fill=INK)
    f4 = FS(26); l4 = "Schematic map, not to scale"; d.text(((W - d.textlength(l4, font=f4)) / 2, 1560 * SC), l4, font=f4, fill=(90, 70, 50))
    return im
map2 = lambda t: map_frame(t, 2)

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(ST("roof-w"), W, H, (0.6, 0.5)).filter(ImageFilter.GaussianBlur(18 * SC))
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
        for k, line in enumerate(("Every afternoon · 1:30 pm", "Next: The Chennai beach the sea did not make")):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); ff = FS(42) if k == 0 else FX(38)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 64) * SC), line, font=ff, fill=c)
    return im

# ---------- shots (none longer than about 3 s) ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_salt, M % 1, (0.5, 0.5), 1.0, 1.10, box=(0, 1500, 3072, 4600), px=0.35, py=0.55))
S.append(vis("b1", t_salt, t_about, ST("roof-v"), (0.5, 0.5), 1.0, 1.07))
c1 = mid(t_about, t_kol, 0.55)
S.append(vis("c1", t_about, c1, M % 3, (0.5, 0.5), 1.12, 1.0))
S.append(vis("c2", c1, t_kol, M % 3, (0.5, 0.5), 1.0, 1.08, box=(1200, 1600, 3072, 4200)))
S.append(frames("d1", t_kol, t_needed2, map_frame))
S.append(vis("d2", t_needed2, t_so, ST("roof-w"), (0.3, 0.5), 1.0, 1.08))
e1 = t_chief
S.append(vis("e1", t_so, e1, M % 1, (0.5, 0.5), 1.0, 1.07))
e2 = mid(e1, t_it2, 0.5)
S.append(vis("e2", e1, e2, M % 1, (0.5, 0.5), 1.08, 1.0, box=(1200, 2200, 3072, 4800), px=0.8))
S.append(vis("e3", e2, t_it2, M % 1, (0.5, 0.5), 1.0, 1.08, box=(0, 2400, 1800, 4400)))
S.append(vis("f1", t_it2, t_hooghly, M % 2, (0.5, 0.5), 1.0, 1.1, box=(300, 1200, 2900, 4300)))
S.append(vis("f2", t_hooghly, t_straight, ST("hooghly-v"), (0.5, 0.5), 1.0, 1.07, box=(0, 0, 2160, 2750)))
S.append(frames("f3", t_straight, t_yugo, map2))
S.append(vis("g1", t_yugo, t_planned, M % 4, (0.5, 0.5), 1.0, 1.08, box=(0, 900, 3072, 4600)))
S.append(vis("g2", t_planned, t_roy2, M % 4, (0.5, 0.5), 1.1, 1.0, box=(500, 1500, 2700, 3700)))
S.append(vis("h1", t_roy2, t_town2, M % 3, (0.5, 0.5), 1.0, 1.08, box=(0, 600, 2200, 3600)))
S.append(vis("h2", t_town2, t_bidh, ST("roof-v"), (0.5, 0.5), 1.1, 1.0))
S.append(vis("h3", t_bidh, t_saltg, ST("roof-w"), (0.85, 0.5), 1.0, 1.08))
S.append(vis("i1", t_saltg, t_send, ST("pano-v"), (0.5, 0.5), 1.0, 1.08))
j1 = mid(t_send, t_follow, 0.5)
S.append(vis("j1", t_send, j1, ST("roof-w"), (0.75, 0.5), 1.0, 1.08))
S.append(vis("j2", j1, t_follow, ST("hooghly-v"), (0.5, 0.5), 1.08, 1.0, box=(0, 0, 2160, 2750)))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #4"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(165 * min(1, v / 60) * max(0, 1 - max(0, v - 150) / 106)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.62))), (0, int(H * 0.06))); im.paste(Image.new("RGBA", (W, H), (20, 13, 8, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 320 * SC
    for line, hi in (("This IT hub", None), ("was pumped out", None), ("of a river.", None)):
        ff = FB(124); x = (W - d.textlength(line, font=ff)) / 2
        shadow_text(d, (x, y), line, ff, WHITE, 4); y += 150 * SC
    ff = FB(150); s = "1962"; x = (W - d.textlength(s, font=ff)) / 2; block_word(d, x, y + 20 * SC, s, ff, pad=16)
    add(im, "hook", 0, t_salt - 0.02)
hook(); tag("tag", 0, t_salt - 0.02)

def year(name, txt, a, b, sub=None, y=330):
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG(230 * s)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, WHITE, 3)
        if sub:
            fs = FM(38); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 290) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)
year("y1962", "1962", t_1962 - 0.05, t_it2 - 0.02, "16 APRIL · PIPELINE SWITCHED ON")
year("y1973", "1973", t_bidh - 0.05, t_saltg - 0.02, "RENAMED BIDHANNAGAR")

def label(name, txt, a, b, y, size=26, bg=(0, 0, 0, 130)):
    im = ov(); d = ImageDraw.Draw(im); f = FS(size) if size < 30 else FM(size); x = (W - d.textlength(txt, font=f)) / 2
    bb = d.textbbox((x, y * SC), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 10 * SC, bb[2] + 16 * SC, bb[3] + 10 * SC), 12 * SC, fill=bg)
    d.text((x, y * SC), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)
label("rec0", "Reconstruction", 0, t_salt - 0.02, 1530, 26)
label("rec1", "Reconstruction", t_about, t_kol - 0.02, 1530, 26)
label("rec2", "Reconstruction", t_so, t_hooghly - 0.02, 1530, 26)
label("rec3", "Reconstruction", t_yugo, t_town2 - 0.02, 1530, 26)
label("sl", "SALT LAKE · KOLKATA", t_salt, t_about - 0.02, 400, 46, bg=RED + (255,))
label("hr", "THE HOOGHLY · KOLKATA", t_hooghly, t_straight - 0.02, 560, 40)
label("jul", "ROY DIES · JULY 1962", t_roy2, t_town2 - 0.02, 560, 40)
label("gone", "THE SALT LAKES: GONE", t_saltg, t_send - 0.02, 420, 46, bg=RED + (255,))
label("wet", "Next door, the East Kolkata Wetlands still survive.", t_gone + 0.3, t_send - 0.02, 1580, 26)
label("src", "Sources: ORF; The Telegraph; Wikipedia", t_about, t_kol - 0.02, 1580, 24)
label("src2", "Sources: ORF; Govt of West Bengal (EKWMA). Photos: Unsplash", t_town2, t_saltg - 0.02, 1580, 24)

CF = FB(76)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!,:" and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return (t < t_salt - 0.05 or (t_kol - 0.05 <= t < t_needed2 - 0.05) or (t_straight - 0.05 <= t < t_yugo - 0.05) or t >= t_follow - 0.05)
KEY = {"river.", "marsh", "land.", "pipeline.", "silt", "gone.", "bidhannagar.", "refugees"}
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

print("anchors", {k: round(v, 2) for k, v in dict(salt=t_salt, about=t_about, kol=t_kol, so=t_so, chief=t_chief, it2=t_it2, hooghly=t_hooghly, straight=t_straight, yugo=t_yugo, planned=t_planned, roy2=t_roy2, town2=t_town2, saltg=t_saltg, send=t_send, follow=t_follow, END=END).items()})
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
