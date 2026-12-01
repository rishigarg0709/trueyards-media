"""India's Hidden Maps #1 (1 Dec 2026 midday): Mumbai was seven islands.
Faceless, look D Archive Sepia, voice Tara. Word-by-word captions in series red (#FF4B3E), as in
drafts/2026-12-01-before-you-sign-1/build.py. Renders at SC=2 (2160x3840). Overlays are applied per segment
to keep memory low at 4K. Run from this folder: SC=2 python3 build.py"""
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK, CREAM = (255, 75, 62), (255, 255, 255), (15, 12, 10), (240, 228, 205)
R = "/home/claude/trueyards-media/"
FI = "/usr/share/fonts/opentype/inter/"; FR = R + "scripts/reel/fonts/"
GL = "/mnt/skills/examples/canvas-design/canvas-fonts/Gloock-Regular.ttf"
def font(p, s): return ImageFont.truetype(p, int(s * SC))
FB = lambda s: font(FR + "InterDisplay-Black.otf", s)
FX = lambda s: font(FR + "InterDisplay-ExtraBold.otf", s)
FS = lambda s: font(FR + "Inter-SemiBold.otf", s)
FM = lambda s: font(FR + "IBMPlexMono-Bold.ttf", s)
FG = lambda s: font(GL, s)
ENC = "-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0"
for d in ("seg", "ov", "gfx"): os.makedirs(d, exist_ok=True)
M = R + "library/media/2026-12-01-midday-%d-4k.jpg"; ST = R + "library/stock/d1201m-%s.jpg"
WORDS = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(c)

def wt(word, after=0.0, end=False):
    for w in WORDS:
        if w[1] >= after - 0.01 and w[0].lower().strip(".,?!'").startswith(word.lower()): return w[2] if end else w[1]
    raise SystemExit("word not found " + word)

# ---------- anchors ----------
t_where = wt("where"); t_col = wt("colaba"); t_1661 = wt("1661"); t_betw = wt("between")
t_worst = wt("worst") - 0.15; t_1782 = wt("1782") - 0.1; t_1784 = wt("1784", t_1782 + 1) - 0.1
t_sea = wt("sea", t_1784 + 1); t_1845 = wt("1845") - 0.1; t_mum = wt("mumbai", t_1845 + 1)
t_making = wt("it", t_mum + 1); t_send = wt("send"); t_follow = wt("follow", t_send)
END = VO + 1.6

# ---------- images ----------
def fit(img, w, h, focus=(0.5, 0.5), zoom=1.0, box=None):
    im = Image.open(img).convert("RGB")
    if box: im = im.crop(box)
    iw, ih = im.size; r = max(w / iw, h / ih) * zoom
    nw, nh = int(iw * r), int(ih * r); im = im.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus[0]); y = int((nh - h) * focus[1]); return im.crop((x, y, x + w, y + h))

def grade(im, k=0.0):
    """light warm sepia on real photos (k 0 to 1)"""
    if k <= 0: return im
    g = im.convert("L").convert("RGB"); sep = Image.merge("RGB", [p.point(lambda v, a=a: min(255, int(v * a))) for p, a in zip(g.split(), (1.07, 0.98, 0.84))])
    return Image.blend(im, sep, k)

def vis(name, t0, t1, img, focus=(0.5, 0.5), z0=1.0, z1=1.07, zoom=1.0, box=None, sepia=0.0, px=0.5, py=0.5):
    n = round((t1 - t0) * FPS); bw, bh = int(W * 1.3), int(H * 1.3)
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    p = f"seg/{name}.png"; grade(fit(img, bw, bh, focus, zoom, box), sepia).save(p)
    zp = (f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)*{px}':y='(ih-ih/zoom)*{py}':d=1:s={W}x{H}:fps={FPS}")
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -loop 1 -i {p} -vf \"{zp},format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4")
    return [name, t0, t1]

def frames(name, t0, t1, fn):
    n = round((t1 - t0) * FPS); d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    if os.environ.get('REUSE') and os.path.exists(f'seg/{name}.mp4') and name not in REDO: return [name, t0, t1]
    for i in range(n): fn(i / FPS).save(f"{d}/{i:04d}.jpg", quality=92)
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {d}/%04d.jpg {ENC} seg/{name}.mp4"); return [name, t0, t1]

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

