"""Property News #1 (4 Dec 2026 midday, news desk plan): RBI raises the repo rate by 50 bps to 6%, what it does to a home loan EMI.
Faceless, look E Blueprint (ink #0C2340, cyan line work) with the Property News series yellow #FFD23F for captions and stamps; voice Tara.
Built from drafts/2026-12-04-hidden-maps-4/build.py. Run: SC=2 python3 build.py"""
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, WHITE, INK, CREAM = (255, 210, 63), (255, 255, 255), (12, 35, 64), (226, 236, 246)
CY = (79, 209, 255); YK = (26, 20, 0)
R = "/home/claude/trueyards-media/"
FR = R + "scripts/reel/fonts/"
GL = "/mnt/skills/examples/canvas-design/canvas-fonts/Gloock-Regular.ttf"
def font(p, s): return ImageFont.truetype(p, int(s * SC))
FB = lambda s: font(FR + "InterDisplay-Black.otf", s)
FX = lambda s: font(FR + "InterDisplay-ExtraBold.otf", s)
FS = lambda s: font(FR + "Inter-SemiBold.otf", s)
FM = lambda s: font(FR + "IBMPlexMono-Bold.ttf", s)
FG = lambda s: font(FR + "InterDisplay-Black.otf", s)
ENC = "-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0"
for d in ("seg", "ov", "gfx"): os.makedirs(d, exist_ok=True)
M = R + "library/media/2026-12-04-midday-%s-4k.jpg"
RAW = json.load(open("words.json")); REDO = os.environ.get('REDO', '').split(',')
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

NUM = {("december", "fourth"): "4 December", ("forty-one", "thousand", "eight", "hundred", "rupees"): "₹41,800", ("forty-three", "thousand", "four", "hundred"): "₹43,400",
       ("eight", "and", "a", "half", "percent"): "8.5%", ("five", "point", "two", "five"): "5.25%", ("five", "point", "five"): "5.5%",
       ("half", "a", "percent"): "0.5%", ("six", "percent"): "6%", ("eight", "percent"): "8%", ("fifty", "lakh"): "₹50 lakh",
       ("twenty", "years"): "20 years", ("sixteen", "hundred"): "₹1,600", ("twenty-six",): "26"}
WORDS = []; i = 0
while i < len(RAW):
    done = False
    for k, v in NUM.items():
        n = len(k); seg = [w[0].lower().strip(".,?!:") for w in RAW[i:i + n]]
        if tuple(seg) == k:
            tail = RAW[i + n - 1][0]; punct = tail[len(tail.rstrip(".,?!:")):]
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
t_this = wt("on"); t_half = wt("0.5%"); t_thats = wt("that's"); t_oct = wt("in", t_thats); t_most = wt("most")
t_so = wt("so", t_most); t_take = wt("take"); t_emi = wt("emi", t_take); t_at85 = wt("at", t_emi); t_thats2 = wt("that's", t_at85)
t_every = wt("every", t_thats2); t_or = wt("or", t_every); t_adds = wt("quietly", t_or); t_why = wt("why"); t_infl = wt("inflation")
t_send = wt("send"); t_follow = wt("follow", t_send)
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

