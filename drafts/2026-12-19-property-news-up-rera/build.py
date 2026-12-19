"""Property News (19 Dec 2026 midday, YouTube Shorts only, D127): UP-RERA, no new project until homebuyers are paid.
Explainer world (reels/_explainer), ONE accent RED, voice Tara. Map outline: @svg-maps/india (CC BY 4.0). Run: SC=2 python3 build.py"""
import os, json, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
SC = int(os.environ.get("SC", "2")); W, H, FPS = 1080 * SC, 1920 * SC, 30
RED, OFF, CHAR, DIM = (255, 75, 62), (244, 241, 234), (17, 19, 21), (150, 154, 158)
R = "/home/claude/trueyards-media/"; KIT = R + "reels/_explainer/InterDisplay-%s.otf"
def F(w, s): return ImageFont.truetype(KIT % w, int(s * SC))
ENC = "-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0"
for d in ("seg", "ov", "gfx", "sfx"): os.makedirs(d, exist_ok=True)
RAW = json.load(open("words.json"))
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))
def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(c)
def norm(s): return s.lower().strip(".,?!'…\"").replace("...", "")
NUM = [(("eighteenth", "of", "december"), "18 December"), (("ninety", "percent"), "90%")]
WORDS, i = [], 0
while i < len(RAW):
    for k, v in NUM:
        n = len(k)
        if tuple(norm(w[0]) for w in RAW[i:i + n]) == k:
            tail = RAW[i + n - 1][0]; WORDS.append([v + tail[len(tail.rstrip(".,?!")):], RAW[i][1], RAW[i + n - 1][2]]); i += n; break
    else: WORDS.append([RAW[i][0].replace("...", ""), RAW[i][1], RAW[i][2]]); i += 1
WORDS = [w for w in WORDS if w[0].strip()]
def wt(word, after=0.0):
    for w in WORDS:
        if w[1] >= after - 0.01 and norm(w[0]) == word: return w[1]
    raise SystemExit("word not found " + word)
t_that = wt("that's"); t_the = wt("the", wt("up-rera")); t_until = wt("until"); t_and = wt("and", t_until)
t_from = wt("from", t_and); t_must = wt("must"); t_other = wt("otherwise"); t_n1 = wt("no", t_other); t_n2 = wt("no", t_n1 + .1); t_n3 = wt("no", t_n2 + .1)
t_group = wt("and", t_n3); t_one = wt("one", t_group); t_for = wt("for", t_one); t_90 = wt("90%"); t_so = wt("so", t_90); t_now = wt("now", t_so)
t_send = wt("send"); t_follow = wt("follow", t_send); END = VO + 1.5
print({k: round(v, 2) for k, v in globals().items() if k.startswith("t_")}, "END", END)
if os.environ.get("ANCHORS"): raise SystemExit
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
REDO = os.environ.get("REDO", "").split(","); REUSE = os.environ.get("REUSE")
def have(n): return REUSE and n not in REDO and os.path.exists(f"seg/{n}.mp4")

def fit(img, w, h, focus=(.5, .5), box=None):
    im = img if isinstance(img, Image.Image) else Image.open(img).convert("RGB")
    if box: a, b = im.size; im = im.crop((int(a * box[0]), int(b * box[1]), int(a * box[2]), int(b * box[3])))
    r = max(w / im.width, h / im.height); im = im.resize((math.ceil(im.width * r), math.ceil(im.height * r)), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1]); return im.crop((x, y, x + w, y + h))
S = []
def vis(name, a, b, img, z0=1., z1=1.07, px=.5, py=.5, focus=(.5, .5), box=None, br=1.):
    S.append((name, a, b)); n = round((b - a) * FPS)
    if have(name): return
    im = fit(img, int(W * 1.25), int(H * 1.25), focus, box)
    if br != 1: im = ImageEnhance.Brightness(im).enhance(br)
    im.save(f"seg/{name}.png", compress_level=1)
    run(f"ffmpeg -y -loglevel error -framerate 30 -loop 1 -i seg/{name}.png -vf \"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)*{px}':y='(ih-ih/zoom)*{py}':d=1:s={W}x{H}:fps=30,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4")
