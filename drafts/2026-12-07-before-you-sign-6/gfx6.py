"""Animated graphics for Before You Sign #6 (generator backup power and its rate). Look E Blueprint, kept bright.
Usage: python3 gfx6.py name=dur ...  (durations in seconds); hit times come from hits.json written by prep.py."""
import sys, json, math
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont
NAVY = (12, 35, 64); CYAN = (79, 209, 255); PAPER = (244, 248, 252); GREY = (120, 136, 156)
HITS = json.load(open("hits.json")) if __import__("os").path.exists("hits.json") else {}

def hooktop(dur, W=1080, H=960):
    """Split top: tower with the generator at its base, fast push-in, cyan power line draws up the facade."""
    def fr(t):
        im = bgf("img/1.jpg", t, dur, W, H, (0.42, 0.78), 1.0, 1.16).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        p = ease((t - 0.15) / 1.1)
        if p > 0:
            x = 690; y0 = 900; y1 = 900 - int(760 * p)
            for wdt, al in ((26, 60), (14, 120), (6, 255)): d.line((x, y0, x, y1), fill=CYAN + (al,), width=wdt)
            d.ellipse((x - 14, y1 - 14, x + 14, y1 + 14), fill=WHITE + (255,))
        return Image.alpha_composite(im, ov).convert("RGB")
    write("hooktop", fr, round(dur * 30), W, H)

def bars(dur, W=1080, H=1920):
    """Grid ₹7 vs generator ₹11 to ₹25 per unit. Bar 2 grows to 11, then stretches to 25 on the hit."""
    h1, h2, h3 = HITS.get("seven", 0.3), HITS.get("eleven", 1.4), HITS.get("twentyfive", 2.2)
    def fr(t):
        im = bgf("img/1.jpg", t, dur, W, H, (0.5, 0.5), 1.0, 1.05, blur=22).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rounded_rectangle((60, 380, 1020, 1330), 40, fill=PAPER + (240,))
        d.text((110, 430), "WHAT ONE UNIT COSTS", font=ImageFont.truetype(PM, 34), fill=GREY)
        d.text((110, 480), "Rupees per unit (kWh)", font=font("InterDisplay-ExtraBold.otf", 54), fill=NAVY)
        mx = 25.0; L = 110; R = 960
        # grid bar
        a = ease((t - h1) / 0.6)
        d.text((L, 610), "Grid power", font=font("Inter-SemiBold.otf", 44), fill=NAVY)
        if a > 0:
            bw = int((R - L) * 7 / mx * a); d.rounded_rectangle((L, 680, L + max(bw, 2), 800), 20, fill=NAVY + (255,))
            d.text((L + bw + 24, 688), "₹7", font=font("InterDisplay-Black.otf", 96), fill=NAVY)
        # generator bar
        d.text((L, 880), "Generator power (reported)", font=font("Inter-SemiBold.otf", 44), fill=NAVY)
        b = ease((t - h2) / 0.5); c = ease((t - h3) / 0.7)
        if b > 0:
            v = 11 * b + (25 - 11) * c; bw = int((R - L) * v / mx)
            lo = int((R - L) * 11 / mx * b)
            d.rounded_rectangle((L, 950, L + max(bw, 2), 1070), 20, fill=YEL + (255,))
            if c > 0.02: d.rounded_rectangle((L, 950, L + lo, 1070), 20, fill=(240, 180, 30, 255))
            lab = "₹11" if c < 0.05 else f"₹11 to ₹{round(v)}"
            tf = font("InterDisplay-Black.otf", 80); tw = d.textlength(lab, font=tf)
            tx = L + bw - tw - 24 if bw > tw + 60 else L + bw + 24
            d.text((tx, 965), lab, font=tf, fill=NAVY)
        if c > 0.95:
            d.text((L, 1120), "Up to 3.5x the grid rate", font=font("InterDisplay-ExtraBold.otf", 56), fill=(200, 60, 40))
        d.text((L, 1230), "MILLENNIUM POST 2017, 2018 · REPUBLIC WORLD 2023", font=ImageFont.truetype(PM, 24), fill=GREY)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("bars", fr, round(dur * 30), W, H)

def meters(dur, W=1080, H=1920):
    """UP rule: one meter per flat, ticks on one by one, blueprint lines."""
    def fr(t):
        im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
        for x in range(0, W, 60): d.line((x, 0, x, H), fill=(22, 50, 84), width=1)
        for y in range(0, H, 60): d.line((0, y, W, y), fill=(22, 50, 84), width=1)
        a = ease(t / 0.4)
        d.text((90, 330), "UTTAR PRADESH", font=ImageFont.truetype(PM, 40), fill=tuple(int(v * a) for v in CYAN))
        d.text((90, 390), "New society connections", font=font("InterDisplay-Black.otf", 72), fill=tuple(int(v * a) for v in WHITE))
        # tower outline with 5 floors x 4 flats
        x0, y0, cw, ch = 150, 520, 195, 130
        d.rectangle((x0 - 20, y0 - 20, x0 + 4 * cw + 20, y0 + 5 * ch + 20), outline=WHITE, width=5)
        for r in range(5):
            for c in range(4):
                k = r * 4 + c; q = ease((t - 0.5 - k * 0.11) / 0.25)
                bx, by = x0 + c * cw, y0 + r * ch
                d.rectangle((bx + 8, by + 8, bx + cw - 8, by + ch - 8), outline=(140, 180, 220), width=3)
                if q > 0:
                    rr = int(30 * q); cx, cy = bx + cw // 2, by + ch // 2
                    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=CYAN, outline=WHITE, width=3)
                    if q > 0.9: d.line((cx - 12, cy + 1, cx - 3, cy + 10, cx + 14, cy - 10), fill=NAVY, width=6)
        b = ease((t - 3.0) / 0.4)
        if b > 0:
            f = font("InterDisplay-ExtraBold.otf", 58); txt = "Own meter per flat"
            tw = d.textlength(txt, font=f)
            d.rounded_rectangle((90, 1230, 90 + tw + 60, 1330), 20, fill=YEL)
            d.text((120, 1240), txt, font=f, fill=INK)
            d.text((90, 1350), "at the official tariff", font=font("InterDisplay-ExtraBold.otf", 58), fill=WHITE)
        d.text((90, 1440), "UPERC SUPPLY CODE AMENDMENT 13, 2018", font=ImageFont.truetype(PM, 26), fill=(170, 200, 230))
        return im
    write("meters", fr, round(dur * 30), W, H)

def metertop(dur, W=1080, H=1120):
    """Split top: the society meter room, slow push-in towards the changeover panel."""
    def fr(t):
        return bgf("img/2.jpg", t, dur, W, H, (0.55, 0.55), 1.0, 1.12)
    write("metertop", fr, round(dur * 30), W, H)

def fol(dur): follow(nxt="Tomorrow: why homes go in the wife's name", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
