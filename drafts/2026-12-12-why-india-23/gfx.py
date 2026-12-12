"""Animated graphics for Why India Looks Like This #23 (railway colonies). Each writes gfx/<name>.mp4 at 30 fps.
Usage: python3 gfx.py <name> [<name> ...]   (timings from hits.json when present)"""
import os, subprocess, math, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/usr/share/fonts/opentype/inter/"; PM = "/home/claude/trueyards-media/scripts/reel/fonts/IBMPlexMono-Bold.ttf"
M = "/home/claude/trueyards-media/library/media/"; ST = "/home/claude/trueyards-media/library/stock/"
def font(n, s): return ImageFont.truetype(F + n, s)
TEAL = (40, 195, 157); INK = (15, 26, 23); OFF = (244, 241, 236); GREY = (160, 158, 152); WHITE = (255, 255, 255); LINE = (60, 62, 60)
ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def write(name, fn, dur):
    d = f"gfx/{name}"; os.makedirs(d, exist_ok=True); n = int(dur * 30)
    for i in range(n): fn(i / 30).convert("RGB").save(f"{d}/{i:04d}.jpg", quality=92)
    subprocess.run(f"ffmpeg -y -loglevel error -framerate 30 -i {d}/%04d.jpg {ENC} gfx/{name}.tmp.mp4 && mv gfx/{name}.tmp.mp4 gfx/{name}.mp4", shell=True, check=True)

_cache = {}
def src(p):
    if p not in _cache: _cache[p] = Image.open(p).convert("RGB")
    return _cache[p]
def crop(p, w, h, cx, cy, z):
    """crop the image around centre (cx, cy) in 0..1 at zoom z (1 = cover)."""
    im = src(p); iw, ih = im.size; r = max(w / iw, h / ih) * z
    cw, ch = w / r, h / r; x = min(max(cx * iw - cw / 2, 0), iw - cw); y = min(max(cy * ih - ch / 2, 0), ih - ch)
    return im.resize((w, h), Image.LANCZOS, box=(x, y, x + cw, y + ch))

def chip(d, x, y, txt, f, fill=TEAL, col=INK, pad=(18, 10)):
    bb = d.textbbox((x, y), txt, font=f)
    d.rounded_rectangle((bb[0] - pad[0], bb[1] - pad[1], bb[2] + pad[0], bb[3] + pad[1] + 4), 14, fill=fill)
    d.text((x, y), txt, font=f, fill=col)

def smallcaps(d, txt, y, W, size=24, col=(235, 240, 245)):
    f = ImageFont.truetype(PM, size); txt = txt.upper(); x = (W - d.textlength(txt, font=f)) / 2
    if col[0] > 150:
        for o in ((0, 2), (2, 2)): d.text((x + o[0], y + o[1]), txt, font=f, fill=(0, 0, 0))
    d.text((x, y), txt, font=f, fill=col)

# 1) split top for the hook: real row of quarters (or generated hero), cut at 1.5 s to the same quarter by the palms
HERO = os.environ.get("HERO", M + "2026-12-12-evening-1-4k.jpg"); HFOC = tuple(float(v) for v in os.environ.get("HFOC", "0.5,0.5").split(","))
def hooktop(dur=6.0, W=1080, H=1120):
    def fr(t):
        if t < 1.5:
            im = crop(HERO, W, H, HFOC[0], HFOC[1], 1.05 + 0.10 * t / 1.5)
            if "adra" in HERO: smallcaps(ImageDraw.Draw(im), "Photo: Paul Hamilton, CC BY-SA 2.0", 905, W, 16)
            return im
        u = (t - 1.5) / (dur - 1.5); return crop(M + "2026-12-12-evening-2-4k.jpg", W, H, 0.5, 0.55, 1.10 + 0.12 * u)
    write("hooktop", fr, dur)

