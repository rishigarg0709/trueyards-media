"""Animated graphics for Why India Looks Like This #17 (toll plazas and the 60 km rule). Generic scenes, no operator names."""
import sys, math
from gfx import write, ease, font, PM, INK, OFF, GREY, WHITE, follow
from PIL import Image, ImageDraw, ImageFont
RED = (230, 59, 46); TEAL = (40, 195, 157)
_cache = {}
def bgf(img, t, dur, W, H, focus=(0.5, 0.5), z0=1.0, z1=1.08, box=None):
    k = (img, W, H, box)
    if k not in _cache:
        im = Image.open(img).convert("RGB")
        if box: im = im.crop(box)
        r = max(W * 1.2 / im.width, H * 1.2 / im.height)
        _cache[k] = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = _cache[k]; z = z0 + (z1 - z0) * min(1, t / dur); vw, vh = W * 1.2 / z, H * 1.2 / z
    x0 = (b.width - vw) * focus[0]; y0 = (b.height - vh) * focus[1]
    return b.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)

def pill(d, txt, cx, y, f, fill, col, a=1.0):
    tw = d.textlength(txt, font=f); bb = d.textbbox((0, 0), txt, font=f); h = bb[3] - bb[1]
    d.rounded_rectangle((cx - tw / 2 - 30, y - 18, cx + tw / 2 + 30, y + h + 30), 22, fill=fill + (int(255 * a),))
    d.text((cx - tw / 2, y - bb[1] + 6), txt, font=f, fill=col + (int(255 * a),))

def stamp(ov, txt, y, a, size=120, col=RED, rot=-5):
    W = ov.width; s = 1.5 - 0.5 * a; f = font("InterDisplay-Black.otf", int(size * s))
    st = Image.new("RGBA", (W, int(size * 2.4)), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    tw = sd.textlength(txt, font=f); hh = st.height
    sd.rounded_rectangle(((W - tw) / 2 - 34, hh / 2 - f.size * 0.75, (W + tw) / 2 + 34, hh / 2 + f.size * 0.75), 24,
                         outline=col + (int(255 * a),), width=12, fill=(10, 10, 10, int(170 * a)))
    sd.text(((W - tw) / 2, hh / 2 - f.size * 0.62), txt, font=f, fill=col + (int(255 * a),))
    st = st.rotate(rot, resample=Image.BICUBIC); ov.alpha_composite(st, (0, int(y - hh / 2)))

# aerial image is a triptych; the middle panel (with the plaza) is roughly y 1440..5000 of 5504
AER = (0, 1080, 3072, 3640)

def dist(W=1080, H=1920, dur=6.0, name="dist", z0=1.0, z1=1.08, t0=0.4):
    """Aerial highway with a plaza: a red line draws up the road from the plaza and a counter runs 0 to 60 km."""
    def fr(t):
        im = bgf("img/2.jpg", t, dur, W, H, (0.5, 0.5), z0, z1, AER).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, 40))
        LX = W / 2 + 40; p = ease((t - t0) / 1.8); y0, y1 = 1000, 300
        if p > 0:
            yy = y0 + (y1 - y0) * p
            d.line((LX, y0, LX, yy), fill=RED + (255,), width=14)
            d.ellipse((LX - 22, y0 - 22, LX + 22, y0 + 22), fill=RED + (255,))
            d.polygon([(LX, yy - 40), (LX - 25, yy + 5), (LX + 25, yy + 5)], fill=RED + (255,))
            f = font("InterDisplay-Black.otf", 120); v = f"{round(60 * p)} km"
            tw = d.textlength(v, font=f); x = W - tw - 70
            d.rounded_rectangle((x - 20, 1120, x + tw + 20, 1290), 26, fill=RED + (255,))
            d.text((x, 1130), v, font=f, fill=WHITE + (255,))
        q = ease((t - 2.4) / 0.4)
        if q > 0: pill(d, "NEXT PLAZA: ABOUT 60 KM", W / 2, 230, ImageFont.truetype(PM, 40), INK, WHITE, q)
        return Image.alpha_composite(im, ov).convert("RGB")
    write(name, fr, int(dur * 30), W, H)

def aer(W=1080, H=1920, dur=2.0):
    """Plain aerial of the highway and plaza, slow push."""
    def fr(t): return bgf("img/2.jpg", t, dur, W, H, (0.5, 0.75), 1.0, 1.1, AER)
    write("aer", fr, int(dur * 30), W, H)

