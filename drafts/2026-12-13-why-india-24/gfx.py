"""Animated graphics for Why India Looks Like This #24 (airport height rules). Each writes gfx/<name>.mp4 at 30 fps.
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

# 1) split top for the hook: hero tower with the banded mast and the plane, slow push-in
H1 = M + "2026-12-13-evening-1-4k.jpg"
def hooktop(dur=6.0, W=1080, H=1120):
    def fr(t): return crop(H1, W, H, 0.5, 0.42, 1.0 + 0.10 * t / dur)
    write("hooktop", fr, dur)

# 2) B: close on the banded mast, then cut to the real photo of a plane over towers on "pilots"
def bands(dur=HITS.get("Bdur", 4.0) + 0.5, W=1080, H=1920):
    tp = HITS.get("pilots", 2.5) - 0.15
    def fr(t):
        if t < tp:
            return crop(H1, W, H, 0.5, 0.36, 2.0 + 0.25 * t / tp)
        u = (t - tp) / max(0.5, dur - tp); im = crop(ST + "ty1213-plane-towers.jpg", W, H, 0.5, 0.5, 1.02 + 0.08 * u)
        smallcaps(ImageDraw.Draw(im), "Photo: Chaitanya Maheshwari / Unsplash", 1800, W, 18); return im
    write("bands", fr, dur)

# 3) D: obstacle lamp close-up, a red and white band strip wipes on, the lamp glows red
def lamp(dur=HITS.get("Ddur", 5.0) + 0.5, W=1080, H=1920):
    tr = HITS.get("lit", 3.0)
    def fr(t):
        im = crop(M + "2026-12-13-evening-2-4k.jpg", W, H, 0.5, 0.47, 1.25 + 0.10 * t / dur)
        g = ease((t - (tr - 0.3)) / 0.5)
        if g > 0:
            dark = Image.new("RGB", (W, H), (8, 14, 24)); im = Image.blend(im, dark, 0.45 * g)
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); cx, cy = int(W * 0.52), int(H * 0.47)
            for r, a in ((260, 40), (180, 70), (110, 120)): od.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 40, 30, int(a * g)))
            ov = ov.filter(ImageFilter.GaussianBlur(40)); im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(im, "RGBA")
        p = ease((t - 0.4) / 0.9); x0, y0, x1, y1 = 90, 300, 990, 380
        if p > 0:
            n = 9; bw = (x1 - x0) / n
            for k in range(n):
                if x0 + k * bw > x0 + (x1 - x0) * p: break
                c = (226, 61, 40) if k % 2 == 0 else (250, 250, 250)
                d.rectangle((x0 + k * bw, y0, min(x0 + (k + 1) * bw, x0 + (x1 - x0) * p), y1), fill=c)
            d.rectangle((x0, y0, x1, y1), outline=(15, 15, 15), width=3)
            chip(d, x0 + 6, y1 + 34, "MARKED", ImageFont.truetype(PM, 34))
            if g > 0: chip(d, x0 + 230, y1 + 34, "LIT RED AT NIGHT", ImageFont.truetype(PM, 34), fill=(226, 61, 40), col=WHITE)
        smallcaps(d, "ICAO-based obstacle marking rules", 1800, W, 20)
        return im
    write("lamp", fr, dur)

# 4) E top: runway from above, rings draw out to 20 km
def rings(dur=5.0, W=1080, H=1120):
    def fr(t):
        im = crop(M + "2026-12-13-evening-3-4k.jpg", W, H, 0.5, 0.38, 1.05 + 0.08 * t / dur)
        d = ImageDraw.Draw(im, "RGBA"); cx, cy = W // 2, 470
        for k in range(3):
            p = ease((t - 0.3 - k * 0.35) / 0.8)
            if p <= 0: continue
            r = int((150 + k * 150) * p); d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=TEAL + (int(230 - k * 50),), width=7 - k)
        q = ease((t - 1.3) / 0.4)
        if q > 0:
            f = font("InterDisplay-Black.otf", 92); tx = "20 km"; tw = d.textlength(tx, font=f); x = cx + 250 - tw / 2; y = 250
            bb = d.textbbox((x, y), tx, font=f); d.rounded_rectangle((bb[0] - 22, bb[1] - 16, bb[2] + 22, bb[3] + 20), 22, fill=TEAL + (int(255 * q),))
            d.text((x, y), tx, font=f, fill=INK + (int(255 * q),))
        return im
    write("rings", fr, dur)

# 5) F: height cap: a bar of stacked floors grows to about 45 m, then about 15 floors
def height(dur=HITS.get("Fdur", 6.0) + 0.5, W=1080, H=1920):
    t45 = HITS.get("t45", 2.0); t15 = HITS.get("t15", 4.0)
    def fr(t):
        im = crop(M + "2026-12-13-evening-5-4k.jpg", W, H, 0.5, 0.32, 1.9 + 0.08 * t / dur)
        d = ImageDraw.Draw(im, "RGBA"); d.rectangle((0, 0, W, H), fill=(10, 16, 18, 110))
        d.rounded_rectangle((60, 260, 1020, 1500), 34, fill=(244, 241, 236, 240))
        d.text((110, 300), "HEIGHT CAP NEAR THE RUNWAY", font=ImageFont.truetype(PM, 32), fill=INK)
        base = 1400; fh = 56; bx = 170; bwid = 260
        p = ease((t - 0.2) / max(0.6, t45 - 0.1)); n = int(15 * p + 0.999) if p > 0 else 0
        for k in range(n):
            y = base - (k + 1) * fh; d.rectangle((bx, y + 4, bx + bwid, y + fh), fill=(200, 198, 192), outline=INK, width=3)
            for wx in range(4): d.rectangle((bx + 22 + wx * 60, y + 18, bx + 52 + wx * 60, y + 42), fill=(120, 140, 150))
        top = base - 15 * fh
        q = ease((t - (t45 - 0.2)) / 0.4)
        if q > 0:
            d.line((bx - 40, top, 960, top), fill=(226, 61, 40, int(255 * q)), width=6)
            for xx in range(bx - 40, 960, 40): d.line((xx, top, xx + 20, top), fill=(250, 250, 250, int(255 * q)), width=6)
            f = font("InterDisplay-Black.otf", 120); tx = "about 45 m"; f2 = font("InterDisplay-Black.otf", 96)
            d.text((500, top + 40), "45 m", font=f, fill=INK + (int(255 * q),))
            d.text((500, top - 58), "about", font=font("Inter-SemiBold.otf", 40), fill=(90, 88, 84, int(255 * q)))
        r = ease((t - (t15 - 0.2)) / 0.4)
        if r > 0:
            f = font("InterDisplay-Black.otf", 84); tx = "15 floors"; x, y = 500, top + 260
            bb = d.textbbox((x, y), tx, font=f); d.rounded_rectangle((bb[0] - 18, bb[1] - 14, bb[2] + 18, bb[3] + 18), 18, fill=TEAL + (int(255 * r),))
            d.text((x, y), tx, font=f, fill=INK + (int(255 * r),))
            d.text((500, y + 130), "roughly", font=font("Inter-SemiBold.otf", 40), fill=(90, 88, 84, int(255 * r)))
        smallcaps(d, "GSR 751(E), 2015: inner horizontal surface", 1440, W, 22, col=(90, 88, 84))
        return im
    write("height", fr, dur)

# 6) G: tower under scaffolding, 2022 slam, then 48 buildings, Bombay HC
def court(dur=HITS.get("Gdur", 6.0) + 0.5, W=1080, H=1920):
    t1 = HITS.get("y2022", 0.4); t2 = HITS.get("t48", 3.0)
    def fr(t):
        im = crop(M + "2026-12-13-evening-4-4k.jpg", W, H, 0.5, 0.51, 1.80 + 0.08 * t / dur)
        d = ImageDraw.Draw(im, "RGBA"); d.rectangle((0, 0, W, 900), fill=(8, 14, 24, 70))
        p = ease((t - (t1 - 0.2)) / 0.35)
        if p > 0:
            f = font("InterDisplay-Black.otf", int(230 * (1.25 - 0.25 * p))); tx = "2022"
            tw = d.textlength(tx, font=f); x = (W - tw) / 2; y = 300
            bb = d.textbbox((x, y), tx, font=f); d.rounded_rectangle((bb[0] - 30, bb[1] - 24, bb[2] + 30, bb[3] + 30), 28, fill=TEAL + (int(255 * p),))
            d.text((x, y), tx, font=f, fill=INK + (int(255 * p),))
        q = ease((t - (t2 - 0.2)) / 0.4)
        if q > 0:
            for k, (lab, sz) in enumerate((("48 BUILDINGS", 76), ("BOMBAY HIGH COURT", 46))):
                ff = font("InterDisplay-ExtraBold.otf", sz); yy = 640 + k * 110; lw = d.textlength(lab, font=ff)
                d.rounded_rectangle(((W - lw) / 2 - 26, yy - 8, (W + lw) / 2 + 26, yy + sz + 22), 18, fill=(10, 16, 18, int(215 * q)))
                d.text(((W - lw) / 2, yy), lab, font=ff, fill=WHITE + (int(255 * q),))
        smallcaps(d, "Sources: GSR 751(E) 2015; Bombay HC, 29 Jul 2022", 1790, W, 20)
        smallcaps(d, "Illustration, not one of the 48 buildings", 1830, W, 18)
        return im
    write("court", fr, dur)

def follow(dur=4.6, W=1080, H=960, series="Why India Looks Like This #24", slot="Every evening · 6 pm",
           nxt=("Next: Billion Dollar", "Property #1")):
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