TYPES = [("I", 49.5, None), ("II", 63, 75), ("III", 73, 85), ("IV", 101.5, 110), ("V", 161.5, None), ("VI", 229, None), ("VII", 331, None), ("VIII", 460, None)]
def fmt(v): return (f"{v:g}")
# 2) type ladder: eight fixed types, bars grow one by one to their floor area
def ladder(dur=HITS.get("Ddur", 6.0) + 1.0, W=1080, H=1920):
    def fr(t):
        im = crop(M + "2026-12-12-evening-3-4k.jpg", W, H, 0.5, 0.5, 1.15 + 0.08 * t / dur)
        d = ImageDraw.Draw(im, "RGBA"); d.rectangle((0, 0, W, H), fill=(10, 16, 18, 150))
        d.rounded_rectangle((60, 300, 1020, 1480), 34, fill=(244, 241, 236, 238))
        d.text((110, 345), "RAILWAY QUARTERS: FIXED TYPES", font=ImageFont.truetype(PM, 32), fill=INK)
        d.text((110, 395), "floor area of the main unit, sq m", font=font("Inter-SemiBold.otf", 36), fill=(110, 108, 102))
        for k, (nm, a, b) in enumerate(TYPES):
            p = ease((t - 0.3 - k * 0.32) / 0.6); y = 490 + k * 118
            lab = "Type " + nm; d.text((110, y + 14), lab, font=font("InterDisplay-ExtraBold.otf", 44), fill=INK if k else GREY)
            bw = 540 * (b or a) / 460 * p; col = GREY if k == 0 else TEAL
            d.rounded_rectangle((330, y + 10, 330 + max(bw, 6), y + 76), 12, fill=col)
            if p > 0.6:
                v = (fmt(a) + (f" to {fmt(b)}" if b else ""))
                tf = font("Inter-SemiBold.otf", 32); tx = 330 + bw + 16
                if tx + d.textlength(v, font=tf) > 1000: tx = 330 + bw - d.textlength(v, font=tf) - 16; c = INK
                else: c = INK
                d.text((tx, y + 26), v, font=tf, fill=c)
        q = ease((t - 0.6) / 0.5)
        if q > 0: d.text((330, 490 + 76), "no new construction", font=font("Inter-SemiBold.otf", 26), fill=(130, 128, 122, int(255 * q)))
        smallcaps(d, "Railway Board plinth area norms, 8 Apr 2024", 1420, W, 22, col=(90, 88, 84))
        return im
    write("ladder", fr, dur)

# 3) top of the rank split: small quarter model beside the big bungalow model
def ranktop(dur=4.0, W=1080, H=1120):
    def fr(t): return crop(M + "2026-12-12-evening-3-4k.jpg", W, H, 0.5, 0.5, 1.05 + 0.10 * t / dur)
    write("ranktop", fr, dur)

# 4) sizes: Type II 63 to 75 sq m vs Type VIII 460 sq m, squares to scale, then 6x
def sizes(dur=HITS.get("Fdur", 8.0) + 1.0, W=1080, H=1920):
    t2 = HITS.get("eight", 3.0); t3 = HITS.get("six", 5.5)
    def fr(t):
        im = crop(M + "2026-12-12-evening-4-4k.jpg", W, H, 0.5, 0.5, 1.12 + 0.10 * t / dur)
        d = ImageDraw.Draw(im, "RGBA"); d.rectangle((0, 0, W, H), fill=(10, 16, 18, 120))
        d.rounded_rectangle((60, 260, 1020, 1500), 34, fill=(244, 241, 236, 240))
        d.text((110, 300), "SAME RULEBOOK, DIFFERENT POST", font=ImageFont.truetype(PM, 32), fill=INK)
        s8 = 560; s2 = s8 * math.sqrt(75 / 460)
        p1 = ease((t - 0.2) / 0.6)
        if p1 > 0:
            x, y = 130, 1240 - s2 * p1; d.rectangle((x, y, x + s2, 1240), fill=(200, 198, 192), outline=INK, width=4)
            d.text((x, 1260), "Type II", font=font("InterDisplay-ExtraBold.otf", 46), fill=INK)
            d.text((x, 1318), "63 to 75 sq m", font=font("Inter-SemiBold.otf", 36), fill=(90, 88, 84))
        p2 = ease((t - (t2 - 0.3)) / 0.8)
        if p2 > 0:
            x = 400; y = 1240 - s8 * p2; d.rectangle((x, y, x + s8 * p2, 1240), fill=TEAL + (255,), outline=INK, width=4)
            d.text((x, 1260), "Type VIII", font=font("InterDisplay-ExtraBold.otf", 46), fill=INK)
            d.text((x, 1318), "460 sq m", font=font("Inter-SemiBold.otf", 36), fill=(90, 88, 84))
        p3 = ease((t - (t3 - 0.2)) / 0.4)
        if p3 > 0:
            f = font("InterDisplay-Black.otf", int(150 * (0.7 + 0.3 * p3))); tx = "6x"
            cx = 400 + s8 / 2; cy = 1240 - s8 / 2
            d.text((cx - d.textlength(tx, font=f) / 2, cy - 90), tx, font=f, fill=INK + (int(255 * p3),))
            d.text((130, 400), "about six times bigger", font=font("InterDisplay-ExtraBold.otf", 54), fill=INK + (int(255 * p3),))
        smallcaps(d, "Railway Board plinth area norms 2024 (main unit)", 1430, W, 22, col=(90, 88, 84))
        return im
    write("sizes", fr, dur)

