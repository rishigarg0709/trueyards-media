"""Animated graphics for Before You Sign #7 (lower stamp duty for women). Bright paper cards over the reel's images.
Usage: python3 gfx7.py name=dur ...  ; hit times from hits.json (written by prep.py)."""
import sys, json, os
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont
NAVY = (12, 35, 64); PAPER = (247, 245, 238); GREY = (110, 120, 130); ORANGE = (240, 180, 30)
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}

def hooktop(dur, W=1080, H=1120):
    def fr(t): return bgf("img/1.jpg", t, dur, W, H, (0.3, 0.5), 1.0, 1.16)
    write("hooktop", fr, round(dur * 30), W, H)

def hookfull(dur, W=1080, H=1920):
    """Same flat. Her name. ₹2 lakh cheaper: door close-up keeps pushing in, ₹2 lakh pops on the hit."""
    h = HITS.get("two", 2.3)
    def fr(t):
        im = bgf("img/1.jpg", t, dur, W, H, (0.3, 0.42), 1.25, 1.45).convert("RGBA")
        return im.convert("RGB")
    write("hookfull", fr, round(dur * 30), W, H)

def bars(dur, W=1080, H=1920):
    h1, h2 = HITS.get("six", 1.7), HITS.get("four", 2.9)
    def fr(t):
        im = bgf("img/2.jpg", t, dur, W, H, (0.5, 0.5), 1.0, 1.05, blur=22).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rounded_rectangle((60, 360, 1020, 1330), 40, fill=PAPER + (242,))
        d.text((110, 410), "DELHI · STAMP DUTY", font=ImageFont.truetype(PM, 34), fill=GREY)
        d.text((110, 460), "On a ₹1 crore flat", font=font("InterDisplay-ExtraBold.otf", 60), fill=NAVY)
        L, R, mx = 110, 960, 6.6
        rows = [("Man · 6%", 6, h1, NAVY, "₹6 lakh", WHITE), ("Woman · 4%", 4, h2, YEL, "₹4 lakh", INK)]
        for k, (lab, v, hh, col, num, tc) in enumerate(rows):
            y = 610 + k * 270; a = ease((t - hh + 0.3) / 0.6)
            d.text((L, y), lab, font=font("Inter-SemiBold.otf", 46), fill=NAVY)
            if a > 0:
                bw = int((R - L) * v / mx * a); d.rounded_rectangle((L, y + 70, L + max(bw, 2), y + 200), 22, fill=col + (255,))
                if a > 0.5:
                    tf = font("InterDisplay-Black.otf", 92); d.text((L + 30, y + 82), num, font=tf, fill=tc)
        c = ease((t - h2 - 0.5) / 0.4)
        if c > 0:
            f = font("InterDisplay-ExtraBold.otf", 60); txt = "₹2 lakh less"
            tw = d.textlength(txt, font=f); d.rounded_rectangle((L - 10, 1160, L + tw + 40, 1250), 20, fill=(200, 60, 40, int(255 * c)))
            d.text((L + 15, 1168), txt, font=f, fill=(255, 255, 255, int(255 * c)))
        d.text((L, 1280), "CLEARTAX · HOUSING.COM, 2025 RATES", font=ImageFont.truetype(PM, 24), fill=GREY)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("bars", fr, round(dur * 30), W, H)

def haryana(dur, W=1080, H=1920):
    h1, h2 = HITS.get("seven", 2.2), HITS.get("five", 3.5)
    def fr(t):
        im = bgf("img/3.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.08).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        a = ease(t / 0.4)
        d.rounded_rectangle((60, 380, 1020, 1240), 40, fill=PAPER + (int(238 * a),))
        d.text((110, 430), "HARYANA · CITIES", font=ImageFont.truetype(PM, 34), fill=GREY + (int(255 * a),))
        d.text((110, 480), "Stamp duty", font=font("InterDisplay-ExtraBold.otf", 60), fill=NAVY + (int(255 * a),))
        for k, (lab, num, hh, col, tc) in enumerate((("Men", "7%", h1, NAVY, WHITE), ("Women", "5%", h2, YEL, INK))):
            x = 110 + k * 440; b = ease((t - hh + 0.25) / 0.4)
            d.text((x, 610), lab, font=font("Inter-SemiBold.otf", 50), fill=NAVY + (int(255 * a),))
            if b > 0:
                s = 0.8 + 0.2 * b; bw, bh = int(390 * s), int(330 * s)
                d.rounded_rectangle((x, 690, x + bw, 690 + bh), 30, fill=col + (int(255 * b),))
                tf = font("InterDisplay-Black.otf", int(200 * s)); tw = d.textlength(num, font=tf)
                d.text((x + (bw - tw) / 2, 690 + bh / 2 - 125 * s), num, font=tf, fill=tc + (int(255 * b),))
        d.text((110, 1080), "Rural areas: 5% and 3%", font=font("Inter-SemiBold.otf", 42), fill=GREY + (int(255 * a),))
        d.text((110, 1160), "CLEARTAX · HOUSING.COM, 2025 RATES", font=ImageFont.truetype(PM, 24), fill=GREY + (int(255 * a),))
        return Image.alpha_composite(im, ov).convert("RGB")
    write("haryana", fr, round(dur * 30), W, H)

def jointtop(dur, W=1080, H=1120):
    """Split top: Delhi man 6, joint 5, woman 4; the joint pill lights up."""
    def fr(t):
        im = bgf("img/2.jpg", t, dur, W, H, (0.5, 0.5), 1.0, 1.06, blur=14).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rounded_rectangle((60, 190, 1020, 760), 40, fill=PAPER + (240,))
        d.text((110, 225), "DELHI · STAMP DUTY", font=ImageFont.truetype(PM, 32), fill=GREY)
        b = ease((t - 0.5) / 0.4)
        for k, (lab, num) in enumerate((("Man", "6%"), ("Joint", "5%"), ("Woman", "4%"))):
            x = 110 + k * 300; on = k == 1
            col = YEL if (on and b > 0) else (225, 228, 232)
            sc = 1 + 0.08 * b if on else 1
            bw, bh = int(250 * sc), int(330 * sc); y = 300 - (bh - 330) // 2
            d.rounded_rectangle((x, y, x + bw, y + bh), 28, fill=col + (255,))
            tf = font("InterDisplay-Black.otf", int(120 * sc)); tw = d.textlength(num, font=tf)
            d.text((x + (bw - tw) / 2, y + 60), num, font=tf, fill=NAVY)
            lf = font("Inter-SemiBold.otf", 42); lw = d.textlength(lab, font=lf)
            d.text((x + (bw - lw) / 2, y + bh - 90), lab, font=lf, fill=NAVY)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("jointtop", fr, round(dur * 30), W, H)

def fol(dur): follow(nxt="Tomorrow: who owns the roof above you", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
