"""Animated graphics for Before You Sign #5 (preferential location charge, PLC). Generic scenes drawn in code, no project or developer named.
Usage: python3 gfx5.py name=dur ...  (durations in seconds)"""
import sys, math, json
from gfx import write, ease, font, PM, YEL, INK, OFF, GREY, WHITE, follow
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CORAL = (255, 107, 87); OFFBLK = (18, 18, 20); PAPER = (247, 245, 240); GRN = (120, 170, 120)
_cache = {}
def bgf(img, t, dur, W, H, focus=(0.5, 0.5), z0=1.0, z1=1.08, blur=0):
    k = (img, W, H, blur)
    if k not in _cache:
        im = Image.open(img).convert("RGB"); r = max(W * 1.2 / im.width, H * 1.2 / im.height)
        im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
        _cache[k] = im
    b = _cache[k]; z = z0 + (z1 - z0) * min(1, t / dur); vw, vh = W * 1.2 / z, H * 1.2 / z
    x0 = (b.width - vw) * focus[0]; y0 = (b.height - vh) * focus[1]
    return b.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)

def pill(d, txt, cx, y, f, fill, col, a=1.0):
    tw = d.textlength(txt, font=f); bb = d.textbbox((0, 0), txt, font=f); h = bb[3] - bb[1]
    d.rounded_rectangle((cx - tw / 2 - 30, y - 18, cx + tw / 2 + 30, y + h + 30), 22, fill=fill + (int(255 * a),))
    d.text((cx - tw / 2, y - bb[1] + 6), txt, font=f, fill=col + (int(255 * a),))

def twins(dur, W=1080, H=1920):
    """Two identical flats on one floor: park side vs wall side, price tags pop."""
    def fr(t):
        im = bgf("img/2.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.06).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        f = font("InterDisplay-Black.otf", 60); fs = ImageFont.truetype(PM, 30)
        a = ease((t - 0.3) / 0.35)
        if a > 0:
            d.rounded_rectangle((70, 1180, 500, 1400), 26, fill=PAPER + (int(240 * a),))
            d.text((100, 1205), "PARK SIDE", font=fs, fill=INK + (int(255 * a),))
            d.text((100, 1260), "base + PLC", font=f, fill=CORAL + (int(255 * a),))
        b = ease((t - 0.9) / 0.35)
        if b > 0:
            d.rounded_rectangle((580, 1180, 1010, 1400), 26, fill=PAPER + (int(240 * b),))
            d.text((610, 1205), "WALL SIDE", font=fs, fill=INK + (int(255 * b),))
            d.text((610, 1260), "base", font=f, fill=INK + (int(255 * b),))
        c = ease((t - 0.1) / 0.35)
        if c > 0: pill(d, "Same tower. Same floor.", W / 2, 330, font("InterDisplay-ExtraBold.otf", 58), OFFBLK, WHITE, c)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("twins", fr, round(dur * 30), W, H)

def plan(dur, W=1080, H=1920, hits=(1.0, 1.92, 2.6)):
    """Top view of one tower floor: park on the left. Park-facing units glow coral, then corners, then a high-floor bar."""
    def fr(t):
        im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
        d.text((80, 250), "ONE FLOOR, SEEN FROM ABOVE", font=ImageFont.truetype(PM, 32), fill=GREY)
        d.text((80, 300), "Who pays PLC?", font=font("InterDisplay-Black.otf", 84), fill=INK)
        # park strip
        d.rounded_rectangle((80, 470, 300, 1210), 30, fill=(196, 222, 190))
        for k in range(6):
            cx, cy = 190, 540 + k * 125; d.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), fill=(150, 196, 140))
        d.text((112, 1230), "PARK", font=ImageFont.truetype(PM, 36), fill=(80, 130, 80))
        # 2 x 4 units
        x0, y0, uw, uh, g = 360, 470, 300, 170, 20
        ap, ac = ease((t - hits[0]) / 0.4), ease((t - hits[1]) / 0.4)
        for r in range(4):
            for c in range(2):
                x, y = x0 + c * (uw + g), y0 + r * (uh + g)
                park = c == 0; corner = (r in (0, 3)) and c == 1
                fill = (232, 230, 224); col = INK
                if park and ap > 0: fill = tuple(int(232 + (v - 232) * ap) for v in CORAL); col = WHITE if ap > 0.5 else INK
                d.rounded_rectangle((x, y, x + uw, y + uh), 18, fill=fill)
                if corner and ac > 0: d.rounded_rectangle((x, y, x + uw, y + uh), 18, outline=CORAL, width=int(4 + 8 * ac))
                tag = "PARK VIEW" if park and ap > 0.5 else ("CORNER" if corner and ac > 0.5 else f"{r + 1}{'AB'[c]}")
                tf = font("InterDisplay-ExtraBold.otf", 40)
                d.text((x + (uw - d.textlength(tag, font=tf)) / 2, y + 62), tag, font=tf, fill=col if park else (CORAL if corner and ac > 0.5 else INK))
        # high floors bar
        ah = ease((t - hits[2]) / 0.4)
        if ah > 0:
            bx = 360; by = 1250
            for k in range(5):
                q = ease((t - hits[2] - k * 0.12) / 0.3)
                hh = 36; y = by + 230 - (k + 1) * (hh + 8)
                d.rounded_rectangle((bx, y, bx + 420, y + hh), 10, fill=(CORAL if k >= 3 else (210, 207, 200)) if q > 0 else PAPER)
            d.text((bx + 450, by + 40), "HIGH\nFLOORS", font=font("InterDisplay-ExtraBold.otf", 44), fill=CORAL)
        return im
    write("plan", fr, round(dur * 30), W, H)

