"""Evening 16 Dec 2026 (news take-over of the evening slot): Delhi circle rates up 20%.
D128: Hinglish, Rishi's cloned voice, explainer world (reels/_explainer), ONE accent TEAL (evening slot, not a disasters reel).
Format C (money maths with a twist). Faceless (D127).
Run: python3 build.py   (STILLS=1.0,5.0 for check frames)"""
import os, sys, json, subprocess, math
R = "/home/claude/trueyards-media/"
sys.path.insert(0, R + "reels/_explainer")
from explainer import *  # noqa
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ACC = "teal"; A = ACCENTS[ACC]; INKA = INK_ON[ACC]
ENC2 = "-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -r 30 -g 60"
for d in ("seg", "ov", "gfx", "sfx"): os.makedirs(d, exist_ok=True)
TAKE = os.environ.get("TAKE", "t1"); SPEED = float(os.environ.get("SPEED", "1.05"))
VO_SRC = R + f"library/media/2026-12-16-evening-vo-{TAKE}.mp3"
AL = json.load(open(R + f"library/media/2026-12-16-evening-vo-{TAKE}.align.json"))

# ---------- words from character alignment ----------
ch, st, en = AL["characters"], AL["character_start_times_seconds"], AL["character_end_times_seconds"]
RAW, cur, t0 = [], "", None
for c, a, b in zip(ch, st, en):
    if c.isspace():
        if cur: RAW.append([cur, t0 / SPEED, last / SPEED]); cur = ""
        continue
    if not cur: t0 = a
    cur += c; last = b
if cur: RAW.append([cur, t0 / SPEED, last / SPEED])
RAW = [[w.replace("[short", "").replace("pause]", ""), a, b] for w, a, b in RAW]
RAW = [w for w in RAW if w[0].strip()]
run(f"ffmpeg -y -loglevel error -i {VO_SRC} -af atempo={SPEED} -ar 48000 vo.wav")
VO = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 vo.wav", shell=True))

def norm(s): return s.lower().strip(".,?!'…\":").replace("...", "")
NUM = [(("twenty", "fourteen"), "2014"), (("twenty", "percent"), "20%"), (("ten", "percent"), "10%"), (("six", "percent"), "6%"),
       (("one", "percent"), "1%"), (("four", "percent"), "4%"), (("chhiyaalis", "lakh"), "₹46 lakh"),
       (("saadhe", "pachpan", "lakh"), "₹55.5 lakh"), (("painsath", "hazaar", "rupaye"), "₹65,000"), (("gyaarah", "lakh"), "₹11 lakh"),
       (("sau", "square", "metre"), "100 sq m"), (("six", "nahi"), "6 nahi"), (("six", "mahine"), "6 mahine")]
WORDS, i = [], 0
while i < len(RAW):
    hit = False
    for k, v in NUM:
        n = len(k)
        if tuple(norm(w[0]) for w in RAW[i:i + n]) == k:
            tail = RAW[i + n - 1][0].replace("...", ""); p = tail[len(tail.rstrip(".,?!:")):]
            WORDS.append([v + p, RAW[i][1], RAW[i + n - 1][2]]); i += n; hit = True; break
    if not hit: WORDS.append([RAW[i][0].replace("...", ""), RAW[i][1], RAW[i][2]]); i += 1
WORDS = [w for w in WORDS if w[0].strip()]

def wt(word, after=0.0, end=False):
    for w in WORDS:
        if w[1] >= after - 0.01 and norm(w[0]).startswith(word.lower()): return w[2] if end else w[1]
    raise SystemExit("word not found " + word)

t_kal = wt("kal"); t_colony = wt("colony"); t_aapko = wt("aapko"); t_maan = wt("maan")
t_uski = wt("uski"); t_6p = wt("6%"); t_aur = wt("aur", t_6p); t_twist = wt("twist"); t_abhi = wt("abhi", t_twist)
t_delhi2 = wt("delhi", t_abhi); t_aapki = wt("aapki", t_delhi2); t_ty = wt("trueyards", t_aapki)
t_65 = wt("₹65,000"); t_11 = wt("₹11"); t_4p = wt("4%")
END = max(VO, t_ty) + 1.2
print("anchors", dict(kal=t_kal, colony=t_colony, aapko=t_aapko, maan=t_maan, uski=t_uski, p6=t_6p, aur=t_aur, twist=t_twist,
                      abhi=t_abhi, delhi2=t_delhi2, aapki=t_aapki, ty=t_ty, END=END))

