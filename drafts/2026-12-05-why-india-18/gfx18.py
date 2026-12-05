"""Animated graphics for Why India Looks Like This #18 (the chajja: a 75 cm ledge that blocks June sun, not December's).
Look B Emerald Doc (deep green-black, white, accent teal #28c39d). Generic scenes, no names."""
import sys, math
from gfx import write, ease, font, PM, WHITE
from PIL import Image, ImageDraw, ImageFont
TEAL = (40, 195, 157); BG = (8, 22, 18); SUN = (255, 196, 92); INK = (6, 18, 14)
_cache = {}

def view(img, t, dur, W, H, box, z0=1.0, z1=1.06, fx=0.5, fy=0.5):
    """Crop box (x0,y0,x1,y1) of the source scaled to W x H, with a zoom about (fx,fy). Returns frame and a mapper src->frame."""
    if img not in _cache: _cache[img] = Image.open(img).convert("RGB")
    im = _cache[img]; z = z0 + (z1 - z0) * ease(min(1, t / dur) * 0.999 + 0.0) if False else z0 + (z1 - z0) * min(1, t / dur)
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

# image 1 (4K 3072x5504): ledge x 1024..2099, y 2089..2227; window x 1203..1869, y 2253..3123
LEDGE = (1024, 2099, 2089, 2227)

def hook(W=1080, H=960, dur=5.6):
    """Split top: bright facade, ledge low in frame, a teal dimension line draws along the ledge edge."""
    box = (36, 533, 3036, 533 + 3000 * 960 / 1080)
    def fr(t):
        im, m = view("img/1.jpg", t, dur, W, H, box, 1.0, 1.07, 0.5, 0.6); im = im.convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        (ax, ay), (bx, by) = m(LEDGE[0], LEDGE[2] - 40), m(LEDGE[1], LEDGE[2] - 40)
        p = ease((t - 0.15) / 0.6)
        if p > 0:
            xe = ax + (bx - ax) * p
            d.line((ax, ay, xe, ay), fill=TEAL + (255,), width=8)
            d.line((ax, ay - 22, ax, ay + 22), fill=TEAL + (255,), width=8)
            if p > 0.98: d.line((bx, by - 22, bx, by + 22), fill=TEAL + (255,), width=8)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("hook", fr, int(dur * 30), W, H)