def clip(name, a, b, src, ss=0., br=0.02, x=.5):
    S.append((name, a, b)); n = round((b - a) * FPS)
    if have(name): return
    run(f"ffmpeg -y -loglevel error -stream_loop 2 -ss {ss} -i {R}library/stockvideo/{src}.mp4 -vf \"scale=-2:{H}:flags=lanczos,crop={W}:{H}:(iw-{W})*{x}:0,eq=saturation=0.95:contrast=1.03:brightness={br},noise=alls=4:allf=t,format=yuv420p\" -r 30 -frames:v {n} -an {ENC} seg/{name}.mp4")
def frames(name, a, b, fn):
    S.append((name, a, b)); n = round((b - a) * FPS)
    if have(name): return
    p = subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -framerate 30 -i - {ENC} seg/{name}.mp4", shell=True, stdin=subprocess.PIPE)
    only = os.environ.get("STILLS")
    for k in range(n): p.stdin.write(fn(k / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
IM = R + "library/media/2026-12-19-midday-%d-4k.jpg"
def bgblur(img, dark, rad=14, **k):
    b = fit(img, W, H, **k).filter(ImageFilter.GaussianBlur(rad * SC)); return Image.blend(b, Image.new("RGB", (W, H), CHAR), dark)
BG1 = bgblur(IM % 1, .66); BG2 = bgblur(IM % 2, .62); BG3 = bgblur(IM % 3, .66)
def T(d, x, y, s, f, fill=OFF, anchor="la"): d.text((x * SC, y * SC), s, font=f, fill=fill, anchor=anchor)
def mix(c1, c2, p): return tuple(int(a + (b - a) * p) for a, b in zip(c1, c2))
def sp(s): return " ".join(s)

# ---- map of UP
UP = json.load(open("up.json"))
MX, MY, MW = 130, 700, 830
def pt(lon, lat): return (MX + (lon - 77.08) / (84.63 - 77.08) * MW, MY + (30.40 - lat) / (30.40 - 23.87) * UP["aspect"] * MW)
def up_fr(t):
    im = BGD.copy(); d = ImageDraw.Draw(im); p = ease(t / .7)
    poly = [((MX + x * MW) * SC, (MY + y * MW + 30 * (1 - p)) * SC) for x, y in UP["poly"]]
    d.polygon(poly, fill=mix(CHAR, (52, 57, 62), p)); k = max(2, int(len(poly) * ease(t / 1.1)))
    d.line(poly[:k], fill=RED, width=5 * SC, joint="curve")
    if t > .5: T(d, 600, 1010, sp("UTTAR PRADESH"), F("Medium", 34), (200, 203, 206), "mm")
    for j, (nm, lon, lat, dy) in enumerate((("Ghaziabad", 77.45, 28.67, -52), ("Noida", 77.39, 28.45, 26))):
        q = ease((t - .8 - .35 * j) / .35)
        if q <= 0: continue
        x, y = pt(lon, lat); r = 13 * q; rr = r + 20 * ((t * 1.3 + j * .3) % 1)
        d.ellipse([v * SC for v in (x - rr, y - rr, x + rr, y + rr)], outline=RED, width=3 * SC)
        d.ellipse([v * SC for v in (x - r, y - r, x + r, y + r)], fill=RED)
        bb = d.textbbox(((x + 60) * SC, (y + dy) * SC), nm, font=F("Black", 46))
        d.rectangle((bb[0] - 12 * SC, bb[1] - 9 * SC, bb[2] + 12 * SC, bb[3] + 9 * SC), fill=CHAR)
        T(d, x + 60, y + dy, nm, F("Black", 46))
    return im
BGD = Image.new("RGB", (W, H), CHAR)
_g = Image.radial_gradient("L").resize((int(W * 1.6), int(H * 1.3))).crop((int(W * .3), int(H * .15), int(W * .3) + W, int(H * .15) + H))
BGD = Image.composite(Image.new("RGB", (W, H), CHAR), Image.new("RGB", (W, H), (36, 39, 43)), _g.point(lambda v: min(255, int(v * 1.4))))

# ---- won but waiting
def card(d, x0, y0, x1, y1, fill=(28, 31, 35), ol=(74, 78, 83), w=2, r=24): d.rounded_rectangle([v * SC for v in (x0, y0, x1, y1)], r * SC, fill=fill, outline=ol, width=w * SC)
def wait_fr(t):
    im = BG3.copy(); d = ImageDraw.Draw(im)
    card(d, 90, 720, 990, 890); T(d, 140, 805, "Your RERA case", F("Regular", 48), anchor="lm"); T(d, 940, 805, "WON", F("Black", 60), anchor="rm")
    q = ease((t - .25) / .4)
    if q > 0:
        o = 40 * (1 - q); card(d, 90, 930 + o, 990, 1100 + o, ol=RED, w=4); T(d, 140, 1015 + o, "Your money", F("Regular", 48), anchor="lm")
        T(d, 940, 1015 + o, "PENDING" + "." * (int(t * 3) % 4), F("Black", 60), RED, "rm") if False else T(d, 940, 1015 + o, "PENDING", F("Black", 60), RED if int(t * 2.5) % 4 else (150, 60, 54), "rm")
    return im

# ---- order page (our own illustration, no seal, no number)
def order_fr(t):
    im = BG2.copy(); d = ImageDraw.Draw(im); q = ease(t / .5); o = 60 * (1 - q)
    d.rectangle([v * SC for v in (122, 662 + o, 982, 1392 + o)], fill=(8, 9, 10)); d.rectangle([v * SC for v in (110, 650 + o, 970, 1380 + o)], fill=(246, 243, 236))
    ink = (28, 30, 33); T(d, 160, 700 + o, sp("THE ORDER, IN SHORT"), F("Medium", 28), (110, 112, 115)); T(d, 160, 752 + o, "18 December 2026", F("Black", 54), ink)
    d.line([v * SC for v in (160, 840 + o, 920, 840 + o)], fill=ink, width=3 * SC)
    for k, wd in enumerate((700, 740, 620)): d.rounded_rectangle([v * SC for v in (160, 880 + k * 38 + o, 160 + wd, 894 + k * 38 + o)], 7 * SC, fill=(214, 210, 202))
    h = ease((t - HL) / .6); f = F("Black", 66)
    for k, ln in enumerate(("Clear buyers' dues", "first.")):
        y = 1020 + k * 88 + o; wd = d.textlength(ln, font=f) / SC; ph = max(0, min(1, h * 2 - k))
        if ph: d.rectangle([v * SC for v in (152, y - 6, 152 + (wd + 18) * ph, y + 78)], fill=RED)
        T(d, 160, y, ln, f, (255, 255, 255) if ph > .6 else ink)
    for k, wd in enumerate((740, 560)): d.rounded_rectangle([v * SC for v in (160, 1240 + k * 38 + o, 160 + wd, 1254 + k * 38 + o)], 7 * SC, fill=(214, 210, 202))
    return im
HL = max(.3, t_must - t_from - .1)

# ---- group companies
def grp_fr(t):
    im = BGD.copy(); d = ImageDraw.Draw(im)
    def bx(cx, cy, s, sub, p, hot):
        if p <= 0: return
        f = F("Black", 40); o = 24 * (1 - p); w_, h_ = 270, 130
        card(d, cx - w_ / 2, cy + o, cx + w_ / 2, cy + h_ + o, RED if hot else (34, 37, 41), RED if hot else (90, 94, 99), 3)
        T(d, cx, cy + 48 + o, s, f, (255, 255, 255), "mm"); T(d, cx, cy + 94 + o, sub, F("Medium", 26), (255, 225, 221) if hot else DIM, "mm")
    g = ease((t - .25) / .5)
    for cx in (200, 540, 880):
        if g > 0: y2 = 840 + 120 * g; d.line([v * SC for v in (540, 840, 540, 890)], fill=DIM, width=4 * SC); d.line([v * SC for v in (540, 890, 540 + (cx - 540) * g, 890)], fill=DIM, width=4 * SC); d.line([v * SC for v in (cx, 890, cx, 890 + 80 * g)], fill=DIM, width=4 * SC)
    bx(540, 710, "Applicant", "wants approval", ease(t / .3), t > 1.5)
    for k, cx in enumerate((200, 540, 880)): bx(cx, 970, "Company " + "ABC"[k], "dues count", ease((t - .4 - .1 * k) / .35), t > .85 + .2 * k)
    T(d, 540, 1180, "Same group, projects registered with UP-RERA", F("Medium", 32), DIM, "mm")
    return im

# ---- 90% bar
def bar_fr(t):
    im = BG1.copy(); d = ImageDraw.Draw(im); t9 = t_90 - t_one; p = .9 * ease((t - max(.2, t9 - .8)) / 1.1)
    T(d, 90, 720, sp("DUES PAID"), F("Medium", 32), DIM); T(d, 90, 770, f"{round(p * 100)}%", F("Black", 210), RED if p > .88 else OFF)
    d.rounded_rectangle([v * SC for v in (90, 1040, 990, 1120)], 16 * SC, fill=(44, 48, 52)); 
    if p > .02: d.rounded_rectangle([v * SC for v in (90, 1040, 90 + 900 * p, 1120)], 16 * SC, fill=RED)
    if p > .85:
        T(d, 90, 1160, "EXTENSION ONLY", F("Black", 52)); T(d, 90, 1226, "May be accepted. Not automatic.", F("Regular", 40), (205, 208, 211))
    return im

# ---- follow card
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA").resize((170 * SC, 170 * SC))
def follow_fr(t):
    im = BGD.copy(); d = ImageDraw.Draw(im); a = ease(t / .5); cy = int((700 + 40 * (1 - a)) * SC)
    im.paste(ICON, ((W - 170 * SC) // 2, cy - 190 * SC), ICON)
    f = F("Black", 72); tw = d.textlength("TrueYards", font=f); x = (W - tw) / 2
    d.text((x, cy), "True", font=f, fill=(255, 255, 255)); d.text((x + d.textlength("True", font=f), cy), "Yards", font=f, fill=(40, 195, 157))
    d.text((W / 2, cy + 128 * SC), sp("REAL ESTATE EXPLAINED"), font=F("Medium", 28), fill=DIM, anchor="mm")
    tap = t >= 1.35; bw, bh = 460 * SC, 116 * SC; by = cy + 200 * SC; s = 1 - .06 * math.sin(min(1, max(0, (t - 1.2) / .3)) * math.pi); w2, h2 = bw * s / 2, bh * s / 2; yc = by + bh / 2
    d.rounded_rectangle((W / 2 - w2, yc - h2, W / 2 + w2, yc + h2), 30 * SC, fill=(54, 60, 66) if tap else (0, 149, 246))
    if tap:
        d.text((W / 2 - 24 * SC, yc), "Following", font=F("Black", 50), fill=(255, 255, 255), anchor="mm"); d.line([(W / 2 + 122 * SC, yc), (W / 2 + 136 * SC, yc + 14 * SC), (W / 2 + 162 * SC, yc - 18 * SC)], fill=(255, 255, 255), width=7 * SC, joint="curve")
    else: d.text((W / 2, yc), "Follow", font=F("Black", 52), fill=(255, 255, 255), anchor="mm")
    if 1.2 < t < 2:
        r = (30 + 120 * ease((t - 1.2) / .8)) * SC; d.ellipse((W / 2 + 130 * SC - r, yc - r, W / 2 + 130 * SC + r, yc + r), outline=mix((255, 255, 255), CHAR, (t - 1.2) / .8), width=5 * SC)
    if t > 1.7:
        b = ease((t - 1.7) / .5)
        for k, (ln, ff, c) in enumerate((("Every afternoon · 1:30 pm", F("Medium", 42), OFF), ("Next: India's Hidden Maps #17,", F("Black", 40), RED), ("the Mumbai field that met the sea", F("Black", 40), RED))):
            d.text((W / 2, by + bh + (80 + k * 62 + (14 if k else 0)) * SC), ln, font=ff, fill=mix((26, 28, 31), c, b), anchor="mm")
    return im

# ---------- shots ----------
vis("a1", 0, t_that, IM % 1, 1.0, 1.07, py=.8, br=1.06)
vis("b1", t_that, t_the, IM % 2, 1.12, 1.0, py=.55, br=1.1)
frames("b2", t_the, t_until, up_fr)
clip("c1", t_until, t_and, "ty1218b-gavel-2", 1.0, x=.28)
frames("c2", t_and, t_from, wait_fr)
frames("d1", t_from, t_other, order_fr)
clip("e1", t_other, t_n2, "ty1218c-bricks-3", 1.0, .05, x=.62)
clip("e2", t_n2, t_n3, "ty1218c-concrete-1", 3.0, .0, x=.35)
clip("e3", t_n3, t_group, "ty1218c-bricks-2", 1.0, .05, x=.45)
frames("f1", t_group, t_one, grp_fr)
frames("g1", t_one, t_so, bar_fr)
vis("h1", t_so, t_now, IM % 3, 1.0, 1.05, py=.5, br=1.05)
vis("h2", t_now, t_send, IM % 3, 1.0, 1.08, py=.9, box=(.1, .42, 1, .95), br=1.05)
clip("i1", t_send, t_follow, "ty1218b-balcony-1", 6.0, .02, x=.3)
frames("k1", t_follow, END, follow_fr)

# ---------- overlays ----------
OV = []
def ov(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def add(im, name, a, b): im.save(f"ov/{name}.png", compress_level=1); OV.append((f"ov/{name}.png", a, b))
def sh(d, x, y, s, f, al=255):
    for o in (3, 6): d.text((x + o * .5 * SC, y + o * SC), s, font=f, fill=(0, 0, 0, int(105 * al / 255)))
    d.text((x, y), s, font=f, fill=OFF + (al,))
def block(im, x, y, s, f, px=16, py=10):
    d = ImageDraw.Draw(im); bb = d.textbbox((x, y), s, font=f); d.rectangle((bb[0] - px * SC, bb[1] - py * SC, bb[2] + px * SC, bb[3] + (py + 3) * SC), fill=RED + (255,)); d.text((x, y), s, font=f, fill=(255, 255, 255, 255))
def shade(al, y1, name):
    g = Image.new("L", (1, 480)); g.putdata([int(al * min(1, max(0, (y1 - v * 4) / 420))) for v in range(480)]); im = Image.new("RGBA", (W, H), (10, 12, 14, 0)); im.putalpha(g.resize((W, H))); im.save(f"ov/{name}.png", compress_level=1)
shade(190, 1000, "shade"); shade(95, 900, "shadeh")
for nm in ("b1", "c1", "e1", "e2", "e3", "h1", "h2", "i1"):
    s_ = next(x for x in S if x[0] == nm); OV.append(("ov/shade.png", s_[1], s_[2]))
OV.append(("ov/shadeh.png", 0, t_that))
# hook, on screen from frame 0
im = ov(); d = ImageDraw.Draw(im); f = F("Black", 118); sh(d, 76 * SC, 290 * SC, "Buyers", f); sh(d, 76 * SC, 416 * SC, "not paid?", f)
f2 = F("Black", 118); block(im, 92 * SC, 580 * SC, "No new", f2, 18, 14); block(im, 92 * SC, 722 * SC, "project.", f2, 18, 14); add(im, "hook", 0, t_that)
def eyebrow(n, s, a, b):
    im = ov(); d = ImageDraw.Draw(im); f = F("Medium", 28); x = 80 * SC; y = 190 * SC
    d.rectangle((x, y + 2 * SC, x + 8 * SC, y + 34 * SC), fill=RED + (255,)); x += 26 * SC
    sh(d, x, y, sp(s.upper()), f); add(im, f"eb{n}", a, b)
eyebrow(0, "Property News · UP", 0, t_that); eyebrow(1, "New order · 18 Dec 2026", t_that, t_until); eyebrow(2, "Until now", t_until, t_from)
eyebrow(3, "The new rule", t_from, t_other); eyebrow(4, "What stops", t_other, t_group); eyebrow(5, "Group companies", t_group, t_one); eyebrow(6, "The relaxation", t_one, t_so); eyebrow(7, "If you hold an order", t_so, t_send)
def fine(n, s, a, b):
    im = ov(); d = ImageDraw.Draw(im); f = F("Medium", 24); d.text((82 * SC, 1502 * SC), s, font=f, fill=(0, 0, 0, 200)); d.text((80 * SC, 1500 * SC), s, font=f, fill=(225, 226, 226, 255)); add(im, n, a, b)
fine("fi1", "Illustration", t_that, t_the); fine("fi2", "Source: The Statesman, 18 Dec 2026", t_the, t_until); fine("fi3", "Representative footage", t_until, t_and); fine("fi4", "Illustration, not the order itself. Source: The Statesman", t_from, t_other)
fine("fi5", "Representative footage. Sources: The Statesman, ThePrint", t_other, t_group); fine("fi6", "Source: Aaj Tak, 18 Dec 2026", t_group, t_so); fine("fi7", "Illustration", t_so, t_send); fine("fi8", "Sources: The Statesman, Aaj Tak, ThePrint, 18 Dec 2026", t_send, t_follow)
im = ov(); block(im, 96 * SC, 1150 * SC, "18 DEC 2026", F("Black", 104), 18, 14); add(im, "l_rera", t_that + .5, t_the)
# the three stops, stamped one by one
ROWS = ("New project", "Extension", "Plan changes"); TT = (t_n1, t_n2, t_n3, t_group)
def rows(k, name, a, b, pop=0):
    im = ov(); d = ImageDraw.Draw(im)
    for j, s in enumerate(ROWS):
        y = 800 + j * 150; hot = j < k
        d.rounded_rectangle([v * SC for v in (80, y, 1000, y + 126)], 20 * SC, fill=(17, 19, 21, 225), outline=(RED if hot else (110, 114, 118)) + (255,), width=(4 if hot else 2) * SC)
        d.text((120 * SC, (y + 63) * SC), s, font=F("Black" if hot else "Regular", 56), fill=(OFF if hot else (150, 154, 158)) + (255,), anchor="lm")
        cx, cy, r = 925, y + 63, 30 * (1 + (.5 * pop if j == k - 1 else 0))
        if hot:
            d.ellipse([v * SC for v in (cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8)], fill=RED + (255,)); q = r * .5
            for sg in (1, -1): d.line([v * SC for v in (cx - q, cy - q * sg, cx + q, cy + q * sg)], fill=(255, 255, 255, 255), width=8 * SC)
    add(im, name, a, b)
rows(0, "r0", t_other, t_n1)
for k in (1, 2, 3):
    a = TT[k - 1]; rows(k, f"r{k}a", a, a + .06, 1); rows(k, f"r{k}b", a + .06, a + .12, .4); rows(k, f"r{k}", a + .12, TT[k])
# captions: kit style, light words, one key word on a red block, band from y 290
KEY = {"up-rera", "regulator", "wait", "first", "registration", "extension", "plan", "group", "relaxation", "unpaid", "approval", "refund"}
fl, fb = F("Light", 76), F("Black", 76); ph, cur = [], []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 5 or w[0][-1:] in ".?!" or (w[0][-1:] == "," and len(cur) >= 3): ph.append(cur); cur = []
if cur: ph.append(cur)
# no orphan one-word phrases
m = []
for p in ph:
    if m and len(p) == 1 and m[-1][-1][0][-1:] not in ".?!" and len(m[-1]) < 6: m[-1] += p
    else: m.append(p)
ph = m
for pi, p in enumerate(ph):
    if p[0][1] < t_that - .05 or p[0][1] >= t_follow - .05: continue
    nxt = min(ph[pi + 1][0][1] if pi + 1 < len(ph) else VO, t_follow); tk = [w[0] for w in p]
    ki = next((j for j, s in enumerate(tk) if norm(s) in KEY or s.startswith("18 D") or s.startswith("90")), None)
    fn = [fb if j == ki else fl for j in range(len(tk))]; tmp = ImageDraw.Draw(ov()); lines, c = [], []
    for j in range(len(tk)):
        if c and sum(tmp.textlength(tk[q] + " ", font=fn[q]) for q in c + [j]) > 930 * SC: lines.append(c); c = []
        c.append(j)
    lines.append(c)
    for ti in range(len(p)):
        im = ov(); d = ImageDraw.Draw(im); y = 290 * SC
        for ln in lines:
            x = 80 * SC
            for j in ln:
                if j == ki: x += 12 * SC
                if j == ki and j <= ti: block(im, x, y, tk[j], fb, 12, 8)
                else: sh(d, x, y, tk[j], fn[j], 255 if j <= ti else 110)
                x += d.textlength(tk[j] + " ", font=fn[j]) + (12 * SC if j == ki else 0)
            y += 100 * SC
        add(im, f"c{pi:02d}_{ti}", p[ti][1], p[ti + 1][1] if ti + 1 < len(p) else nxt)

if os.environ.get("STILLS"):
    for ts in [float(x) for x in os.environ["STILLS"].split(",")]:
        s_ = next(s for s in S if s[1] <= ts < s[2]); run(f"ffmpeg -y -loglevel error -ss {min(ts - s_[1], s_[2] - s_[1] - .08):.3f} -i seg/{s_[0]}.mp4 -frames:v 1 gfx/_st.png"); im = Image.open("gfx/_st.png").convert("RGBA")
        for p, x, y in OV:
            if x <= ts < y: im.alpha_composite(Image.open(p))
        im.convert("RGB").save(f"gfx/st_{ts:05.2f}.jpg", quality=90)
    raise SystemExit
# ---------- assemble ----------
parts = []
for name, a, b in S:
    mine = [(p, max(x, a) - a, min(y, b) - a) for p, x, y in OV if x < b - .005 and y > a + .005]
    if not mine: parts.append(f"{name}.mp4"); continue
    ins = " ".join(f"-i {p}" for p, _, _ in mine); ch, last = [], "[0:v]"
    for k, (p, x, y) in enumerate(mine, 1): ch.append(f"{last}[{k}:v]overlay=0:0:enable='between(t,{x:.3f},{y - .001:.3f})'[v{k}]"); last = f"[v{k}]"
    open(f"ov/f_{name}.txt", "w").write(";".join(ch)); run(f"ffmpeg -y -loglevel error -i seg/{name}.mp4 {ins} -filter_complex_script ov/f_{name}.txt -map \"{last}\" {ENC} seg/{name}_o.mp4"); parts.append(f"{name}_o.mp4")
open("seg/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
run("cd seg && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy ../video.mp4")
run("ffmpeg -y -loglevel error -f lavfi -i \"sine=f=1800:d=0.06\" -af \"afade=t=out:st=0.01:d=0.05,volume=0.5\" sfx/tick.wav")
run("ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.35:c=pink\" -af \"highpass=f=600,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.2,volume=0.3\" sfx/whoosh.wav")
run("ffmpeg -y -loglevel error -f lavfi -i \"sine=f=62:d=0.5\" -af \"afade=t=out:st=0.05:d=0.45,volume=1.6\" sfx/boom.wav")
fx = [("whoosh", s[1] - .15) for s in S[1:]] + [("tick", t_90), ("tick", t_and + .3)] + [("boom", x) for x in (wt("no"), t_n1, t_n2, t_n3, t_follow + 1.35)]
ins = " ".join(f"-i sfx/{n}.wav" for n, _ in fx); fl_ = ";".join(f"[{k}:a]aresample=48000,adelay={int(max(0, t) * 1000)}:all=1[x{k}]" for k, (_, t) in enumerate(fx, 2))
open("ov/audio.txt", "w").write(f"[0:a]aresample=48000,apad=whole_dur={END},asplit=2[vo][vk];[1:a]aresample=48000,aloop=loop=-1:size=2e9,atrim=0:{END},volume=0.16,afade=t=out:st={END - 1.5}:d=1.5[m];[m][vk]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[md];{fl_};" + "".join(f"[x{k}]" for k in range(2, len(fx) + 2)) + f"amix=inputs={len(fx)}:normalize=0,volume=0.6[fx];[vo][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
run(f"ffmpeg -y -loglevel error -i vo.wav -i {R}library/music/A/newsroom-trap-96bpm.mp3 {ins} -filter_complex_script ov/audio.txt -map [a] -ar 48000 -c:a aac -b:a 192k mix.m4a")
run("ffmpeg -y -loglevel error -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest reel-master.mp4")
print("done", END, [(s[0], round(s[2] - s[1], 2)) for s in S])