# 5) year slam: 1862 over the Jamalpur workshop
JAM = os.environ.get("JAM", M + "2026-12-12-evening-5-4k.jpg")
def year(dur=HITS.get("Gdur", 5.0) + 1.0, W=1080, H=1920):
    t1 = HITS.get("y1862", 1.2)
    def fr(t):
        im = crop(JAM, W, H, 0.5, 0.5, 1.0 + 0.10 * t / dur)
        if "jamalpur-1887" in JAM: im = im.convert("L").convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")
        p = ease((t - (t1 - 0.2)) / 0.35)
        if p > 0:
            f = font("InterDisplay-Black.otf", int(250 * (1.25 - 0.25 * p))); tx = "1862"
            tw = d.textlength(tx, font=f); x = (W - tw) / 2; y = 430
            bb = d.textbbox((x, y), tx, font=f); d.rounded_rectangle((bb[0] - 30, bb[1] - 24, bb[2] + 30, bb[3] + 30), 28, fill=TEAL + (int(255 * p),))
            d.text((x, y), tx, font=f, fill=INK + (int(255 * p),))
            ff = font("InterDisplay-ExtraBold.otf", 56); lab = "JAMALPUR, BIHAR"
            d.rounded_rectangle(((W - d.textlength(lab, font=ff)) / 2 - 24, 760, (W + d.textlength(lab, font=ff)) / 2 + 24, 846), 18, fill=(10, 16, 18, int(210 * p)))
            d.text(((W - d.textlength(lab, font=ff)) / 2, 768), lab, font=ff, fill=WHITE + (int(255 * p),))
        smallcaps(d, "Indian Railways Heritage Directorate", 1800, W, 22)
        if "jamalpur-1887" in JAM: smallcaps(d, "Photo: Jamalpur workshop, 1887 (Wikimedia Commons)", 1840, W, 18)
        return im
    write("year", fr, dur)

def follow(dur=4.6, W=1080, H=960, series="Why India Looks Like This #23", slot="Every evening · 6 pm",
           nxt=("Next: why some towers", "wear red and white tops")):
    icon = Image.open("/home/claude/trueyards-media/library/brand/trueyards-icon.png").convert("RGBA")
    def fr(t):
        im = Image.new("RGB", (W, H), (11, 15, 20)); d = ImageDraw.Draw(im)
        a = ease(t / 0.5); cy = int(270 + 40 * (1 - a))
        ic = icon.resize((150, 150)); im.paste(ic, ((W - 150) // 2, cy - 150), ic)
        hf = font("InterDisplay-Black.otf", 64); hn = "trueyards.in"
        d.text(((W - d.textlength(hn, font=hf)) / 2, cy + 30), hn, font=hf, fill=WHITE)
        sf = ImageFont.truetype(PM, 28); st = series.upper()
        d.text(((W - d.textlength(st, font=sf)) / 2, cy + 120), st, font=sf, fill=TEAL)
        tapped = t >= 1.25; bw, bh = 430, 110; bx, by = (W - bw) // 2, cy + 180
        sc = 1.0 - 0.06 * math.sin(min(1, max(0, (t - 1.1) / 0.3)) * math.pi)
        w2, h2 = int(bw * sc), int(bh * sc); bx2, by2 = bx + (bw - w2) // 2, by + (bh - h2) // 2
        if not tapped: d.rounded_rectangle((bx2, by2, bx2 + w2, by2 + h2), 28, fill=(0, 149, 246)); tx = "Follow"; tf = font("InterDisplay-ExtraBold.otf", 52)
        else: d.rounded_rectangle((bx2, by2, bx2 + w2, by2 + h2), 28, fill=(54, 60, 66)); tx = "Following  ✓"; tf = font("InterDisplay-ExtraBold.otf", 48)
        d.text((bx2 + (w2 - d.textlength(tx, font=tf)) / 2, by2 + (h2 - 60) / 2), tx, font=tf, fill=WHITE)
        if 1.1 < t < 1.9:
            r = int(30 + 120 * ease((t - 1.1) / 0.8)); al = int(200 * (1 - (t - 1.1) / 0.8))
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); cx, cyy = bx + bw - 90, by + bh // 2
            od.ellipse((cx - r, cyy - r, cx + r, cyy + r), outline=(255, 255, 255, al), width=6); od.ellipse((cx - 22, cyy - 22, cx + 22, cyy + 22), fill=(255, 255, 255, min(230, al + 40)))
            im.paste(ov, (0, 0), ov); d = ImageDraw.Draw(im)
        if t > 1.6:
            b = ease((t - 1.6) / 0.5); f2 = font("Inter-SemiBold.otf", 40)
            for k, line in enumerate((slot,) + nxt):
                c = tuple(int(v * b) for v in ((230, 233, 231) if k == 0 else TEAL))
                d.text(((W - d.textlength(line, font=f2)) / 2, by + bh + 40 + k * 56), line, font=f2, fill=c)
        return im
    write("follow", fr, dur)

if __name__ == "__main__":
    os.makedirs("gfx", exist_ok=True)
    for f in sys.argv[1:]: globals()[f]()