# ---------- sources ----------
SV = R + "library/stockvideo/%s.mp4"; IM = R + "library/media/2026-12-16-evening-%d-4k.jpg"
def stock(name, alt):
    return ("v", SV % name) if os.path.exists(SV % name) else ("i", alt)

def fit(img, w, h, focus=(0.5, 0.5), zoom=1.0):
    im = img if isinstance(img, Image.Image) else Image.open(img).convert("RGB")
    iw, ih = im.size; r = max(w / iw, h / ih) * zoom; nw, nh = int(iw * r), int(ih * r)
    im = im.resize((nw, nh), Image.LANCZOS); x = int((nw - w) * focus[0]); y = int((nh - h) * focus[1])
    return im.crop((x, y, x + w, y + h))

S = []
def seg_video(name, a, b, src, ss=0.0, grade=grade_warm, bright=1.0):
    n = b - a
    vf = (f"scale=-2:1920,crop=1080:1920,{grade},eq=brightness={bright - 1:.2f},{grain_filter(5)},fps=30,"
          f"zoompan=z='1.0+0.05*on/{max(1, int(n * 30))}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p")
    dur = float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {src}", shell=True))
    loop = "-stream_loop -1 " if dur < ss + n else ""
    run(f"ffmpeg -y -loglevel error {loop}-ss {ss} -i {src} -t {n:.3f} -vf \"{vf}\" -an {ENC2} seg/{name}.mp4")
    S.append((name, a, b))

def seg_image(name, a, b, img, z0=1.0, z1=1.07, py=0.5, enh=1.0):
    n = round((b - a) * FPS); p = f"seg/{name}.png"
    im = fit(img, int(W * 1.25), int(H * 1.25))
    if enh != 1.0: im = ImageEnhance.Brightness(im).enhance(enh)
    im.save(p)
    zp = f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)*0.5':y='(ih-ih/zoom)*{py}':d=1:s={W}x{H}:fps={FPS}"
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -loop 1 -i {p} -vf \"{zp},format=yuv420p\" -frames:v {n} {ENC2} seg/{name}.mp4")
    S.append((name, a, b))

def seg_src(name, a, b, src, ss=0.0, grade=grade_warm, enh=1.0):
    kind, path = src
    if kind == "v": seg_video(name, a, b, path, ss, grade, enh)
    else: seg_image(name, a, b, path, enh=enh)

def seg_frames(name, a, b, fn):
    n = round((b - a) * FPS); d = f"gfx/{name}"; subprocess.run(f"rm -rf {d}", shell=True); os.makedirs(d)
    for k in range(n): fn(k / FPS).convert("RGB").save(f"{d}/{k:04d}.jpg", quality=92)
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {d}/%04d.jpg {ENC2} seg/{name}.mp4"); S.append((name, a, b))

BASE = dark_bg()
def big_center(d, txt, y, size, weight="Black", fill=OFF, block=False):
    f = F(weight, size); w = d.textlength(txt, font=f); x = (W - w) / 2
    if block:
        bb = d.textbbox((x, y), txt, font=f); d.rectangle((bb[0] - 18, bb[1] - 14, bb[2] + 18, bb[3] + 16), fill=A)
        d.text((x, y), txt, font=f, fill=INKA)
    else: d.text((x, y), txt, font=f, fill=fill)

# graphic 1: category table A..H, +20% / +10%
CATS = [("A", "₹7,74,000", "₹9,28,800"), ("B", "₹2,45,520", "₹2,94,624"), ("C", "₹1,59,840", "₹1,91,808"), ("D", "₹1,27,680", "₹1,53,216"),
        ("E", "₹70,080", "₹84,096"), ("F", "₹56,640", "₹67,968"), ("G", "₹46,200", "₹55,440"), ("H", "₹23,280", "₹25,608")]
