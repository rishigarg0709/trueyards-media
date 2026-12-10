"""Animated graphics for Why India Looks Like This #21 (flyover expansion joints). Usage: python3 gfx21.py name=dur ...
Hit times (seconds into each segment) come from hits.json written by prep.py."""
import sys, json, os
import gfx
from gfx import write, ease, font, PM, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
TEAL = (40, 195, 157); gfx.YEL = TEAL
WARM = (255, 140, 66); COOL = (90, 170, 255); RED = (235, 80, 70)
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
def bright(im, b=1.12, c=1.06): return ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(b)).enhance(c)

def hooktop(dur, W=1080, H=1120, cut=1.5):
    """Real bright flyover photo for frame 0, cut at 1.5 s to the joint across the lanes."""
    def fr(t):
        if t < cut: return bright(bgf("img/fly.jpg", t, cut, W, H, (0.45, 0.55), 1.0, 1.06), 1.08)
        return bright(bgf("img/1.jpg", t - cut, dur - cut, W, H, (0.5, 0.78), 1.0, 1.1), 1.25, 1.08)
    write("hooktop", fr, round(dur * 30), W, H)

def thudtop(dur, W=1080, H=1120):
    def fr(t): return bright(bgf("img/1.jpg", t, dur, W, H, (0.62, 0.62), 1.25, 1.4), 1.25, 1.08)
    write("thudtop", fr, round(dur * 30), W, H)

def _panel(d, y0, y1, W, a=1.0):
    d.rounded_rectangle((40, y0, W - 40, y1), 34, fill=(8, 18, 32, int(200 * a)))

def _label(d, txt, cx, y, f, fill, col, a):
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle((cx - tw / 2 - 26, y - 14, cx + tw / 2 + 26, y + 70), 20, fill=fill + (int(240 * a),))
    d.text((cx - tw / 2, y), txt, font=f, fill=col + (int(255 * a),))

def heat(dur, W=1080, H=1920):
    """Hot flyover; a slab bar grows (warm) then shrinks (cool) as the words land."""
    th = HITS.get("shrinks", dur * 0.6)
    def fr(t):
        im = bright(bgf("img/4.jpg", t, dur, W, H, (0.5, 0.5), 1.0, 1.1), 1.2, 1.08).convert("RGBA")
        if t < th - 0.2:  # warm tint in summer
            tint = Image.new("RGBA", (W, H), WARM + (int(40 * ease(t / 0.6)),)); im = Image.alpha_composite(im, tint)
        else:
            k = ease((t - th + 0.2) / 0.5); tint = Image.new("RGBA", (W, H), COOL + (int(45 * k),)); im = Image.alpha_composite(im, tint)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease(t / 0.4); _panel(d, 300, 760, W, a)
        fl = ImageFont.truetype(PM, 34); d.text((90, 335), "ONE CONCRETE SLAB", font=fl, fill=WHITE + (int(230 * a),))
        g = ease((t - 0.2) / 1.0); s = ease((t - th) / 0.8)
        base = 700; L = base + 90 * g - 150 * s; cx = W / 2; y = 470
        col = tuple(int(WARM[i] * (1 - s) + COOL[i] * s) for i in range(3))
        d.rounded_rectangle((cx - L / 2, y, cx + L / 2, y + 120), 14, fill=col + (int(255 * a),))
        d.line((cx - base / 2, y - 20, cx - base / 2, y + 140), fill=(255, 255, 255, int(150 * a)), width=3)
        d.line((cx + base / 2, y - 20, cx + base / 2, y + 140), fill=(255, 255, 255, int(150 * a)), width=3)
        f = font("InterDisplay-Black.otf", 58)
        if t < th: _label(d, "SUMMER: GROWS", cx, 640, f, WARM, INK, ease((t - 0.3) / 0.35))
        else: _label(d, "WINTER: SHRINKS", cx, 640, f, COOL, INK, ease((t - th) / 0.35))
        return Image.alpha_composite(im, ov).convert("RGB")
    write("heat", fr, round(dur * 30), W, H)

def _deck(d, W, y, gap, a, push=0.0):
    """Side view: three slabs on piers. gap in px; push>0 closes gaps and shows red stress."""
    xs = [70, 380, 690]; sw = 320
    for i, x in enumerate(xs):
        x0 = x + (0 if i == 0 else gap * i * (1 - push)) - (gap if i else 0) * 0
        d.rectangle((x0 + (i * 0), y, x0 + sw - gap * (1 - push), y + 54), fill=(210, 214, 212, int(255 * a)))
    for px in (380, 690):
        d.rectangle((px - 38, y + 54, px + 22, y + 260), fill=(160, 166, 164, int(255 * a)))
    return xs, sw

