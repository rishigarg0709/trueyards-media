"""Animated graphics for Before You Sign #4 (who owns the parking: common area vs garage). Generic scenes, no project names."""
import sys, math
from gfx import write, ease, font, PM, YEL, INK, OFF, GREY, WHITE, follow
from PIL import Image, ImageDraw, ImageFont
RED = (230, 59, 46); GRN = (40, 170, 120); TEAL = (40, 195, 157)
_cache = {}
def bgf(img, t, dur, W, H, focus=(0.5, 0.5), z0=1.0, z1=1.08, pre=1.0):
    k = (img, W, H, pre)
    if k not in _cache:
        im = Image.open(img).convert("RGB"); r = max(W * 1.2 / im.width, H * 1.2 / im.height) * pre
        _cache[k] = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = _cache[k]; z = z0 + (z1 - z0) * t / dur; vw, vh = W * 1.2 / z, H * 1.2 / z
    x0 = (b.width - vw) * focus[0]; y0 = (b.height - vh) * focus[1]
    return b.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)

def pill(d, txt, cx, y, f, fill, col, a=1.0):
    tw = d.textlength(txt, font=f); bb = d.textbbox((0, 0), txt, font=f); h = bb[3] - bb[1]
    d.rounded_rectangle((cx - tw / 2 - 30, y - 18, cx + tw / 2 + 30, y + h + 30), 22, fill=fill + (int(255 * a),))
    d.text((cx - tw / 2, y - bb[1] + 6), txt, font=f, fill=col + (int(255 * a),))

def common(W=1080, H=1920, dur=5.6):
    """Stilt parking, wide: COMMON AREA stamped on the floor, then 'belongs to all residents'."""
    def fr(t):
        im = bgf("img/1.jpg", t, dur, W, H, (0.5, 0.6), 1.12, 1.0).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - 0.3) / 0.35)
        if a > 0:
            s = 1.5 - 0.5 * a; f = font("InterDisplay-Black.otf", int(110 * s))
            st = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); tx = "COMMON AREA"
            tw = sd.textlength(tx, font=f); sd.rounded_rectangle(((W - tw) / 2 - 30, 30, (W + tw) / 2 + 30, 230), 24, outline=YEL + (int(255 * a),), width=12, fill=(10, 14, 12, int(170 * a)))
            sd.text(((W - tw) / 2, 130 - f.size * 0.62), tx, font=f, fill=YEL + (int(255 * a),))
            st = st.rotate(-5, expand=False, resample=Image.BICUBIC); ov.alpha_composite(st, (0, 520))
        b = ease((t - 1.3) / 0.4)
        if b > 0:
            pill(d, "belongs to ALL residents", W / 2, 820, font("InterDisplay-ExtraBold.otf", 56), INK, WHITE, b)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("common", fr, int(dur * 30), W, H)

def garage(W=1080, H=960, dur=5.3):
    """Split top: enclosed garage, roof and three walls tick in one by one."""
    items = [("ROOF", 0.4), ("WALL 1", 1.0), ("WALL 2", 1.5), ("WALL 3", 2.0)]
    def fr(t):
        im = bgf("img/3.jpg", t, dur, W, H, (0.5, 0.42), 1.0, 1.06).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, 300), fill=(0, 0, 0, 0))
        f = font("InterDisplay-ExtraBold.otf", 46)
        for k, (lab, t0) in enumerate(items):
            q = ease((t - t0) / 0.3)
            if q <= 0: continue
            x = 70 + k * 240; y = 250
            d.rounded_rectangle((x, y, x + 220, y + 96), 22, fill=YEL + (int(255 * q),))
            tw = d.textlength(lab, font=f); d.text((x + 110 - tw / 2, y + 20), lab, font=f, fill=INK + (int(255 * q),))
        c = ease((t - 2.6) / 0.35)
        if c > 0:
            pill(d, "GARAGE: can be sold", W / 2, 760, font("InterDisplay-Black.otf", 60), GRN, WHITE, c)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("garage", fr, int(dur * 30), W, H)

def agree(W=1080, H=1920, dur=6.6, t2=3.45):
    """Agreement on the desk, then a zoomed card of the parking clause: two options, one ticked."""
    def fr(t):
        z1 = 1.25 if t < t2 else 1.25 + 0.15 * (t - t2) / (dur - t2)
        im = bgf("img/4.jpg", min(t, t2), t2, W, H, (0.35, 0.4), 1.0, 1.25).convert("RGBA") if t < t2 else \
             bgf("img/4.jpg", t - t2, dur - t2, W, H, (0.3, 0.38), 1.6, 1.75).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - 0.6) / 0.4)
        if a > 0:
            d.rounded_rectangle((80, 330, 1000, 560), 30, fill=(250, 248, 242, int(240 * a)))
            d.text((130, 370), "AGREEMENT · PARKING CLAUSE", font=ImageFont.truetype(PM, 34), fill=INK + (int(255 * a),))
            d.text((130, 430), "Read this one line", font=font("InterDisplay-Black.otf", 72), fill=INK + (int(255 * a),))
        b = ease((t - t2) / 0.4)
        if b > 0:
            rows = [("Covered slot No. ____", "number and size written", GRN, t2 + 0.3), ("\"Open parking\"  ₹ ?", "sold with its own price", RED, t2 + 1.6)]
            for k, (h1, h2, col, t0) in enumerate(rows):
                q = ease((t - t0) / 0.4); y = 640 + k * 300
                if q <= 0: continue
                d.rounded_rectangle((80, y, 1000, y + 250), 30, fill=(250, 248, 242, int(245 * q)), outline=col + (int(255 * q),), width=8)
                d.text((130, y + 45), h1, font=font("InterDisplay-ExtraBold.otf", 62), fill=INK + (int(255 * q),))
                d.text((130, y + 140), h2, font=font("Inter-SemiBold.otf", 40), fill=(90, 98, 95, int(255 * q)))
                cx, cy, r = 920, y + 80, 44
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (int(255 * q),))
                if k == 0: d.line((cx - 20, cy + 2, cx - 4, cy + 18), fill=WHITE, width=10); d.line((cx - 4, cy + 18, cx + 22, cy - 16), fill=WHITE, width=10)
                else: d.text((cx - 14, cy - 40), "?", font=font("InterDisplay-Black.otf", 64), fill=WHITE)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("agree", fr, int(dur * 30), W, H)

def bay(W=1080, H=1920, dur=5.5):
    """Top-down bays: one empty bay outlined, tag 'OPEN PARKING  ₹ ?'."""
    def fr(t):
        im = bgf("img/5.jpg", t, dur, W, H, (0.5, 0.3), 1.0, 1.2).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - 0.4) / 0.4)
        if a > 0:
            pill(d, "OPEN PARKING  ₹ ?", W / 2, 1180, font("InterDisplay-Black.otf", 70), RED, WHITE, a)
        b = ease((t - 1.6) / 0.4)
        if b > 0:
            pill(d, "Ask what you are buying", W / 2, 360, font("InterDisplay-ExtraBold.otf", 56), INK, YEL, b)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("bay", fr, int(dur * 30), W, H)

def fol(): follow(nxt="Tomorrow: why the park-facing flat costs more", dur=5.0)

if __name__ == "__main__":
    for f in sys.argv[1:]: globals()[f]()