def table_fr(t):
    im = BASE.copy(); d = ImageDraw.Draw(im); f, fb = F("Regular", 40), F("Black", 40)
    d.text((80, 620), "  ".join("CATEGORY") + "        " + " ".join("PER SQ M"), font=F("Medium", 24), fill=DIM)
    for k, (c, old, new) in enumerate(CATS):
        p = ease((t - 0.12 * k) / 0.4)
        if p <= 0: continue
        y = 680 + k * 86 + int(30 * (1 - p)); al = int(255 * p)
        d.text((80, y), c, font=fb, fill=OFF + (al,) if False else OFF)
        d.text((180, y), old, font=f, fill=DIM); d.text((470, y), "→  " + new, font=f, fill=OFF)
        tag = "+10%" if c == "H" else "+20%"
        if t > 1.2 + 0.05 * k:
            bb = d.textbbox((850, y), tag, font=fb); d.rectangle((bb[0] - 12, bb[1] - 8, bb[2] + 12, bb[3] + 10), fill=A if c != "H" else (60, 64, 68))
            d.text((850, y), tag, font=fb, fill=INKA if c != "H" else OFF)
    d.text((80, 1400), "Residential land, Delhi. Approved 15 Dec 2026. Applies once notified.", font=F("Regular", 26), fill=DIM)
    return im

# graphic 2: deal price vs circle rate -> whichever is higher
def bars_fr(t):
    im = BASE.copy(); d = ImageDraw.Draw(im); f = F("Medium", 30)
    p1, p2 = ease(t / 0.8), ease((t - 0.4) / 0.9)
    d.text((120, 700), " ".join("DEAL PRICE"), font=f, fill=DIM)
    d.rectangle((120, 750, 120 + int(560 * p1), 840), fill=(70, 74, 78))
    d.text((120, 900), " ".join("CIRCLE RATE"), font=f, fill=OFF if t > 1.4 else DIM)
    d.rectangle((120, 950, 120 + int(820 * p2), 1040), fill=A if t > 1.4 else (70, 74, 78))
    if t > 1.4:
        a = ease((t - 1.4) / 0.4); big_center(d, "JO ZYADA HO", 1120 + int(20 * (1 - a)), 70, block=True)
        d.text((120, 1290), "Stamp duty and registration are charged on the higher value.", font=F("Regular", 28), fill=DIM)
    return im

# graphic 3: counter 46.2 lakh -> 55.44 lakh
def counter_fr(t):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    d.text((80, 640), " ".join("100 SQ M PLOT · CATEGORY G"), font=F("Medium", 26), fill=DIM)
    d.text((80, 700), " ".join("CIRCLE VALUE, LAND ONLY"), font=F("Medium", 26), fill=DIM)
    big_center(d, "₹46.2 lakh", 820, 110, "Light", DIM)
    p = ease((t - 0.5) / 1.4); v = 46.2 + (55.44 - 46.2) * p
    d.line((540, 980, 540, 1040), fill=DIM, width=4)
    big_center(d, f"₹{v:.2f} lakh", 1070, 140, "Black", OFF)
    if p > 0.98:
        f = F("Black", 70); bb = d.textbbox((80, 1270), "+20%", font=f); d.rectangle((bb[0] - 16, bb[1] - 12, bb[2] + 16, bb[3] + 14), fill=A)
        d.text((80, 1270), "+20%", font=f, fill=INKA)
    return im

# graphic 4: twist, women 4%
def twist_fr(t):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    d.text((80, 640), " ".join("STAMP DUTY IN DELHI"), font=F("Medium", 26), fill=DIM)
    a = ease(t / 0.5); d.text((120, 760), "Purush", font=F("Regular", 60), fill=OFF); d.text((700, 740), "6%", font=F("Light", 100), fill=DIM)
    if t > 0.6:
        b = ease((t - 0.6) / 0.5); d.text((120, 940 + int(20 * (1 - b))), "Mahila", font=F("Regular", 60), fill=OFF)
        bb = d.textbbox((700, 920), "4%", font=F("Black", 100)); d.rectangle((bb[0] - 16, bb[1] - 12, bb[2] + 16, bb[3] + 14), fill=A)
        d.text((700, 920), "4%", font=F("Black", 100), fill=INKA)
    if t > 1.4: d.text((120, 1140), "Category G: +₹36,960 stamp duty, not +₹55,440", font=F("Regular", 28), fill=DIM)
    d.text((120, 1300), "Plus 1% registration fee for everyone.", font=F("Regular", 28), fill=DIM)
    return im