def tags(W=1080, H=1920, dur=5.0):
    """Fee rules book with the ruler: CLOSER ONLY FOR, then three tags pop."""
    items = [("LAND", 0.9), ("TRAFFIC", 1.6), ("LOCATION", 2.3)]
    def fr(t):
        im = bgf("img/4.jpg", t, dur, W, H, (0.6, 0.55), 1.05, 1.15).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, 70))
        a = ease((t - 0.2) / 0.4)
        if a > 0:
            d.rounded_rectangle((80, 300, 1000, 520), 30, fill=(250, 248, 242, int(240 * a)))
            d.text((130, 335), "NH FEE RULES, 2008", font=ImageFont.truetype(PM, 36), fill=INK + (int(255 * a),))
            d.text((130, 395), "Closer only for:", font=font("InterDisplay-Black.otf", 76), fill=INK + (int(255 * a),))
        f = font("InterDisplay-Black.otf", 80)
        for k, (lab, t0) in enumerate(items):
            q = ease((t - t0) / 0.3)
            if q > 0: pill(d, lab, W / 2, 620 + k * 170 + int(30 * (1 - q)), f, RED, WHITE, q)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("tags", fr, int(dur * 30), W, H)

def lok(W=1080, H=960, dur=6.0):
    """Split top: empty legislative hall, red stamp with the date, then 1 plaza per 60 km."""
    def fr(t):
        im = bgf("img/5.jpg", t, dur, W, H, (0.5, 0.62), 1.0, 1.07).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, 60))
        a = ease((t - 0.3) / 0.35)
        if a > 0: stamp(ov, "LOK SABHA · 22 MAR 2022", 400, a, size=70)
        b = ease((t - 2.2) / 0.4)
        if b > 0: pill(d, "1 plaza per 60 km", W / 2, 600, font("InterDisplay-Black.otf", 78), WHITE, INK, b)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("lok", fr, int(dur * 30), W, H)

def shut(W=1080, H=1920, dur=3.0):
    """Toll canopy, one lane: SHUT stamp, then within 3 months."""
    def fr(t):
        im = bgf("img/1.jpg", t, dur, W, H, (0.35, 0.45), 1.5, 1.65).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - 0.2) / 0.3)
        if a > 0: stamp(ov, "SHUT", 760, a, size=180)
        b = ease((t - 0.9) / 0.35)
        if b > 0: pill(d, "2nd plaza: within 3 months", W / 2, 1020, font("InterDisplay-ExtraBold.otf", 62), WHITE, INK, b)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("shut", fr, int(dur * 30), W, H)

def map20(W=1080, H=1920, dur=5.0):
    """Code-made map: a plaza at the centre, a 20 km circle grows, homes inside light up."""
    import random
    random.seed(17)
    homes = [(random.uniform(60, 1020), random.uniform(380, 1500)) for _ in range(140)]
    cx, cy, R = W / 2, 940, 400
    def fr(t):
        im = Image.new("RGB", (W, H), (14, 16, 18)); d = ImageDraw.Draw(im, "RGBA")
        for x in range(0, W, 90): d.line((x, 300, x, 1600), fill=(255, 255, 255, 14), width=2)
        for y in range(300, 1600, 90): d.line((0, y, W, y), fill=(255, 255, 255, 14), width=2)
        d.line((cx, 280, cx, 1620), fill=(90, 96, 100), width=26); d.line((cx, 280, cx, 1620), fill=(200, 200, 200, 120), width=3)
        r = R * ease((t - 0.3) / 1.2)
        for hx, hy in homes:
            inside = (hx - cx) ** 2 + (hy - cy) ** 2 < r * r
            col = TEAL + (255,) if inside else (90, 96, 100, 255)
            d.rounded_rectangle((hx - 9, hy - 9, hx + 9, hy + 9), 3, fill=col)
        if r > 2:
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=RED + (255,), width=8, fill=RED + (28,))
        d.rounded_rectangle((cx - 60, cy - 28, cx + 60, cy + 28), 10, fill=RED)
        d.text((cx - d.textlength("TOLL", font=ImageFont.truetype(PM, 30)) / 2, cy - 18), "TOLL", font=ImageFont.truetype(PM, 30), fill=WHITE)
        if r > R * 0.6:
            f = font("InterDisplay-Black.otf", 90); txt = "20 km"
            d.rounded_rectangle((cx + 120, cy - R - 10, cx + 140 + d.textlength(txt, font=f) + 20, cy - R + 110), 20, fill=RED)
            d.text((cx + 140, cy - R), txt, font=f, fill=WHITE)
        b = ease((t - 2.0) / 0.4)
        if b > 0:
            pill(ImageDraw.Draw(im), "Address proof = local concession", W / 2, 1420, font("InterDisplay-ExtraBold.otf", 52), WHITE, INK, b)
        return im
    write("map20", fr, int(dur * 30), W, H)

def fol():
    import gfx; gfx.YEL = TEAL
    gfx.follow(series="Why India Looks Like This", slot="Every evening · 6 pm", nxt="#18: why Indian windows wear a concrete cap", dur=5.0)

if __name__ == "__main__":
    for f in sys.argv[1:]: globals()[f]()