def chajja(W=1080, H=1920, dur=3.0):
    """Real apartment block, slow pan up, a CHAJJA label pins onto one ledge."""
    def fr(t):
        im, m = view("img/white.jpg", t, dur, W, H, (300, 300, 2100, 3500), 1.0, 1.1, 0.48, 0.52)
        im = im.convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease((t - 0.5) / 0.35)
        if a > 0:
            px, py = m(1170, 1975)
            d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=TEAL + (int(255 * a),))
            d.line((px, py, px, py - 170 * a), fill=TEAL + (int(255 * a),), width=6)
            pill(d, "CHAJJA", px, py - 170 * a - 110, font("InterDisplay-Black.otf", 84), TEAL, INK, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("chajja", fr, int(dur * 30), W, H)

def section(name, a0, a1, dur, t0=0.5, td=1.2, W=1080, H=1920, note=True, wide_label=None):
    """Side section: wall with a window, the 75 cm ledge, parallel sun rays at the noon sun height, shadow and sunlit glass."""
    S = 4.0  # px per cm
    WX = 700; LY = 700; L = 75 * S; WIN = 150 * S; G0 = LY + 30
    f_big = font("InterDisplay-Black.otf", 170); f_mid = font("InterDisplay-ExtraBold.otf", 52); f_s = font("Inter-SemiBold.otf", 30); f_m = ImageFont.truetype(PM, 34)
    def fr(t):
        p = ease((t - t0) / td); ang = a0 + (a1 - a0) * p; th = math.radians(ang)
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA")
        for y in range(0, H, 80): d.line((0, y, W, y), fill=(255, 255, 255, 8), width=1)
        # rays: parallel lines at angle ang, hitting the wall face x = WX
        dx, dy = math.cos(th), math.sin(th)
        tip = (WX - L, G0)
        shade = min(WIN, L * math.tan(th)) if ang < 89.9 else WIN
        lit0 = G0 + shade
        for k in range(-7, 9):
            # each ray hits the wall at y_hit; draw from far up-left
            yh = G0 + k * 70
            if k == 0: continue
            sx, sy = WX - 900 * dx, yh - 900 * dy
            ex, ey = WX, yh
            if yh > G0 and yh < lit0:  # blocked by ledge: stop the ray at the ledge top
                # find where the ray crosses y = G0 - 30 (ledge top)
                ty = G0 - 30; tx = WX - (yh - ty) / math.tan(th) if ang < 89.9 else WX
                if tx < WX - L: ex, ey = tx, ty
            d.line((sx, sy, ex, ey), fill=SUN + (110,), width=4)
        # grazing ray past the ledge tip
        kx = L / dx if dx > 1e-6 else 1e9; ky = (1650 - G0) / dy; k2 = min(kx, ky)
        d.line((tip[0] - 1100 * dx, tip[1] - 1100 * dy, tip[0] + k2 * dx, tip[1] + k2 * dy), fill=SUN + (255,), width=7)
        # sun disc along the ray direction
        sx, sy = tip[0] - 270 * dx, tip[1] - 270 * dy
        d.ellipse((sx - 46, sy - 46, sx + 46, sy + 46), fill=SUN + (255,))
        # wall and window
        d.rectangle((WX, 250, WX + 90, 1650), fill=(205, 200, 188))
        d.rectangle((WX - 6, G0, WX + 14, G0 + WIN), fill=(40, 60, 70))   # glass
        lit = max(0, G0 + WIN - lit0)
        if lit > 0: d.rectangle((WX - 6, lit0, WX + 14, G0 + WIN), fill=SUN + (255,))
        d.rectangle((WX - L, G0 - 30, WX, G0), fill=(230, 226, 214))   # ledge
        # dimension line under the ledge
        d.line((WX - L, G0 - 70, WX, G0 - 70), fill=WHITE + (200,), width=3)
        d.text((WX - L / 2 - d.textlength("75 cm", font=f_m) / 2, G0 - 120), "75 cm", font=f_m, fill=WHITE)
        d.text((WX + 110, G0 + WIN / 2 - 20), "1.5 m", font=f_m, fill=(200, 210, 205))
        # floor patch of sun inside the room (right of the wall)
        if lit > 0:
            d.polygon([(WX + 90, lit0), (WX + 90, G0 + WIN), (min(W, WX + 90 + (G0 + WIN - 1650 + 1650 - lit0) / math.tan(th)), 1650)], fill=SUN + (60,))
        # angle arc at the ledge tip
        r = 120; d.arc((tip[0] - r, tip[1] - r, tip[0] + r, tip[1] + r), 180, 180 + ang, fill=TEAL + (255,), width=8)
        d.line((tip[0] - 160, tip[1], tip[0], tip[1]), fill=TEAL + (180,), width=3)
        # big angle number
        v = f"{round(ang)}°"; tw = d.textlength(v, font=f_big)
        d.rounded_rectangle((70, 1300, 70 + tw + 50, 1500), 28, fill=TEAL)
        d.text((95, 1300), v, font=f_big, fill=INK)
        d.text((80, 1520), "noon sun height", font=f_mid, fill=WHITE)
        pct = round(100 * lit / WIN)
        lab = wide_label(pct) if wide_label else ("Whole window in shade" if pct == 0 else f"{pct}% of the glass in sun")
        d.rounded_rectangle((70, 1610, 70 + d.textlength(lab, font=f_mid) + 50, 1700), 22, fill=(255, 255, 255))
        d.text((95, 1622), lab, font=f_mid, fill=INK)
        if note:
            d.text((80, 1735), "South-facing window, noon, Delhi (28.6° N)", font=f_s, fill=(170, 190, 182))
            d.text((80, 1772), "Sun height = 90° minus latitude ± 23.4°", font=f_s, fill=(170, 190, 182))
        return im
    write(name, fr, int(dur * 30), W, H)

def june(dur=4.7): section("june", 62, 85, dur, t0=0.3, td=1.4)
def dec(dur=4.5): section("dec", 85, 38, dur, t0=0.4, td=1.8)

def rain(W=1080, H=960, dur=4.5):
    """Split top: rain sheeting off the ledge (middle band of image 4 only)."""
    def fr(t):
        im, m = view("img/4.jpg", t, dur, W, H, (700, 1300, 3072, 1300 + 2372 * 960 / 1080), 1.0, 1.07, 0.6, 0.45)
        return im
    write("rain", fr, int(dur * 30), W, H)

def fol():
    import gfx; gfx.YEL = TEAL
    gfx.follow(series="Why India Looks Like This", slot="Every evening · 6 pm", nxt="#19: why every colony lane has an iron gate", dur=5.0)

if __name__ == "__main__":
    for f in sys.argv[1:]: globals()[f]()