# graphic 5: question, which category is your colony
def ask_fr(t):
    im = BASE.copy(); d = ImageDraw.Draw(im); f = F("Black", 96)
    for k, c in enumerate("ABCDEFGH"):
        p = ease((t - 0.08 * k) / 0.35); x = 120 + (k % 4) * 225; y = 760 + (k // 4) * 230 + int(30 * (1 - p))
        lit = int(t * 4) % 8 == k
        d.rounded_rectangle((x, y, x + 180, y + 180), 22, outline=A if lit else (70, 74, 78), width=5, fill=(30, 33, 37))
        w = d.textlength(c, font=f); d.text((x + (180 - w) / 2, y + 28), c, font=f, fill=A if lit else OFF)
    return im

# follow card (D128: voiced outro over the animated card; next episode on the card only)
ICON = Image.open(R + "library/brand/trueyards-icon.png").convert("RGBA")
NEXT = ("Har shaam · 6 pm", "Kal: Billion Dollar Property")
def follow_fr(t):
    im = BASE.copy(); d = ImageDraw.Draw(im); a = ease(t / 0.5); cy = int(700 + 40 * (1 - a))
    ic = ICON.resize((170, 170)); im.paste(ic, ((W - 170) // 2, cy - 190), ic)
    f = F("Black", 72); t1, t2 = "True", "Yards"; tw = d.textlength(t1 + t2, font=f); x = (W - tw) / 2
    d.text((x, cy), t1, font=f, fill=OFF); d.text((x + d.textlength(t1, font=f), cy), t2, font=f, fill=A)
    sf = F("Medium", 28); s = " ".join("REAL ESTATE EXPLAINED"); d.text(((W - d.textlength(s, font=sf)) / 2, cy + 110), s, font=sf, fill=DIM)
    tapped = t >= 1.35; bw, bh = 460, 116; bx, by = (W - bw) // 2, cy + 200
    sc = 1.0 - 0.06 * math.sin(min(1, max(0, (t - 1.2) / 0.3)) * math.pi); w2, h2 = int(bw * sc), int(bh * sc)
    bx2, by2 = bx + (bw - w2) // 2, by + (bh - h2) // 2
    d.rounded_rectangle((bx2, by2, bx2 + w2, by2 + h2), 30, fill=(54, 60, 66) if tapped else (0, 149, 246))
    tx = "Following  ✓" if tapped else "Follow"; tf = F("Black", 50)
    d.text((bx2 + (w2 - d.textlength(tx, font=tf)) / 2, by2 + (h2 - 62) / 2), tx, font=tf, fill=(255, 255, 255))
    if t > 1.7:
        b = ease((t - 1.7) / 0.5)
        for k, line in enumerate(NEXT):
            c = tuple(int(v * b) for v in (OFF if k == 0 else A)); ff = F("Medium", 42) if k == 0 else F("Black", 40)
            d.text(((W - d.textlength(line, font=ff)) / 2, by + bh + 60 + k * 70), line, font=ff, fill=c)
    return im

# ---------- shots ----------
SIGN = stock("ty1216e-sign-2", IM % 1); DEL1 = stock("ty1216e-delhi-1", IM % 2); DEL2 = stock("ty1216e-delhi-2", IM % 2)
STR1 = stock("ty1216e-street-1", IM % 2); STR2 = stock("ty1216e-street-2", IM % 2); AER = stock("ty1216e-aerial-1", IM % 4)
FARM = stock("ty1216e-farm-1", IM % 4)
mid = lambda a, b, f=0.5: a + (b - a) * f
HOOK_SRC = ("i", IM % 1) if os.environ.get("HOOKIMG") else SIGN
seg_src("a1", 0, t_kal, HOOK_SRC, enh=float(os.environ.get("HB", "1.0")))
seg_src("b1", t_kal, mid(t_kal, t_colony), DEL1, 2.0)
seg_src("b2", mid(t_kal, t_colony), t_colony, DEL2, 1.0)
seg_frames("c1", t_colony, t_aapko, table_fr)
seg_frames("d1", t_aapko, t_maan, bars_fr)
seg_image("e1", t_maan, t_uski, IM % 2, 1.0, 1.08)
seg_frames("f1", t_uski, t_6p, counter_fr)
seg_image("g1", t_6p, t_aur, IM % 3, 1.04, 1.12)
seg_src("h1", t_aur, t_twist, stock("ty1216e-delhi-3", IM % 2), 2.0)
seg_frames("i1", t_twist, t_abhi, twist_fr)
seg_image("j1", t_abhi, t_delhi2, IM % 4, 1.0, 1.07)
seg_src("k1", t_delhi2, t_aapki, DEL1, 16.0)
seg_frames("l1", t_aapki, t_ty, ask_fr)
seg_frames("m1", t_ty, END, follow_fr)

# ---------- overlays ----------
OV = []
def add(path, a, b): OV.append((path, a, b))
def small(name, txt, a, b, y=1180, size=22):
    im = blank(); d = ImageDraw.Draw(im); f = F("Medium", size); txt = txt.upper(); x = 80
    d.text((x + 2, y + 2), txt, font=f, fill=(0, 0, 0, 190)); d.text((x, y), txt, font=f, fill=OFF + (235,))
    p = f"ov/{name}.png"; im.save(p); add(p, a, b)
def label(name, txt, a, b, y=1000, size=64):
    im = blank(); d = ImageDraw.Draw(im); f = F("Black", size); x = 80
    bb = d.textbbox((x, y), txt, font=f); sh = blank(); ImageDraw.Draw(sh).rectangle((bb[0] - 16, bb[1] - 12, bb[2] + 16, bb[3] + 14), fill=(0, 0, 0, 130))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
    d.rectangle((bb[0] - 16, bb[1] - 12, bb[2] + 16, bb[3] + 14), fill=A); d.text((x, y), txt, font=f, fill=INKA)
    p = f"ov/{name}.png"; im.save(p); add(p, a, b)

# soft dark gradient behind the top text band on footage shots (readability), under every other overlay
sh_ = blank(); g = Image.new("L", (1, 900)); g.putdata([int(165 * (1 - max(0, (v - 520) / 380))) for v in range(900)])
m = Image.new("L", (W, H), 0); m.paste(g.resize((W, 900)), (0, 0)); sh_ = Image.new("RGBA", (W, H), (10, 12, 14, 0)); sh_.putalpha(m)
sh_.save("ov/shade.png")
for nm in ("a1", "b1", "b2", "e1", "g1", "h1", "j1", "k1"):
    s_ = next(x for x in S if x[0] == nm); add("ov/shade.png", s_[1], s_[2])
# frame 0 hook over bright footage
add(hook(["Delhi mein registry", "ab [mehengi]."], ACC, "ov/hook.png", y=330, size=110), 0, t_kal - 0.02)
add(eyebrow(1, 5, "Property News · Delhi", ACC, "ov/eb0.png"), 0, t_kal - 0.02)
# eyebrows per point
EB = [(t_kal, t_aapko, 1, "Circle rates · 2014 → 2026"), (t_aapko, t_maan, 2, "Jo zyada ho"), (t_maan, t_aur, 3, "Property math · Category G"),
      (t_aur, t_twist, 4, "Category A"), (t_twist, t_abhi, 5, "Twist")]
for a, b, i, lab in EB: add(eyebrow(i, 5, lab, ACC, f"ov/eb{i}.png"), a, b - 0.02)
# tracker (running total, Property Math style) from the plot example to the twist
TR = ["Circle value", "Stamp 6%", "Registry 1%", "Extra"]
add(tracker(TR, 0, (), ACC, "ov/tr0.png", "Category G", ["₹55.44L", "—", "—", "—"]), t_uski, t_6p)
add(tracker(TR, 3, (0, 1, 2), ACC, "ov/tr1.png", "Category G", ["₹55.44L", "+₹55,440", "+₹9,240", "+₹64,680"]), t_6p, t_aur)
label("l2014", "2014 → 2026", mid(t_kal, t_colony, 0.35), t_colony - 0.02)
label("lplot", "100 SQ M · CAT G", t_maan + 0.3, t_uski - 0.02)
label("l65", "+₹64,700", t_65 - 0.05, t_aur - 0.02, 1050, 110)
label("l11", "CATEGORY A: +₹10.8 LAKH", t_11 - 0.1, t_twist - 0.02, 1050, 62)
label("lint", "INTERIM · 6 MAHINE MEIN COLONY-WISE RATES", t_abhi + 0.2, t_delhi2 - 0.02, 1050, 40)
small("fine", "Illustration: land only, male buyer, deal at circle rate", t_aapko, t_twist - 0.02, 1560)
small("farm", "Agricultural land: ₹53 lakh → ₹2 crore an acre", t_abhi + 0.2, t_delhi2 - 0.02, 1150, 28)
small("src", "Sources: Business Standard, PTI, Business Today · Delhi Revenue Dept · TrueYards", t_delhi2, t_ty - 0.02, 1600, 18)

# spoken captions (top band), skip the hook (already on screen) and the outro (card)
KEY = {"mehengi", "2014", "20%", "10%", "zyada", "₹55.5", "₹65,000", "₹11", "4%", "interim", "bhejo", "category"}
CW = [w for w in WORDS if w[1] >= t_kal - 0.05 and w[1] < t_ty - 0.05]
CW = [[w[0], w[1], w[2]] for w in CW]
caps = captions(CW, KEY, ACC, band="top", out_dir="ov/cap", size=70, t_end=t_ty - 0.02)
# keep caption above graphic zone: shift on dark-world shots is not needed (graphics start at y 620)
OV += caps

if os.environ.get("STILLS"):
    for ts in [float(x) for x in os.environ["STILLS"].split(",")]:
        sh = next(s for s in S if s[1] <= ts < s[2])
        run(f"ffmpeg -y -loglevel error -ss {ts - sh[1]:.3f} -i seg/{sh[0]}.mp4 -frames:v 1 gfx/_st.png")
        im = Image.open("gfx/_st.png").convert("RGBA")
        for p, x, y in OV:
            if x <= ts < y: im.alpha_composite(Image.open(p))
        im.convert("RGB").save(f"st_{ts:05.2f}.jpg", quality=88)
    raise SystemExit

# ---------- assemble ----------
parts = []
for name, a, b in S:
    mine = [(p, max(x, a) - a, min(y, b) - a) for p, x, y in OV if x < b and y > a]
    if not mine: parts.append(f"seg/{name}.mp4"); continue
    ins = " ".join(f"-i {p}" for p, _, _ in mine); chn, lastv = [], "[0:v]"
    for k, (p, x, y) in enumerate(mine, 1):
        chn.append(f"{lastv}[{k}:v]overlay=0:0:enable='between(t,{x:.3f},{y - 0.001:.3f})'[v{k}]"); lastv = f"[v{k}]"
    open(f"ov/f_{name}.txt", "w").write(";".join(chn))
    run(f"ffmpeg -y -loglevel error -i seg/{name}.mp4 {ins} -filter_complex_script ov/f_{name}.txt -map \"{lastv}\" {ENC2} seg/{name}_o.mp4")
    parts.append(f"seg/{name}_o.mp4")
open("seg/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
run("cd seg && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy ../video.mp4")
# sound: voice, 99 BPM bed ducked under it, tick on tracker and labels, whoosh on cuts
tick, whoosh = sfx("sfx")
cuts = [s[1] for s in S[1:]]; ticks = [t_6p, t_65, t_11, t_4p, mid(t_kal, t_colony, 0.35)]
ins = f"-i vo.wav -i {R}library/music/E/minimal-electronic-99bpm-bk.mp3 " + " ".join(f"-i {whoosh}" for _ in cuts) + " " + " ".join(f"-i {tick}" for _ in ticks)
fx = []; k = 2
for c in cuts: fx.append(f"[{k}:a]adelay={int(max(0, c - 0.15) * 1000)}|{int(max(0, c - 0.15) * 1000)}[x{k}]"); k += 1
for c in ticks: fx.append(f"[{k}:a]adelay={int(c * 1000)}|{int(c * 1000)}[x{k}]"); k += 1
xs = "".join(f"[x{j}]" for j in range(2, k))
flt = (f"[0:a]apad=whole_dur={END},asplit=2[vo][vk];[1:a]aloop=loop=-1:size=2e9,atrim=0:{END},volume=0.15,afade=t=out:st={END - 1.5}:d=1.5[m];"
       f"[m][vk]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[md];" + ";".join(fx) + ";"
       f"{xs}amix=inputs={k - 2}:normalize=0,volume=0.6[fx];"
       f"[vo][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
open("ov/audio.txt", "w").write(flt)
run(f"ffmpeg -y -loglevel error {ins} -filter_complex_script ov/audio.txt -map [a] -ar 48000 -c:a aac -b:a 192k mix.m4a")
run("ffmpeg -y -loglevel error -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest reel-master.mp4")
print("done", END, [(s[0], round(s[2] - s[1], 2)) for s in S])
