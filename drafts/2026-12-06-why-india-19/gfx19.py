"""Animated graphics for Why India Looks Like This #19 (colony gates: open all day, shut only 11 pm to 5 am).
Look A Newsroom Red accents (#E63B2E) on series teal captions. Generic scenes, no names."""
import sys, json, math
from gfx import write, ease, font, PM, WHITE
from PIL import Image, ImageDraw, ImageFont
TEAL = (40, 195, 157); RED = (230, 59, 46); INK = (6, 18, 14)
_cache = {}
T = json.load(open("gtimes.json")) if __import__("os").path.exists("gtimes.json") else {}

def view(img, t, dur, W, H, box, z0=1.0, z1=1.06, fx=0.5, fy=0.5):
    if img not in _cache: _cache[img] = Image.open(img).convert("RGB")
    im = _cache[img]; z = z0 + (z1 - z0) * min(1, t / dur)
    x0, y0, x1, y1 = box; bw, bh = (x1 - x0) / z, (y1 - y0) / z
    cx, cy = x0 + (x1 - x0) * fx, y0 + (y1 - y0) * fy
    ax, ay = cx - bw * fx, cy - bh * fy
    fr = im.crop((int(ax), int(ay), int(ax + bw), int(ay + bh))).resize((W, H), Image.LANCZOS)
    s = W / bw
    return fr, (lambda px, py: ((px - ax) * s, (py - ay) * s))

def pill(d, txt, cx, y, f, fill, col, a=1.0):
    tw = d.textlength(txt, font=f); bb = d.textbbox((0, 0), txt, font=f); h = bb[3] - bb[1]
    d.rounded_rectangle((cx - tw / 2 - 30, y - 18, cx + tw / 2 + 30, y + h + 30), 22, fill=fill + (int(255 * a),))
    d.text((cx - tw / 2, y - bb[1] + 6), txt, font=f, fill=col + (int(255 * a),))

def hook(W=1080, H=960):
    dur = T.get("hook", 5.0) + 0.5
    box = (0, 1700, 3072, 1700 + 3072 * 960 / 1080)
    def fr(t):
        im, _ = view("img/1.jpg", t, dur, W, H, box, 1.0, 1.22, 0.42, 0.62); return im
    write("hook", fr, int(dur * 30), W, H)