def spans(dur, W=1080, H=1920):
    """Spans with gaps over the piers; '30 TO 40 M' draws on, then the gap gets an 'ABOUT 2 IN' callout."""
    t1 = HITS.get("thirty", dur * 0.35); t2 = HITS.get("two", dur * 0.7)
    def fr(t):
        im = bright(bgf("img/2.jpg", t, dur, W, H, (0.5, 0.45), 1.05, 1.15), 1.15, 1.06).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease(t / 0.4); _panel(d, 290, 900, W, a)
        fl = ImageFont.truetype(PM, 34); d.text((90, 325), "SIDE VIEW OF A FLYOVER", font=fl, fill=WHITE + (int(230 * a),))
        y = 520; gap = 22
        for i, x in enumerate((70, 390, 710)):
            k = ease((t - 0.15 * i) / 0.45)
            d.rectangle((x, y, x + 300, y + 54), fill=(225, 229, 227, int(255 * k)))
        for px in (380, 700):
            d.rectangle((px - 30, y + 54, px + 30, y + 250), fill=(165, 171, 169, int(255 * a)))
        # dimension line over the middle slab
        p = ease((t - t1 + 0.1) / 0.6)
        if p > 0:
            x0, x1 = 390, 390 + 300 * p
            d.line((x0, y - 40, x1, y - 40), fill=TEAL + (255,), width=6)
            d.line((390, y - 60, 390, y - 20), fill=TEAL + (255,), width=6)
            if p > 0.98: d.line((690, y - 60, 690, y - 20), fill=TEAL + (255,), width=6)
            f = font("InterDisplay-Black.otf", 54); txt = "30 TO 40 M"
            d.text((540 - d.textlength(txt, font=f) / 2, y - 130), txt, font=f, fill=WHITE + (int(255 * p),))
        q = ease((t - t2 + 0.1) / 0.45)
        if q > 0:
            for gx in (700,):
                r = int(60 + 10 * (1 - q)); cy = y + 27
                d.ellipse((gx - r, cy - r, gx + r, cy + r), outline=TEAL + (int(255 * q),), width=7)
            _label(d, "ABOUT 2 INCHES", 700, 700, font("InterDisplay-Black.otf", 52), TEAL, INK, q)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("spans", fr, round(dur * 30), W, H)

def push(dur, W=1080, H=1920):
    """No gap: the slabs grow into each other, red arrows and a stress flash at the joint."""
    def fr(t):
        im = bright(bgf("img/2.jpg", t, dur, W, H, (0.5, 0.42), 1.25, 1.35), 1.1, 1.06).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease(t / 0.3); _panel(d, 290, 900, W, a)
        fl = ImageFont.truetype(PM, 34); d.text((90, 325), "WITHOUT THE GAP", font=fl, fill=WHITE + (int(230 * a),))
        y = 520; g = ease((t - 0.3) / 0.9); grow = 22 * g
        d.rectangle((70, y, 370 + grow, y + 54), fill=(225, 229, 227, 255))
        d.rectangle((390 - grow, y, 690 + grow, y + 54), fill=(225, 229, 227, 255))
        d.rectangle((710 - grow, y, 1010, y + 54), fill=(225, 229, 227, 255))
        for px in (380, 700):
            d.rectangle((px - 30, y + 54, px + 30, y + 250), fill=(165, 171, 169, 255))
            if g > 0.9:
                fl2 = int(255 * (0.6 + 0.4 * abs(((t * 4) % 2) - 1)))
                d.polygon([(px - 6, y - 40), (px + 18, y - 4), (px - 2, y + 4), (px + 22, y + 50), (px - 14, y + 10), (px + 4, y + 2)], fill=RED + (fl2,))
        for x, sgn in ((220, 1), (540, -1), (540, 1), (860, -1)):
            k = ease((t - 0.2) / 0.5); xx = x + sgn * 30 * g
            d.line((xx - 50 * sgn, y + 27, xx + 30 * sgn, y + 27), fill=RED + (int(255 * k),), width=10)
            d.polygon([(xx + 30 * sgn, y + 7), (xx + 30 * sgn, y + 47), (xx + 62 * sgn, y + 27)], fill=RED + (int(255 * k),))
        _label(d, "PIECES PUSH", W / 2, 730, font("InterDisplay-Black.otf", 56), RED, WHITE, ease((t - 0.9) / 0.35))
        return Image.alpha_composite(im, ov).convert("RGB")
    write("push", fr, round(dur * 30), W, H)

def fol(dur): follow(series="Why India Looks Like This #21", slot="Every evening · 6 pm", nxt="Next: the tiny balcony by every kitchen", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
