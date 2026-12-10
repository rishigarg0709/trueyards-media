"""Animated graphics for Before You Sign #8 (who owns the roof above a builder floor).
Usage: python3 gfx8.py name=dur ...  ; hit times from hits.json (written by prep.py)."""
import sys, json, os, math
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
NAVY = (12, 35, 64); PAPER = (247, 245, 238); GREY = (110, 120, 130); RED = (200, 60, 40)
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
_c = {}

def bgt(img, t, dur, W, H, focus=(0.5, 0.5), z0=1.0, z1=1.08):
    """Like bgf, but also returns a mapper from source-image fractions to frame pixels."""
    if (img, W, H) not in _c:
        im = Image.open(img).convert("RGB"); r = max(W * 1.2 / im.width, H * 1.2 / im.height)
        _c[(img, W, H)] = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = _c[(img, W, H)]; z = z0 + (z1 - z0) * min(1, t / dur); vw, vh = W * 1.2 / z, H * 1.2 / z
    x0 = (b.width - vw) * focus[0]; y0 = (b.height - vh) * focus[1]
    fr = b.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)
    def mp(fx, fy): return ((fx * b.width - x0) * W / vw, (fy * b.height - y0) * H / vh)
    return fr, mp

# roof slab of the hook building in img/1c.jpg, as fractions (traced on a 600x650 preview)
ROOF = [(140 / 600, 262 / 650), (272 / 600, 266 / 650), (275 / 600, 285 / 650), (497 / 600, 298 / 650),
        (470 / 600, 333 / 650), (258 / 600, 340 / 650), (190 / 600, 300 / 650), (140 / 600, 283 / 650)]

def roofline(im, mp, a, pulse):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    pts = [mp(x, y) for x, y in ROOF]
    d.polygon(pts, fill=YEL + (int(70 * a),))
    d.line(pts + [pts[0]], fill=YEL + (int(255 * a),), width=int(8 + 3 * pulse), joint="curve")
    g = ov.filter(ImageFilter.GaussianBlur(6))
    return Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"), g), ov)

def hooktop(dur, W=1080, H=1120):
    def fr(t):
        im, mp = bgt("img/1c.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.12)
        a = ease((t - 0.9) / 0.4); p = 0.5 + 0.5 * math.sin(t * 6)
        return roofline(im, mp, a, p).convert("RGB") if a > 0 else im
    write("hooktop", fr, round(dur * 30), W, H)

def stack(d, x, y, top_on, roof_state, a=1.0, roof_txt=""):
    """Builder floor: ground plus 3 floors plus the roof. top_on: 0..1 highlight of the top floor.
    roof_state: 0 dashed question, 1 red 'not yours', 2 yellow label."""
    fw, fh = 520, 120; labels = ["Top floor", "Second floor", "First floor", "Ground floor"]
    lf = font("Inter-SemiBold.otf", 40)
    for i, lab in enumerate(labels):
        yy = y + 150 + i * (fh + 14)
        col = YEL if (i == 0 and top_on > 0) else (222, 226, 230)
        d.rounded_rectangle((x, yy, x + fw, yy + fh), 18, fill=col + (int(255 * a),))
        d.text((x + 30, yy + 36), lab, font=lf, fill=NAVY + (int(255 * a),))
        if i == 0 and top_on > 0:
            tf = font("InterDisplay-ExtraBold.otf", 40); tx = "BOUGHT"
            d.rounded_rectangle((x + fw - 210, yy + 30, x + fw - 24, yy + 90), 14, fill=NAVY + (int(255 * top_on),))
            d.text((x + fw - 117 - d.textlength(tx, font=tf) / 2, yy + 36), tx, font=tf, fill=WHITE + (int(255 * top_on),))
    ry = y + 20
    if roof_state == 0:
        for k in range(0, fw, 40): d.line((x + k, ry + 110, x + k + 22, ry + 110), fill=NAVY + (int(255 * a),), width=6)
        d.text((x + 30, ry + 40), "Roof  ?", font=font("InterDisplay-ExtraBold.otf", 52), fill=NAVY + (int(255 * a),))
    else:
        col = RED if roof_state == 1 else YEL; tc = WHITE if roof_state == 1 else INK
        d.rounded_rectangle((x, ry + 20, x + fw, ry + 112), 18, fill=col + (int(255 * a),))
        d.text((x + 30, ry + 36), roof_txt, font=font("InterDisplay-ExtraBold.otf", 42), fill=tc + (int(255 * a),))

def story(dur, W=1080, H=1920):
    """Line 2: a common case, family buys the top floor. Aerial colony behind, building diagram on paper, top floor lights up."""
    h = HITS.get("top", 2.0)
    def fr(t):
        im = bgf("img/4.jpg", t, dur, W, H, (0.5, 0.55), 1.0, 1.08).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); a = ease(t / 0.35)
        d.rounded_rectangle((220, 400, 860, 1180), 40, fill=PAPER + (int(240 * a),))
        d.text((270, 440), "A COMMON CASE · DELHI", font=ImageFont.truetype(PM, 30), fill=GREY + (int(255 * a),))
        stack(d, 280, 470, ease((t - h + 0.1) / 0.35), 0, a)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("story", fr, round(dur * 30), W, H)