def maths(dur, W=1080, H=1920, t_count=4.75, ta=2.85, tb=4.05):
    """1,500 sq ft x ₹300 = ₹4,50,000 counts up, on a blurred cost-sheet background."""
    def fr(t):
        im = bgf("img/3.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.05, blur=18).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rounded_rectangle((60, 300, 1020, 1330), 40, fill=PAPER + (238,))
        d.text((110, 350), "HOW PLC IS BILLED", font=ImageFont.truetype(PM, 34), fill=GREY)
        d.text((110, 400), "Super built-up area", font=font("InterDisplay-ExtraBold.otf", 56), fill=INK)
        d.text((110, 470), "x PLC rate", font=font("InterDisplay-ExtraBold.otf", 56), fill=INK)
        a = ease((t - ta) / 0.3); fb = font("InterDisplay-Black.otf", 92)
        if a > 0:
            d.text((110, 600), "1,500 sq ft", font=fb, fill=INK + (int(255 * a),))
        b = ease((t - tb) / 0.3)
        if b > 0:
            d.text((110, 720), "x ₹300 / sq ft", font=fb, fill=INK + (int(255 * b),))
        p = ease((t - t_count) / 1.0)
        if p > 0:
            d.line((110, 860, 970, 860), fill=INK + (255,), width=6)
            v = int(round(450000 * p / 1000.0) * 1000)
            s = "₹" + (f"{v // 100000},{(v % 100000) // 1000:02d},000" if v >= 100000 else f"{v // 1000},000" if v >= 1000 else "0")
            ff = font("InterDisplay-Black.otf", 150); tw = d.textlength(s, font=ff)
            d.rounded_rectangle((100, 900, 130 + tw + 30, 1100), 26, fill=YEL + (255,))
            d.text((130, 905), s, font=ff, fill=INK)
        if p > 0.98:
            d.text((110, 1150), "= ₹4.5 lakh, just for the view", font=font("Inter-SemiBold.otf", 46), fill=CORAL)
        d.text((110, 1240), "Illustration. Rates vary by project.", font=font("Inter-SemiBold.otf", 30), fill=GREY)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("maths", fr, round(dur * 30), W, H)

def layoutplan(dur, W=1080, H=960):
    """Split top: approved layout plan, a coral ring draws around the park."""
    def fr(t):
        im = bgf("img/4.jpg", t, dur, W, H, (0.5, 0.33), 1.0, 1.08).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        p = ease((t - 0.4) / 0.8)
        if p > 0: d.arc((330, 300, 790, 700), -90, -90 + 360 * p, fill=CORAL + (255,), width=12)
        a = ease((t - 0.1) / 0.3)
        if a > 0: pill(d, "Is the park on the approved layout?", W / 2, 110, font("InterDisplay-ExtraBold.otf", 46), OFFBLK, WHITE, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("layoutplan", fr, round(dur * 30), W, H)

def hooktop(dur, W=1080, H=960):
    """Split top for the hook: the tower over the park, coral ring draws on one park-facing balcony, fast push-in."""
    def fr(t):
        im = bgf("img/1.jpg", t, dur, W, H, (0.5, 0.8), 1.0, 1.14).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        # balcony at (560, 210) in frame 0; follow it through the push-in
        z = 1.0 + 0.14 * min(1, t / dur); cx = W / 2 + (560 - W / 2) * z + (W * 1.2 - W * 1.2 / z) * (0.5 - 0.5) * 0
        ax, ay = 0.5, 0.8; cx = (560 - ax * W * (1 - 1 / z) * 1.2 / 1.2 * 0 ) ; 
        vw0, vh0 = W * 1.2, H * 1.2; vw, vh = vw0 / z, vh0 / z
        sx = 560 * vw0 / W; sy = 210 * vh0 / H          # offset inside the frame-0 view
        dx = (vw0 - vw) * ax; dy = (vh0 - vh) * ay      # how far the view origin moved
        cx = (sx - dx) * W / vw; cy = (sy - dy) * H / vh; r = 150 * z
        p = ease((t - 0.2) / 0.7)
        if p > 0: d.arc((cx - r, cy - r * 0.62, cx + r, cy + r * 0.62), -90, -90 + 360 * p, fill=CORAL + (255,), width=10)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("hooktop", fr, round(dur * 30), W, H)

def fol(dur): follow(nxt="Tomorrow: why your society runs on a generator", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