def street(W=1080, H=1920):
    dur = T.get("street", 3.5) + 0.5
    def fr(t):
        im, m = view("img/street.jpg", t, dur, W, H, (380, 0, 380 + 2865 * 1080 / 1920, 2865), 1.0, 1.08, 0.5, 0.7)
        im = im.convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - 0.4) / 0.35)
        if a > 0: pill(d, "PUBLIC ROAD", W / 2, 1260 - 40 * a, font("InterDisplay-Black.otf", 84), RED, WHITE, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("street", fr, int(dur * 30), W, H)

def circular(W=1080, H=1920):
    dur = T.get("circular", 5.0) + 0.5; ts = T.get("slam", 0.6)
    box = (650, 1000, 2350, 1000 + 1700 * 1920 / 1080)
    def fr(t):
        im, m = view("img/3.jpg", t, dur, W, H, box, 1.0, 1.12, 0.55, 0.55)
        im = im.convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        p = ease((t - ts) / 0.18)
        if t >= ts:
            sc = 1.6 - 0.6 * p; f = font("InterDisplay-Black.otf", int(190 * sc))
            pill(d, "2007", W / 2, 330 - 40 * (sc - 1), f, RED, WHITE, min(1, p * 1.5))
        a = ease((t - ts - 0.5) / 0.4)
        if a > 0: pill(d, "MUNICIPAL CIRCULAR", W / 2, 620, ImageFont.truetype(PM, 44), (255, 255, 255), INK, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("circular", fr, int(dur * 30), W, H)

def noc(W=1080, H=1920):
    dur = T.get("noc", 3.5) + 0.5
    box = (450, 2200, 2450, 2200 + 2000 * 1920 / 1080)
    def fr(t):
        im, m = view("img/2.jpg", t, dur, W, H, box, 1.0, 1.1, 0.5, 0.35)
        im = im.convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - 0.3) / 0.35)
        if a > 0:
            pill(d, "TRAFFIC POLICE", W / 2, 1350, font("InterDisplay-Black.otf", 80), RED, WHITE, a)
            pill(d, "NO-OBJECTION CERTIFICATE", W / 2, 1490, ImageFont.truetype(PM, 40), (255, 255, 255), INK, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("noc", fr, int(dur * 30), W, H)

def dims(W=1080, H=1920):
    """Gate with dimension lines: 5 m wide (at least), 3 m high (at most), side gate circled."""
    dur = T.get("dims", 6.0) + 0.5; t1, t2, t3 = T.get("d1", 0.3), T.get("d2", 2.0), T.get("d3", 4.0)
    box = (250, 1248, 2750, 1248 + 2500 * 1920 / 1080)
    fb = font("InterDisplay-Black.otf", 64); fs = ImageFont.truetype(PM, 34)
    def fr(t):
        im, m = view("img/1.jpg", t, dur, W, H, box, 1.0, 1.04, 0.45, 0.45)
        im = im.convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        # width line on the road below the gate
        p = ease((t - t1) / 0.7)
        if p > 0:
            (ax, ay), (bx, _) = m(60, 3700), m(1880, 3700); xe = ax + (bx - ax) * p
            d.line((ax, ay, xe, ay), fill=RED + (255,), width=10)
            d.line((ax, ay - 26, ax, ay + 26), fill=RED + (255,), width=10)
            if p > 0.98: d.line((bx, ay - 26, bx, ay + 26), fill=RED + (255,), width=10)
            a = ease((t - t1 - 0.4) / 0.3)
            if a > 0:
                pill(d, "5 m wide", (ax + bx) / 2, ay + 40, fb, RED, WHITE, a)
                pill(d, "AT LEAST", (ax + bx) / 2, ay + 160, fs, (255, 255, 255), INK, a)
        q = ease((t - t2) / 0.7)
        if q > 0:
            (cx, by_), (_, ty) = m(1100, 3550), m(1100, 2520); ye = by_ + (ty - by_) * q
            d.line((cx, by_, cx, ye), fill=RED + (255,), width=10)
            d.line((cx - 26, by_, cx + 26, by_), fill=RED + (255,), width=10)
            if q > 0.98: d.line((cx - 26, ty, cx + 26, ty), fill=RED + (255,), width=10)
            a = ease((t - t2 - 0.4) / 0.3)
            if a > 0:
                pill(d, "3 m high", cx, ty - 230, fb, RED, WHITE, a)
                pill(d, "AT MOST", cx, ty - 110, fs, (255, 255, 255), INK, a)
        r = ease((t - t3) / 0.6)
        if r > 0:
            (gx, gy) = m(2230, 3160); rr = m(2230 + 330, 3160)[0] - gx
            d.arc((gx - rr, gy - rr * 1.35, gx + rr, gy + rr * 1.35), -90, -90 + 360 * r, fill=RED + (255,), width=10)
            a = ease((t - t3 - 0.4) / 0.3)
            if a > 0: pill(d, "side gate for walkers", min(W - 300, gx), gy - rr * 1.35 - 110, font("InterDisplay-Black.otf", 52), RED, WHITE, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("dims", fr, int(dur * 30), W, H)

def night(W=1080, H=960):
    dur = T.get("night", 6.0) + 0.5; tc = T.get("clock", 1.5)
    box = (0, 1400, 3072, 1400 + 3072 * 960 / 1080)
    def fr(t):
        im, m = view("img/4.jpg", t, dur, W, H, box, 1.0, 1.08, 0.4, 0.55)
        im = im.convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - tc) / 0.35)
        if a > 0:
            cx, cy, R = 250, 300, 130
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 255, 255, int(235 * a)), outline=RED + (int(255 * a),), width=10)
            # shaded arc 11 to 5 (on a 12 h face: 11 -> -120 deg from 12, 5 -> 150 deg); PIL angles from 3 o'clock
            sweep = 180 * ease((t - tc - 0.2) / 1.0)
            if sweep > 0: d.pieslice((cx - R + 14, cy - R + 14, cx + R - 14, cy + R - 14), 240, 240 + sweep, fill=RED + (int(220 * a),))
            for k in range(12):
                ang = math.radians(k * 30 - 90); d.line((cx + (R - 22) * math.cos(ang), cy + (R - 22) * math.sin(ang), cx + (R - 8) * math.cos(ang), cy + (R - 8) * math.sin(ang)), fill=INK + (255,), width=5)
            pill(d, "11 pm to 5 am", 690, 220, font("InterDisplay-Black.otf", 88), RED, WHITE, a)
            pill(d, "SHUT ONLY THESE HOURS", 690, 360, ImageFont.truetype(PM, 34), (255, 255, 255), INK, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("night", fr, int(dur * 30), W, H)

def fol():
    import gfx; gfx.YEL = TEAL
    gfx.follow(series="Why India Looks Like This", slot="Every evening · 6 pm", nxt="#20: why Indian streets have so few dustbins", dur=T.get("follow", 5.0) + 0.5)

if __name__ == "__main__":
    for f in sys.argv[1:]: globals()[f]()
