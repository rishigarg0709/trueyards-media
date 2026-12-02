"""India's Hidden Maps #2 (2 Dec 2026 midday): Connaught Place was a jackal jungle, and almost a railway station.
Faceless, look D Archive Sepia (series red #FF4B3E), voice Jessa. Word-by-word captions in series red, as in
drafts/2026-12-01-before-you-sign-1/build.py. Built from drafts/2026-12-01-hidden-maps-1/build.py.
Run from this folder: SC=2 python3 build.py"""
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK, CREAM = (255, 75, 62), (255, 255, 255), (15, 12, 10), (240, 228, 205)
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
M = R + "library/media/2026-12-02-midday-%d-4k.jpg"; ST = R + "library/stock/d1202m-%s.jpg"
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
t_today = wt("today"); t_about = wt("about", t_today); t_hund = wt("hundred"); t_where = wt("where", t_hund)
t_three = wt("three"); t_madh = wt("madhoganj"); t_clear = wt("cleared"); t_then = wt("then", t_clear)
t_new = wt("new", t_then); t_middle = wt("middle"); t_rej = wt("rejected"); t_pahar = wt("paharganj")
t_build = wt("building", t_pahar); t_1929 = wt("1929"); t_bath = wt("bath"); t_done = wt("done", t_bath); t_1933 = wt("1933")
t_send = wt("send"); t_so = t_send; t_follow = wt("follow", t_send)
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