# ---------- graphics: seven islands merge into one (on old paper) ----------
PAPER = fit(M % 2, W, H, (0.5, 0.5), 1.0, box=(250, 1300, 2900, 4300))
ISL = [(0.50, 0.80, 52), (0.43, 0.72, 34), (0.55, 0.64, 70), (0.66, 0.53, 48), (0.56, 0.43, 66), (0.40, 0.36, 50), (0.46, 0.24, 58)]
NAMES = ["Colaba", "Old Woman's Island", "Bombay", "Mazagaon", "Parel", "Worli", "Mahim"]
def merge_frame(t, dur):
    p = ease((t - 0.4) / max(0.5, dur - 1.6))
    im = PAPER.copy().convert("RGB"); im = Image.blend(im, Image.new("RGB", (W, H), (226, 210, 180)), 0.35)
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    cx0, cy0 = 0.52, 0.53
    for x, y, r in ISL:
        x2 = x + (cx0 - x) * p * 0.35; y2 = y + (cy0 - y) * p * 0.18; rr = r * (0.85 + 1.55 * p) * SC
        d.ellipse((x2 * W - rr, (0.04 + y2 * 0.68) * H - rr * 1.25, x2 * W + rr, (0.04 + y2 * 0.68) * H + rr * 1.25), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(22 * SC)).point(lambda v: 255 if v > 110 else 0)
    im.paste(Image.new("RGB", (W, H), RED), (0, 0), m.point(lambda v: 95 if v else 0))
    edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(7))
    im.paste(Image.new("RGB", (W, H), RED), (0, 0), edge)
    dr = ImageDraw.Draw(im)
    a = FB(190); n = 7 if p < 0.5 else 1; txt = f"{n}"
    lab = "ISLANDS" if n > 1 else "CITY"
    dr.text((70 * SC, 210 * SC), txt, font=a, fill=RED, stroke_width=4 * SC, stroke_fill=(255, 255, 255))
    dr.text((70 * SC + dr.textlength(txt, font=a) + 24 * SC, 330 * SC), lab, font=FM(52), fill=INK)
    return im

# ---------- follow card (full frame) ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(ST % "marine-drive-sunset", W, H, (0.5, 0.5)).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (10, 9, 7)), 0.62)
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
        b = ease((t - 1.7) / 0.5); f2 = FS(42)
        for k, line in enumerate(("Every afternoon · 1:30 pm", "Next: Why Connaught Place is a perfect circle")):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); ff = f2 if k == 0 else FX(40)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 64) * SC), line, font=ff, fill=c)
    return im

# ---------- shots (a new visual every 1.5 to 3 s) ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_where - 0.05, ST % "marine-drive-day", (0.5, 0.55), 1.0, 1.06, sepia=0.0))
S.append(vis("a2", t_where - 0.05, t_col, M % 1, (0.5, 0.5), 1.10, 1.0))                      # pull-out: the city as seven islands
c1 = mid(t_col, t_1661, 0.5)
S.append(vis("b1", t_col, c1, M % 2, (0.5, 0.5), 1.0, 1.06))                                  # the map, whole
S.append(vis("b2", c1, t_1661, M % 2, (0.5, 0.5), 1.0, 1.08, box=(500, 1500, 3072, 4400), px=0.7, py=0.3))
S.append(vis("c1", t_1661, t_betw, M % 2, (0.5, 0.5), 1.04, 1.0, box=(300, 2400, 2400, 4200), px=0.2))
d1 = mid(t_betw, t_worst, 0.55)
S.append(vis("d1", t_betw, d1, M % 4, (0.5, 0.5), 1.08, 1.0))
S.append(vis("d2", d1, t_worst, M % 4, (0.5, 0.5), 1.0, 1.08, box=(1300, 2500, 3072, 4000), px=0.6))
S.append(vis("e1", t_worst, t_1782, M % 5, (0.5, 0.5), 1.0, 1.08, py=0.4))                   # the gap and the water
f1 = mid(t_1782, t_1784, 0.5)
S.append(vis("f1", t_1782, f1, M % 3, (0.5, 0.5), 1.0, 1.06, px=0.8))
S.append(vis("f2", f1, t_1784, M % 3, (0.5, 0.5), 1.0, 1.08, box=(200, 2600, 2700, 4600), px=0.4))
S.append(vis("g1", t_1784, t_sea, M % 3, (0.5, 0.5), 1.08, 1.0, box=(400, 1200, 3072, 3600)))
g2 = mid(t_sea, t_1845, 0.5)
S.append(vis("g2", t_sea, g2, M % 5, (0.5, 0.5), 1.0, 1.07, box=(0, 1500, 3072, 4200), px=0.3))
S.append(vis("g3", g2, t_1845, M % 5, (0.5, 0.5), 1.08, 1.0, box=(1200, 2000, 3072, 3600), px=0.7))
S.append(frames("h1", t_1845, t_mum, lambda t: merge_frame(t, t_mum - t_1845)))
S.append(vis("i1", t_mum, t_making, ST % "mumbai-road-aerial", (0.5, 0.5), 1.0, 1.07))
S.append(vis("i2", t_making, t_send, ST % "bmc-building", (0.5, 0.5), 1.0, 1.06, py=0.2))
S.append(vis("j1", t_send, t_follow, ST % "marine-drive-day", (0.5, 0.8), 1.08, 1.0, zoom=1.25, sepia=0.0))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #1"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov(); d = ImageDraw.Draw(im); f = FB(158); y = 330 * SC
    for line, hi in (("Mumbai was", None), ("7 islands.", "7 islands.")):
        x = (W - d.textlength(line, font=f)) / 2
        if hi: block_word(d, x, y, line, f)
        else: shadow_text(d, (x, y), line, f, WHITE, 4)
        y += 190 * SC
    f2 = FB(84); q = "Where's the sea?"; y += 30 * SC
    shadow_text(d, ((W - d.textlength(q, font=f2)) / 2, y), q, f2, WHITE, 3)
    add(im, "hook", 0, t_col - 0.02)