def owner(dur, W=1080, H=1920):
    """Line 5: the roof belongs to whoever the deed gives it to. Roof turns from '?' to 'Owner: per the sale deed'."""
    h = HITS.get("deed", 2.5)
    def fr(t):
        im = bgf("img/2c.jpg", t, dur, W, H, (0.5, 0.5), 1.05, 1.12, blur=16).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); a = ease(t / 0.3)
        d.rounded_rectangle((220, 380, 860, 1180), 40, fill=PAPER + (int(240 * a),))
        d.text((270, 420), "WHO OWNS THE ROOF?", font=ImageFont.truetype(PM, 30), fill=GREY + (int(255 * a),))
        b = ease((t - h + 0.1) / 0.35)
        stack(d, 280, 470, 1, 2 if b > 0 else 0, a, "Owner: as per the deed")
        return Image.alpha_composite(im, ov).convert("RGB")
    write("owner", fr, round(dur * 30), W, H)

def deed(dur, W=1080, H=1920):
    """Line 6: deed close-up on the highlighted line, then the court wording card pops."""
    h = HITS.get("without", 2.0)
    def fr(t):
        im = bgf("img/3c.jpg", t, dur, W, H, (0.42, 0.5), 1.0, 1.22).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); b = ease((t - h + 0.2) / 0.35)
        if b > 0:
            s = 0.92 + 0.08 * b
            d.rounded_rectangle((70, 380, 1010, 900), 36, fill=PAPER + (int(244 * b),))
            d.text((120, 420), "DELHI HIGH COURT · 2019", font=ImageFont.truetype(PM, 32), fill=GREY + (int(255 * b),))
            d.text((120, 480), "Floors sold", font=font("InterDisplay-ExtraBold.otf", int(66 * s)), fill=NAVY + (int(255 * b),))
            tf = font("InterDisplay-Black.otf", int(76 * s)); y = 580
            for ln in ("“without roof or", "terrace rights”"):
                tw = d.textlength(ln, font=tf); bb = d.textbbox((120, y), ln, font=tf)
                d.rounded_rectangle((bb[0] - 14, bb[1] - 10, bb[2] + 14, bb[3] + 14), 16, fill=YEL + (int(255 * b),))
                d.text((120, y), ln, font=tf, fill=INK + (int(255 * b),)); y += 110
        return Image.alpha_composite(im, ov).convert("RGB")
    write("deed", fr, round(dur * 30), W, H)

def haryanatop(dur, W=1080, H=1120, name="haryanatop"):
    """Split top (line 7): real Delhi rooftops panorama, card 'Haryana: rooftop meant to stay open to every floor owner'."""
    def fr(t):
        im = bgf("img/rooftops.jpg", t, dur, W, H, (0.5, 0.4), 1.0, 1.08).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); a = ease((t - 0.2) / 0.4)
        d.rounded_rectangle((70, 200, 1010, 560), 36, fill=PAPER + (int(238 * a),))
        d.text((120, 236), "HARYANA", font=ImageFont.truetype(PM, 34), fill=GREY + (int(255 * a),))
        d.text((120, 290), "Rooftop meant to stay", font=font("InterDisplay-ExtraBold.otf", 58), fill=NAVY + (int(255 * a),))
        tf = font("InterDisplay-Black.otf", 62); txt = "open to every floor"
        bb = d.textbbox((120, 380), txt, font=tf)
        d.rounded_rectangle((bb[0] - 12, bb[1] - 10, bb[2] + 12, bb[3] + 14), 14, fill=YEL + (int(255 * a),))
        d.text((120, 380), txt, font=tf, fill=INK + (int(255 * a),))
        d.text((120, 490), "THE TRIBUNE, 24 MAY 2023", font=ImageFont.truetype(PM, 24), fill=GREY + (int(255 * a),))
        return Image.alpha_composite(im, ov).convert("RGB")
    write(name, fr, round(dur * 30), W, H)

def haryanafull(dur): haryanatop(dur, 1080, 1920, "haryanafull")

def fol(dur): follow(nxt="Tomorrow: Property News #2", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