# ---------- graphic: the circle plan, a station inside it, crossed out, moved to Paharganj ----------
import numpy as _np
_g = _np.random.default_rng(7).normal(0, 7, (H // 4, W // 4)); _yy, _xx = _np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.28 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.5) ** 2) * 2)
_base = _np.stack([(234 * _v + _g), (220 * _v + _g), (192 * _v + _g)], -1).clip(0, 255).astype("uint8")
PAPER = Image.fromarray(_base).resize((W, H), Image.BICUBIC)
def plan_frame(t, t_x, dur):
    im = PAPER.copy(); d = ImageDraw.Draw(im); cx, cy, rr = W // 2, int(H * 0.47), int(330 * SC)
    tf = FX(64); tt = "THE FIRST PLAN"; d.text(((W - d.textlength(tt, font=tf)) / 2, 250 * SC), tt, font=tf, fill=INK)
    a = ease(t / 0.9)
    # circle draws on
    d.arc((cx - rr, cy - rr, cx + rr, cy + rr), -90, -90 + 360 * a, fill=INK, width=14 * SC)
    d.arc((cx - rr * 0.62, cy - rr * 0.62, cx + rr * 0.62, cy + rr * 0.62), -90, -90 + 360 * a, fill=INK, width=8 * SC)
    for k in range(7):
        ang = math.radians(-90 + k * 360 / 7); b = ease((t - 0.3 - k * 0.06) / 0.5)
        x1, y1 = cx + math.cos(ang) * rr, cy + math.sin(ang) * rr; x2, y2 = cx + math.cos(ang) * rr * (1 + 0.55 * b), cy + math.sin(ang) * rr * (1 + 0.55 * b)
        if b > 0: d.line((x1, y1, x2, y2), fill=INK, width=9 * SC)
    # station block lands in the middle
    s = ease((t - 0.9) / 0.4)
    if s > 0:
        sw, sh = int(300 * SC * s), int(120 * SC * s)
        d.rectangle((cx - sw // 2, cy - sh // 2, cx + sw // 2, cy + sh // 2), fill=(60, 52, 44))
        for i in range(-2, 3): d.line((cx + i * 55 * SC * s, cy - sh // 2, cx + i * 55 * SC * s, cy + sh // 2), fill=(232, 218, 190), width=3 * SC)
        f = FM(40); lab = "RAILWAY STATION"; lx, ly = cx - d.textlength(lab, font=f) / 2, cy + sh // 2 + 24 * SC; bb = d.textbbox((lx, ly), lab, font=f); d.rectangle((bb[0] - 10 * SC, bb[1] - 6 * SC, bb[2] + 10 * SC, bb[3] + 8 * SC), fill=(234, 220, 192)); d.text((lx, ly), lab, font=f, fill=INK)
    if t >= t_x:  # red cross and an arrow out of the circle
        c = ease((t - t_x) / 0.35); L = 190 * SC * c
        for sg in (1, -1): d.line((cx - L, cy - sg * L * 0.6, cx + L, cy + sg * L * 0.6), fill=RED, width=22 * SC)
        e = ease((t - t_x - 0.5) / 0.6)
        if e > 0:
            ax, ay = cx + rr * 0.3, cy - rr * 0.3; bx, by = ax + (W * 0.80 - ax) * e, ay - (ay - H * 0.29) * e
            d.line((ax, ay, bx, by), fill=RED, width=12 * SC)
            if e > 0.95:
                f = FX(54); lab = "PAHARGANJ"; tx = min(W - 50 * SC - d.textlength(lab, font=f), bx - d.textlength(lab, font=f) / 2)
                bb = d.textbbox((tx, by - 90 * SC), lab, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 12 * SC, fill=RED)
                d.text((tx, by - 90 * SC), lab, font=f, fill=WHITE)
    return im

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(ST % "cp-park", W, H, (0.5, 0.5)).filter(ImageFilter.GaussianBlur(18 * SC))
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
        b = ease((t - 1.7) / 0.5)
        for k, line in enumerate(("Every afternoon · 1:30 pm", "Next: The lake Hyderabad was built around")):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); ff = FS(42) if k == 0 else FX(40)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 64) * SC), line, font=ff, fill=c)
    return im

# ---------- shots ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_today, M % 1, (0.5, 0.45), 1.0, 1.07))                                   # hero: half circle, half jungle
a2 = mid(t_today, t_about, 0.5)
S.append(vis("a2", t_today, a2, ST % "cp-circle", (0.5, 0.5), 1.08, 1.0))
S.append(vis("a3", a2, t_about, ST % "cp-park", (0.5, 0.5), 1.0, 1.07, px=0.3))
S.append(vis("a4", t_about, t_hund, ST % "cp-circle", (0.5, 0.5), 1.0, 1.08, box=(0, 0, 2932, 2600), py=0.2))
S.append(vis("b1", t_hund, t_where, M % 2, (0.5, 0.5), 1.08, 1.0))
S.append(vis("b2", t_where, t_three, M % 2, (0.5, 0.5), 1.0, 1.08, box=(0, 2300, 3072, 5504), px=0.4))
c1 = mid(t_three, t_madh, 0.9)
S.append(vis("c1", t_three, t_madh, M % 4, (0.5, 0.5), 1.0, 1.07, py=0.6))
S.append(vis("c1b", t_madh, t_clear, M % 4, (0.5, 0.5), 1.0, 1.08, box=(0, 2000, 2400, 5504), px=0.3))
S.append(vis("c2", t_clear, t_then, M % 4, (0.5, 0.5), 1.1, 1.0, box=(600, 1800, 3072, 4800)))
S.append(vis("d1", t_then, t_new, M % 3, (0.5, 0.5), 1.0, 1.08))
S.append(vis("d2", t_new, t_middle, M % 6, (0.5, 0.5), 1.0, 1.08, py=0.4))
S.append(frames("d3", t_middle, t_build, lambda t: plan_frame(t, t_rej - t_middle, t_build - t_middle)))
e1 = mid(t_build, t_bath, 0.5)
S.append(vis("e1", t_build, e1, M % 5, (0.5, 0.5), 1.0, 1.08))
S.append(vis("e1b", e1, t_bath, M % 5, (0.5, 0.5), 1.08, 1.0, box=(800, 2600, 3072, 5200)))
S.append(vis("e2", t_bath, t_done, ST % "bath-crescent", (0.5, 0.5), 1.0, 1.08, px=0.3))
S.append(vis("e3", t_done, t_so, ST % "cp-circle", (0.5, 0.5), 1.1, 1.0, py=0.3))
g1 = mid(t_send, t_follow, 0.5)
S.append(vis("g1", t_send, g1, ST % "cp-rickshaw", (0.5, 0.5), 1.0, 1.07))
S.append(vis("g2", g1, t_follow, M % 1, (0.5, 0.5), 1.1, 1.0, box=(0, 700, 3072, 4600)))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "INDIA'S HIDDEN MAPS  #2"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)

def hook():
    im = ov(); d = ImageDraw.Draw(im); f = FB(150); y = 320 * SC
    for line, hi in (("This circle", None), ("was a", None), ("jackal jungle.", True)):
        ff = f if not hi else FB(132)
        x = (W - d.textlength(line, font=ff)) / 2
        if hi: block_word(d, x, y, line, ff)
        else: shadow_text(d, (x, y), line, ff, WHITE, 4)
        y += 178 * SC
    f2 = FX(62); q = "Now: world's #9 costliest offices"; y += 40 * SC
    shadow_text(d, ((W - d.textlength(q, font=f2)) / 2, y), q, f2, WHITE, 3)
    add(im, "hook", 0, t_today - 0.02)
hook(); tag("tag", 0, t_today - 0.02)

def stat():  # money proof, rupees (CBRE 2019, approx.)
    for i, s in enumerate((1.3, 1.1, 1.0)):
        im = ov(); g = Image.new("L", (1, 256)); g.putdata([int(190 * max(0, 1 - abs(v - 110) / 140)) for v in range(256)])
        mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.62))), (0, 0)); im.paste(Image.new("RGBA", (W, H), (8, 6, 4, 255)), (0, 0), mk); d = ImageDraw.Draw(im); f = FB(170 * s); txt = "₹10,000"
        x = (W - d.textlength(txt, font=f)) / 2; y = 380 * SC; block_word(d, x, y, txt, f, pad=16)
        f2 = FX(56); s2 = "per sq ft, every year"; shadow_text(d, ((W - d.textlength(s2, font=f2)) / 2, y + 250 * SC), s2, f2, WHITE, 3)
        f3 = FM(30); s3 = "#9 IN THE WORLD · CBRE 2019 · APPROX."; shadow_text(d, ((W - d.textlength(s3, font=f3)) / 2, y + 340 * SC), s3, f3, CREAM, 2)
        add(im, f"stat{i}", t_about + i * 0.05, t_about + (i + 1) * 0.05 if i < 2 else t_hund - 0.02)