hook(); tag("tag", 0, t_col - 0.02)

def year(name, txt, a, b, sub=None, y=330):
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG(230 * s / 1.0)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, CREAM, 3)
        if sub:
            fs = FM(38); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 290) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)
year("y1661", "1661", t_1661, t_betw - 0.02, "A ROYAL WEDDING DOWRY")
year("y1782", "1782", t_1782, t_1784 - 0.02, "GOVERNOR HORNBY'S WALL")
year("y1784", "1784", t_1784, t_sea, "HORNBY VELLARD")
year("y1845", "1845", t_1845 + 0.05, t_mum - 0.02, "SEVEN ISLANDS. ONE CITY.", y=1230)

# the seven names tick in as spoken (B section); captions are off here
def names():
    idxs = [i for i, w in enumerate(WORDS) if t_col - 0.01 <= w[1] < t_1661 - 0.01]
    starts = []; k = 0
    for nm in NAMES:
        first = nm.split()[0].lower().strip("'s")
        while k < len(idxs) and not WORDS[idxs[k]][0].lower().startswith(first[:4]): k += 1
        starts.append(WORDS[idxs[k]][1] if k < len(idxs) else t_1661); k += 1
    for j in range(7):
        im = ov(); d = ImageDraw.Draw(im); y = 560 * SC
        for i in range(j + 1):
            f = FX(64); num = f"{i + 1}"; x = 90 * SC
            d.rounded_rectangle((x, y + 4 * SC, x + 76 * SC, y + 80 * SC), 12 * SC, fill=(RED if i == j else (40, 32, 26)) + (235,))
            d.text((x + 38 * SC - d.textlength(num, font=FM(44)) / 2, y + 14 * SC), num, font=FM(44), fill=WHITE + (255,))
            shadow_text(d, (x + 100 * SC, y), NAMES[i], f, WHITE if i == j else CREAM, 3)
            y += 108 * SC
        add(im, f"names{j}", starts[j], starts[j + 1] if j < 6 else t_1661 - 0.02)
names()

def label(name, txt, a, b, y, size=26):
    im = ov(); d = ImageDraw.Draw(im); f = FS(size); x = (W - d.textlength(txt, font=f)) / 2
    bb = d.textbbox((x, y * SC), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 10 * SC, bb[2] + 16 * SC, bb[3] + 10 * SC), 12 * SC, fill=(0, 0, 0, 130))
    d.text((x, y * SC), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)
label("breach", "THE GREAT BREACH · WORLI", t_worst + 0.2, t_1782 - 0.02, 560, 40)
label("src", "Sources: Hornby Vellard records, TIFR Bombay history", t_1782, t_1845 - 0.02, 1540, 24)
label("cred", "Photos: Unsplash", t_mum, t_send - 0.02, 1540, 22)

# captions: phrases of up to 4 words, the spoken word in series red; off during the hook, names and follow card
CF = FB(76)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!," and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return t < t_col - 0.05 or (t_col - 0.05 <= t < t_1661 - 0.05) or (t_1845 - 0.05 <= t < t_mum - 0.05) or t >= t_follow - 0.05
KEY = {"land.", "land", "one.", "seven", "sea", "breach,", "wall", "dowry.", "tide."}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0].replace("...", "").replace("[pause]", "") for w in ph]
    send = ph[0][1] >= t_send - 0.05
    for ti in range(len(ph)):
        a = ph[ti][1]; b = ph[ti + 1][1] if ti + 1 < len(ph) else t_end
        if skip(a): continue
        im = ov(); d = ImageDraw.Draw(im); lines, c2 = [], []
        for t_ in toks:
            if c2 and d.textlength(" ".join(c2 + [t_]), font=CF) > 900 * SC: lines.append(c2); c2 = []
            c2.append(t_)
        lines.append(c2); lh = 96 * SC; y = (1180 if not send else 1080) * SC - lh * len(lines) / 2; idx = 0
        for ln in lines:
            x = (W - d.textlength(" ".join(ln), font=CF)) / 2
            for t_ in ln:
                act = idx == ti
                if act and (t_.lower() in KEY or any(ch.isdigit() for ch in t_)): block_word(d, x, y, t_, CF, pad=10)
                else: shadow_text(d, (x, y), t_, CF, RED if act else WHITE, 3)
                x += d.textlength(t_ + " ", font=CF); idx += 1
            y += lh
        add(im, f"c{pi:03d}_{ti}", a, b)

# ---------- assemble: overlay per segment, then concat ----------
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