# ---------- graphics on blueprint ink ----------
import numpy as _np
_g = _np.random.default_rng(5).normal(0, 4, (H // 4, W // 4)); _yy, _xx = _np.mgrid[0:H // 4, 0:W // 4]
_v = 1 - 0.35 * (((_xx / (W / 4) - 0.5) ** 2 + (_yy / (H / 4) - 0.45) ** 2) * 2)
_base = _np.stack([(14 * _v + _g), (40 * _v + _g), (74 * _v + _g)], -1).clip(0, 255).astype("uint8")
DARK = Image.fromarray(_base).resize((W, H), Image.BICUBIC)
def grid(d):
    for k in range(-14, 15):
        d.line((W // 2 + k * 90 * SC, 0, W // 2 + k * 90 * SC, H), fill=(28, 62, 100), width=2 * SC)
        d.line((0, H // 2 + k * 90 * SC, W, H // 2 + k * 90 * SC), fill=(28, 62, 100), width=2 * SC)
def ctext(d, y, s, f, fill): d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=fill)
def boxed(d, cx, y, s, f, bg, fg, pad=22):
    x = cx - d.textlength(s, font=f) / 2; bb = d.textbbox((x, y), s, font=f); p = pad * SC
    d.rounded_rectangle((bb[0] - p, bb[1] - p, bb[2] + p, bb[3] + p), 18 * SC, fill=bg); d.text((x, y), s, font=f, fill=fg)
def link_frame(t):
    im = DARK.copy(); d = ImageDraw.Draw(im); grid(d)
    a = ease(t / 0.4); cx = W // 2
    if a > 0: d.rounded_rectangle((cx - 300 * SC, 380 * SC, cx + 300 * SC, 600 * SC), 26 * SC, outline=CY, width=6 * SC)
    ctext(d, 420 * SC, "REPO RATE", FM(40), CY); ctext(d, 470 * SC, "6%", FB(96), WHITE)
    b = ease((t - 0.5) / 0.7)
    if b > 0:
        y0, y1 = 600 * SC, 600 * SC + 400 * SC * b
        d.line((cx, y0, cx, y1), fill=RED, width=12 * SC)
        if b > 0.95: d.polygon([(cx - 30 * SC, y1 - 10 * SC), (cx + 30 * SC, y1 - 10 * SC), (cx, y1 + 34 * SC)], fill=RED)
    c = ease((t - 1.2) / 0.5)
    if c > 0:
        d.rounded_rectangle((cx - 380 * SC, 1040 * SC, cx + 380 * SC, 1290 * SC), 26 * SC, fill=CREAM)
        ctext(d, 1075 * SC, "YOUR FLOATING", FX(54), INK); ctext(d, 1150 * SC, "HOME LOAN", FB(80), INK)
    e = ease((t - 1.8) / 0.5)
    if e > 0: ctext(d, 1340 * SC, "Bank loans linked to an external", FS(32), CREAM); ctext(d, 1385 * SC, "benchmark since 1 Oct 2019 (RBI)", FS(32), CREAM)
    return im
def emi_frame(t, stage=1):
    im = DARK.copy(); d = ImageDraw.Draw(im); grid(d); cx = W // 2
    ctext(d, 330 * SC, "₹50 LAKH · 20 YEARS", FX(64), WHITE)
    ctext(d, 410 * SC, "Illustration, full pass-through", FS(30), CREAM)
    a = ease(t / 0.4) if stage == 1 else 1
    if a > 0:
        d.rounded_rectangle((120 * SC, 520 * SC, W - 120 * SC, 760 * SC), 24 * SC, outline=CREAM, width=4 * SC)
        d.text((170 * SC, 545 * SC), "AT 8%", font=FM(44), fill=CREAM); v = int(41822 * a) if stage == 1 else 41822
        s = "EMI ₹{:,}".format(v); f = FB(92); d.text((170 * SC, 620 * SC), s, font=f, fill=WHITE)
    if stage == 2:
        b = ease(t / 0.4)
        d.rounded_rectangle((120 * SC, 820 * SC, W - 120 * SC, 1060 * SC), 24 * SC, outline=CY, width=6 * SC)
        d.text((170 * SC, 845 * SC), "AT 8.5%", font=FM(44), fill=CY); s = "EMI ₹43,391"; d.text((170 * SC, 920 * SC), s, font=FB(92), fill=WHITE)
        c = ease((t - 0.5) / 0.4)
        if c > 0: boxed(d, cx, 1160 * SC, "+₹1,569 / MONTH", FB(100), RED, YK)
    return im
emi2 = lambda t: emi_frame(t, 2)

# ---------- follow card ----------
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
BG_END = fit(M % 6, W, H, (0.4, 0.5)).filter(ImageFilter.GaussianBlur(18 * SC))
BG_END = Image.blend(BG_END, Image.new("RGB", (W, H), (6, 14, 26)), 0.62)
def follow_frame(t):
    im = BG_END.copy(); d = ImageDraw.Draw(im); a = ease(t / 0.5); cy = int((700 + 40 * (1 - a)) * SC)
    ic = ICON.resize((170 * SC, 170 * SC)); im.paste(ic, ((W - 170 * SC) // 2, cy - 190 * SC), ic)
    f = FB(72); t1, t2 = "True", "Yards"; tw = d.textlength(t1 + t2, font=f); x = (W - tw) / 2
    d.text((x, cy), t1, font=f, fill=WHITE); d.text((x + d.textlength(t1, font=f), cy), t2, font=f, fill=(40, 195, 157))
    sf = FM(30); st = "PROPERTY NEWS"; d.text(((W - d.textlength(st, font=sf)) / 2, cy + 110 * SC), st, font=sf, fill=RED)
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
        for k, line in enumerate(("Real estate news, explained the same day", "Next Hidden Maps: The Chennai beach the sea did not make")):
            c = tuple(int(v * b) for v in ((235, 230, 220) if k == 0 else RED)); ff = FS(42) if k == 0 else FX(34)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + (60 + k * 64) * SC), line, font=ff, fill=c)
    return im

# ---------- shots ----------
mid = lambda a, b, f=0.5: a + (b - a) * f
S = []
S.append(vis("a1", 0, t_this, M % 6, (0.5, 0.5), 1.0, 1.06, box=(0, 600, 3072, 5000), px=0.35))
S.append(vis("b1", t_this, t_half, M % 6, (0.5, 0.5), 1.1, 1.0, box=(1200, 800, 3072, 4200)))
S.append(vis("b2", t_half, t_thats, M % 10, (0.5, 0.5), 1.0, 1.08))
S.append(vis("c1", t_thats, t_oct, M % 7, (0.5, 0.5), 1.0, 1.08))
c2 = mid(t_oct, t_most)
S.append(vis("c2", t_oct, c2, M % 7, (0.5, 0.5), 1.08, 1.0, box=(300, 1200, 3072, 4600)))
S.append(vis("c3", c2, t_most, M % 10, (0.5, 0.5), 1.0, 1.08, box=(0, 1500, 3072, 5504)))
S.append(frames("d1", t_most, t_so, link_frame))
d2 = mid(t_so, t_take)
S.append(vis("d2", t_so, d2, M % 8, (0.5, 0.5), 1.0, 1.08))
S.append(vis("d3", d2, t_take, M % 8, (0.5, 0.5), 1.08, 1.0, box=(0, 0, 2400, 3600)))
S.append(vis("e0", t_take, t_emi, M % 8, (0.5, 0.5), 1.0, 1.1, box=(800, 1800, 3072, 4400)))
S.append(frames("e1", t_emi, t_at85, emi_frame))
e2 = mid(t_at85, t_thats2)
S.append(vis("e2", t_at85, e2, M % 8, (0.5, 0.5), 1.0, 1.1, box=(1400, 2300, 3072, 4000)))
S.append(vis("e2b", e2, t_thats2, M % 6, (0.5, 0.5), 1.1, 1.0, box=(0, 1000, 2000, 4000)))
S.append(frames("e3", t_thats2, t_or, emi2))
S.append(vis("f1", t_or, t_adds, M % 9, (0.5, 0.5), 1.0, 1.07))
S.append(vis("f2", t_adds, t_why, M % 9, (0.5, 0.5), 1.1, 1.0, box=(600, 800, 3072, 4000)))
S.append(vis("g0", t_why, t_infl, M % 10, (0.5, 0.5), 1.0, 1.06))
S.append(vis("g1", t_infl, t_send, M % 10, (0.5, 0.5), 1.1, 1.0, box=(1000, 1000, 3072, 4600)))
S.append(vis("h1", t_send, t_follow, M % 6, (0.5, 0.5), 1.08, 1.0))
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
    im = ov(); d = ImageDraw.Draw(im); f = FM(36); txt = "PROPERTY NEWS  #1 · RBI · 4 DEC"; x, y = 60 * SC, 200 * SC
    bb = d.textbbox((x, y), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 12 * SC, bb[2] + 16 * SC, bb[3] + 14 * SC), 10 * SC, fill=RED + (255,))
    d.text((x, y), txt, font=f, fill=YK + (255,)); add(im, name, a, b)
def block_word(dr, x, y, txt, f, bg=RED, fg=YK, pad=14):
    bb = dr.textbbox((x, y), txt, font=f); p = pad * SC
    dr.rounded_rectangle((bb[0] - p, bb[1] - p, bb[2] + p, bb[3] + p + 4 * SC), 18 * SC, fill=bg + (255,))
    dr.text((x, y), txt, font=f, fill=fg + (255,))
def hook():
    im = ov()
    g = Image.new("L", (1, 256)); g.putdata([int(150 * min(1, v / 60) * max(0, 1 - max(0, v - 150) / 106)) for v in range(256)])
    mk = Image.new("L", (W, H), 0); mk.paste(g.resize((W, int(H * 0.60))), (0, int(H * 0.06))); im.paste(Image.new("RGBA", (W, H), (6, 14, 26, 255)), (0, 0), mk)
    d = ImageDraw.Draw(im); y = 320 * SC
    for line in ("Your home loan", "EMI is rising.", "Again."):
        ff = FB(124); x = (W - d.textlength(line, font=ff)) / 2
        if line == "Again.": block_word(d, x, y, line, ff, pad=16)
        else: shadow_text(d, (x, y), line, ff, WHITE, 4)
        y += 160 * SC
    ff = FB(110); s = "REPO 6%"; x = (W - d.textlength(s, font=ff)) / 2; shadow_text(d, (x, y + 20 * SC), s, ff, CY, 4)
    add(im, "hook", 0, t_this - 0.02)
hook(); tag("tag", 0, t_this - 0.02)
def year(name, txt, a, b, sub=None, y=330):
    for i, s in enumerate((1.35, 1.12, 1.0)):
        im = ov(); d = ImageDraw.Draw(im); base = 200
        while d.textlength(txt, font=FG(base)) > W - 140 * SC: base -= 6
        f = FG(base * s if s == 1.0 else min(base * s, base * (W - 40 * SC) / d.textlength(txt, font=FG(base))))
        x = (W - d.textlength(txt, font=f)) / 2; shadow_text(d, (x, y * SC), txt, f, WHITE, 3)
        if sub:
            fs = FM(38); bb = d.textbbox((0, 0), sub, font=fs); sx = (W - (bb[2] - bb[0])) / 2; sy = (y + 270) * SC
            d.rounded_rectangle((sx - 18 * SC, sy - 12 * SC, sx + bb[2] - bb[0] + 18 * SC, sy + bb[3] + 16 * SC), 10 * SC, fill=RED + (255,))
            d.text((sx, sy), sub, font=fs, fill=YK + (255,))
        add(im, f"{name}{i}", a + i * 0.05, a + (i + 1) * 0.05 if i < 2 else b)
year("r6", "5.5% → 6%", t_half - 0.05, t_thats - 0.02, "REPO RATE · 4 DEC 2026")
year("r2", "HIKE #2", t_thats - 0.05, t_oct - 0.02, "IN A ROW")
year("roct", "5.25% → 5.5%", t_oct - 0.05, t_most - 0.02, "OCTOBER 2026")
year("e85", "₹43,391", t_at85 - 0.05, t_thats2 - 0.02, "EMI AT 8.5%")
year("p26", "+26 EMIs", t_adds - 0.05, t_why - 0.02, "SAME EMI, LONGER LOAN")
year("cpi", "6.09%", t_infl - 0.05, t_send - 0.02, "CPI INFLATION, OCT > 6% LIMIT")
def label(name, txt, a, b, y, size=26, bg=(0, 0, 0, 130), fg=WHITE):
    im = ov(); d = ImageDraw.Draw(im); f = FS(size) if size < 30 else FM(size); x = (W - d.textlength(txt, font=f)) / 2
    bb = d.textbbox((x, y * SC), txt, font=f); d.rounded_rectangle((bb[0] - 16 * SC, bb[1] - 10 * SC, bb[2] + 16 * SC, bb[3] + 10 * SC), 12 * SC, fill=bg)
    d.text((x, y * SC), txt, font=f, fill=fg + (255,)); add(im, name, a, b)
label("il0", "Illustration", 0, t_most - 0.02, 1530, 26)
label("il1", "Illustration", t_so, t_take - 0.02, 1530, 26)
label("il2", "Illustration", t_at85, t_thats2 - 0.02, 1530, 26)
label("il3", "Illustration", t_or, t_follow - 0.02, 1530, 26)
label("reset", "AT YOUR NEXT RESET", t_so, t_take - 0.02, 400, 46, bg=RED + (255,), fg=YK)
label("src", "Sources: Business Standard; Upstox; Business Upturn (4 Dec 2026)", t_this, t_most - 0.02, 1580, 24)
label("l50", "₹50 LAKH · 20 YEARS · 8%", t_take, t_emi - 0.02, 420, 46, bg=RED + (255,), fg=YK)
label("src2", "EMI: our calculation, example rates. Education only, not financial advice.", t_take, t_why - 0.02, 1580, 22)

CF = FB(76)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 4 or (w[0][-1] in ".?!,:" and len(cur) >= 2) or w[0].endswith(("?", ".")): phr.append(cur); cur = []
if cur: phr.append(cur)
def skip(t): return (t < t_this - 0.05 or (t_most - 0.05 <= t < t_so - 0.05) or (t_emi - 0.05 <= t < t_at85 - 0.05) or (t_thats2 - 0.05 <= t < t_or - 0.05) or t >= t_follow - 0.05)
KEY = {"again.", "repo", "reset.", "inflation"}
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

print("anchors", {k: round(v, 2) for k, v in dict(this=t_this, half=t_half, thats=t_thats, oct=t_oct, most=t_most, so=t_so, take=t_take, at85=t_at85, thats2=t_thats2, or_=t_or, adds=t_adds, why=t_why, send=t_send, follow=t_follow, END=END).items()})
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