stat()

def year(name, txt, a, b, sub=None, y=330):
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); f = FG(230 * s)
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, CREAM, 3)
        if sub:
            fs = FM(38); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 290) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=WHITE + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)
year("y1929", "1929", t_1929 - 0.05, t_bath - 0.02, "ARCHITECT: ROBERT TOR RUSSELL")
year("y1933", "1933", t_1933 - 0.05, t_so - 0.02, "CONNAUGHT PLACE COMPLETED")

# three villages tick in as spoken; captions off here
VILL = ["Madhoganj", "Jaisinghpura", "Raja ka Bazaar"]
def villages():
    starts = [t_madh, wt("jaisingh", t_madh), wt("raja", t_madh)]
    for j in range(3):
        im = ov(); d = ImageDraw.Draw(im); y = 560 * SC
        for i in range(j + 1):
            x = 90 * SC; num = f"{i + 1}"
            d.rounded_rectangle((x, y + 4 * SC, x + 76 * SC, y + 80 * SC), 12 * SC, fill=(RED if i == j else (40, 32, 26)) + (235,))
            d.text((x + 38 * SC - d.textlength(num, font=FM(44)) / 2, y + 14 * SC), num, font=FM(44), fill=WHITE + (255,))
            shadow_text(d, (x + 100 * SC, y), VILL[i], FX(66), WHITE if i == j else CREAM, 3)
            y += 112 * SC
        add(im, f"vil{j}", starts[j], starts[j + 1] if j < 2 else t_clear - 0.02)
villages()

def label(name, txt, a, b, y, size=26):
    im = ov(); d = ImageDraw.Draw(im); f = FS(size); x = (W - d.textlength(txt, font=f)) / 2
    bb = d.textbbox((x, y * SC), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 10 * SC, bb[2] + 16 * SC, bb[3] + 10 * SC), 12 * SC, fill=(0, 0, 0, 130))
    d.text((x, y * SC), txt, font=f, fill=WHITE + (255,)); add(im, name, a, b)
label("cp", "CONNAUGHT PLACE · NEW DELHI", t_today + 0.1, t_about - 0.02, 560, 40)
label("ridge", "THE RIDGE · KIKAR TREES AND JACKALS", t_hund + 0.1, t_three - 0.02, 560, 38)
label("kb", "RELOCATED TO KAROL BAGH", t_clear + 0.1, t_then - 0.02, 560, 40)
label("bath", "ROYAL CRESCENT · BATH, ENGLAND", t_bath, t_done - 0.02, 560, 40)
label("src", "Sources: CBRE 2019, Wikipedia, The Tribune", t_about, t_hund - 0.02, 1540, 24)
label("src2", "Sources: Wikipedia, The Tribune. Photos: Unsplash", t_build, t_so - 0.02, 1540, 24)

# captions: phrases of up to 4 words, spoken word in series red; off during hook, stat, villages, plan graphic, follow card
CF = FB(76)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!," and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return (t < t_today - 0.05 or (t_about - 0.05 <= t < t_hund - 0.05) or (t_madh - 0.05 <= t < t_clear - 0.05)
                     or (t_rej - 0.05 <= t < t_build - 0.05) or t >= t_follow - 0.05)
KEY = {"jackals.", "jackals", "jungle", "ninth", "station", "rejected...", "circle.", "cleared,", "bath,"}
for pi, ph in enumerate(phr):
    if skip(ph[0][1]): continue
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else VO
    t_end = min(nxt, max(ph[-1][2] + 0.12, min(nxt, ph[-1][2] + 0.35)))
    toks = [w[0].replace("...", "") for w in ph]
    send = ph[0][1] >= t_send - 0.05; plan = t_middle - 0.05 <= ph[0][1] < t_build
    for ti in range(len(ph)):
        a = ph[ti][1]; b = ph[ti + 1][1] if ti + 1 < len(ph) else t_end
        if skip(a): continue
        im = ov(); d = ImageDraw.Draw(im); lines, c2 = [], []
        for t_ in toks:
            if c2 and d.textlength(" ".join(c2 + [t_]), font=CF) > 900 * SC: lines.append(c2); c2 = []
            c2.append(t_)
        lines.append(c2); lh = 96 * SC; yc = 1080 if send else (1500 if plan else 1180)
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

if os.environ.get("STILLS"):
    print("anchors", dict(today=t_today, about=t_about, hund=t_hund, three=t_three, then=t_then, middle=t_middle, rej=t_rej, build=t_build, so=t_so, send=t_send, follow=t_follow, END=END))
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
