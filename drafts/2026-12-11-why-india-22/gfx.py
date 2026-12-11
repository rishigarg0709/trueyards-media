"""Animated graphics for Why India Looks Like This #22 (kitchen balcony). Each writes gfx/<name>.mp4 at 30 fps.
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

# 1) split top for the hook: real balcony building push-in, cut at 1.5 s to the generated kitchen balcony
def hooktop(dur=6.0, W=1080, H=1120):
    def fr(t):
        if t < 1.5: return crop(ST + "ty1211-balcony-building.jpg", W, H, 0.80, 0.42, 1.25 + 0.10 * t / 1.5)
        u = (t - 1.5) / (dur - 1.5); return crop(M + "2026-12-11-evening-1-4k.jpg", W, H, 0.22, 0.46, 1.55 + 0.12 * u)
    write("hooktop", fr, dur)

# 2) facade: one balcony row outlined, label "up to about 1.5 m: not in FAR"
def facade(dur=HITS.get("Ddur", 9.0) + 1.0, W=1080, H=1920):
    t1 = HITS.get("metres", 4.0)
    def fr(t):
        z = 1.0 + 0.22 * ease(t / dur * 1.2); im = crop(M + "2026-12-11-evening-2-4k.jpg", W, H, 0.12, 0.52, z)
        d = ImageDraw.Draw(im, "RGBA")
        # balcony on the left wing around y 0.52 of the image; map image coords to frame
        iw, ih = 3072, 5504; r = max(W / iw, H / ih) * z; cw, ch = W / r, H / r
        x0 = min(max(0.12 * iw - cw / 2, 0), iw - cw); y0 = min(max(0.52 * ih - ch / 2, 0), ih - ch)
        bx0, bx1, by0, by1 = 0.010 * iw, 0.245 * iw, 0.540 * ih, 0.566 * ih
        X0, X1, Y0, Y1 = (bx0 - x0) * r, (bx1 - x0) * r, (by0 - y0) * r, (by1 - y0) * r
        p = ease((t - (t1 - 0.6)) / 0.7)
        if p > 0:
            per = 2 * ((X1 - X0) + (Y1 - Y0)); L = per * p
            pts = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1), (X0, Y0)]
            for a, b in zip(pts, pts[1:]):
                seg = math.dist(a, b)
                if L <= 0: break
                k = min(1, L / seg); d.line((a, (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)), fill=TEAL + (255,), width=10); L -= seg
        q = ease((t - (t1 + 0.1)) / 0.4)
        if q > 0:
            f1 = font("InterDisplay-Black.otf", 74); f2 = ImageFont.truetype(PM, 34)
            ly = Y1 + 60
            d.rounded_rectangle((70, ly - 20, 1010, ly + 230), 30, fill=(10, 18, 20, int(205 * q)))
            d.text((110, ly), "UP TO ABOUT 1.5 m WIDE", font=f2, fill=TEAL + (int(255 * q),))
            d.text((110, ly + 60), "Not counted in FAR", font=f1, fill=WHITE + (int(255 * q),))
            d.text((110, ly + 160), "the building's floor area limit", font=font("Inter-SemiBold.otf", 38), fill=(220, 225, 222, int(255 * q)))
        smallcaps(d, "Delhi building bye-laws, via Housing.com and Basic Home Loan", 1790, W, 22)
        return im
    write("facade", fr, dur)

# floor plate drawing used by the FAR and carpet graphics
ROOMS = [("Bedroom", (140, 0, 520, 340)), ("Bedroom", (520, 0, 940, 340)), ("Living", (140, 340, 620, 760)),
         ("Kitchen", (620, 340, 940, 560)), ("Bath", (620, 560, 780, 760)), ("Bath", (780, 560, 940, 760))]
BAL = (940, 340, 1010, 560)   # the narrow utility balcony next to the kitchen
def plan(d, ox, oy, s, fillp, label_counted):
    sc = lambda b: (ox + b[0] * s, oy + b[1] * s, ox + b[2] * s, oy + b[3] * s)
    for k, (nm, b) in enumerate(ROOMS):
        x0, y0, x1, y1 = sc(b); p = ease(fillp * len(ROOMS) - k)
        d.rectangle((x0, y0, x1, y1), fill=(255, 255, 255))
        if p > 0: d.rectangle((x0, y1 - (y1 - y0) * p, x1, y1), fill=TEAL + (110,))
        d.rectangle((x0, y0, x1, y1), outline=LINE, width=6)
        f = font("Inter-SemiBold.otf", int(30 * s)); d.text(((x0 + x1 - d.textlength(nm, font=f)) / 2, (y0 + y1) / 2 - 18 * s), nm, font=f, fill=INK)
    x0, y0, x1, y1 = sc(BAL)
    d.rectangle((x0, y0, x1, y1), fill=(222, 220, 214))
    for yy in range(int(y0), int(y1), 18): d.line((x0, max(y0, yy), x1, min(y1, yy + (x1 - x0))), fill=(185, 182, 176), width=3)
    d.rectangle((x0, y0, x1, y1), outline=(120, 118, 112), width=5)
    return (x0, y0, x1, y1)

def countgfx(name, dur, W, H, title, sub, tstart, src_line, nottxt, oy, s=0.92, srcy=None, top=False):
    def fr(t):
        im = Image.new("RGB", (W, H), OFF); d = ImageDraw.Draw(im, "RGBA")
        f1 = ImageFont.truetype(PM, 32); d.text((70, oy - (230 if top else 190)), title, font=f1, fill=INK)
        d.text((70, oy - (180 if top else 140)), sub, font=font("Inter-SemiBold.otf", 40), fill=(110, 108, 102))
        p = ease((t - tstart) / 2.2)
        bx = plan(d, (W - 870 * s) / 2 - 140 * s, oy, s, p, True)
        q = ease((t - tstart - 1.6) / 0.5)
        if q > 0:
            f2 = font("InterDisplay-Black.otf", 52); lab = nottxt
            x = W - 70 - d.textlength(lab, font=f2); y = oy + 760 * s + 50
            if top: y = oy - 120
            if not top: d.line(((bx[0] + bx[2]) / 2, bx[3] + 6, (bx[0] + bx[2]) / 2, y - 12), fill=INK + (int(255 * q),), width=5)
            d.rounded_rectangle((x - 22, y - 12, W - 48, y + 70), 16, fill=INK + (int(240 * q),))
            d.text((x, y), lab, font=f2, fill=TEAL + (int(255 * q),))
        smallcaps(d, src_line, srcy or H - 70, W, 22, col=(90, 88, 84))
        return im
    write(name, fr, dur)

def far(dur=5.0):
    countgfx("far", dur, 1080, 1920, "FLOOR AREA LIMIT (FAR)", "what the plot is allowed to build", 0.3,
             "Delhi building bye-laws, via Housing.com", "Balcony: not counted", 620)
def carpet(dur=6.0):
    countgfx("carpet", dur, 1080, 1120, "RERA CARPET AREA", "what you can call your flat's size", 0.2,
             "RERA Act 2016, section 2(k)", "Balcony: excluded", 330, s=0.66, srcy=858, top=True)

# 3) agreement: the generated page with a line-item card that ticks in
def price(dur=HITS.get("Gdur", 5.0) + 1.0, W=1080, H=1920):
    t1 = HITS.get("price", 1.6)
    def fr(t):
        im = crop(M + "2026-12-11-evening-4-4k.jpg", W, H, 0.50, 0.40, 1.15 + 0.12 * t / dur); d = ImageDraw.Draw(im, "RGBA")
        rows = [("Carpet area", "counted"), ("Exclusive balcony", "can be priced")]
        for k, (a, b) in enumerate(rows):
            q = ease((t - (0.3 + k * (t1 - 0.2))) / 0.4)
            if q <= 0: continue
            y = 560 + k * 150 + int(30 * (1 - q))
            d.rounded_rectangle((80, y, 1000, y + 120), 24, fill=(255, 255, 255, int(235 * q)), outline=(INK + (int(120 * q),)), width=3)
            d.text((120, y + 32), a, font=font("Inter-SemiBold.otf", 46), fill=INK + (int(255 * q),))
            f = ImageFont.truetype(PM, 30); tw = d.textlength(b.upper(), font=f)
            col = TEAL if k == 1 else (200, 200, 196)
            d.rounded_rectangle((960 - tw - 24, y + 30, 970, y + 90), 14, fill=col + (int(255 * q),))
            d.text((960 - tw - 12, y + 42), b.upper(), font=f, fill=INK + (int(255 * q),))
        d.text((90, 470), "AGREEMENT  ·  AREA STATEMENT", font=ImageFont.truetype(PM, 30), fill=INK)
        return im
    write("price", fr, dur)

def follow(dur=4.6, W=1080, H=960, series="Why India Looks Like This #22", slot="Every evening · 6 pm",
           nxt=("Next: why railway colonies", "look the same in every city")):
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
