"""Animated graphics for We Tested It #1 (12 Dec 2026 morning): every cost on top of a ₹75 lakh under-construction flat in Gurugram.
Usage: python3 gfx12.py name=dur ...  ; hit times from hits.json (written by prep.py)."""
import sys, json, os
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
M = "/home/claude/trueyards-media/library/media/2026-12-12-morning-"
TOWER = "/home/claude/trueyards-media/library/stock/ty1212-flat-scaffolding.jpg"
LT = (225, 230, 235)

def shade(im, a=150, box=None, r=36):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if box: d.rounded_rectangle(box, r, fill=(8, 18, 32, a))
    else: d.rectangle((0, 0) + im.size, fill=(8, 18, 32, a))
    return Image.alpha_composite(im.convert("RGBA"), ov)

def boxed(d, txt, x, y, f, bg=YEL, fg=INK, pad=(16, 10)):
    bb = d.textbbox((x, y), txt, font=f)
    d.rounded_rectangle((bb[0] - pad[0], bb[1] - pad[1], bb[2] + pad[0], bb[3] + pad[1] + 4), 16, fill=bg + (255,))
    d.text((x, y), txt, font=f, fill=fg + (255,))

def lakh(v):
    s = f"{v:.2f}".rstrip("0").rstrip("."); return f"₹{s} lakh"

def hooktop(dur, W=1080, H=1120):
    """Real tower under construction (bright, frame 0). A price tag card flips ₹75 lakh -> ₹84 lakh on 'eighty-four'."""
    h = HITS.get("e84", 1.6)
    def fr(t):
        im = bgf(TOWER, t, dur, W, H, (0.55, 0.32), 1.0, 1.10).convert("RGBA")
        im = shade(im, 205, (300, 560, 780, 800), 30); d = ImageDraw.Draw(im)
        lf = ImageFont.truetype(PM, 30); nf = font("InterDisplay-Black.otf", 96)
        p = ease((t - h + 0.15) / 0.35)
        d.text((340, 585), "PRICE TAG" if p < 0.5 else "YOU PAY", font=lf, fill=LT + (255,))
        if p < 0.5: d.text((340, 630), "₹75 lakh", font=nf, fill=WHITE + (255,))
        else: boxed(d, "₹84 lakh", 340, 630, nf)
        return im.convert("RGB")
    write("hooktop", fr, round(dur * 30), W, H)

def method(dur, W=1080, H=1920):
    """Blueprint flat on a price tag; the method line, our sum."""
    def fr(t):
        im = bgf(M + "1-4k.jpg", t, dur, W, H, (0.45, 0.15), 1.0, 1.08).convert("RGBA")
        p = ease((t - 0.2) / 0.4)
        if p <= 0: return im.convert("RGB")
        im = shade(im, int(210 * p), (90, 250, 990, 700), 34); d = ImageDraw.Draw(im); al = int(255 * p)
        d.text((150, 290), "WE TESTED IT · OUR SUM", font=ImageFont.truetype(PM, 30), fill=YEL + (al,))
        d.text((150, 345), "One new flat", font=font("InterDisplay-Black.otf", 80), fill=(255, 255, 255, al))
        rows = ["PRICE  ₹75 LAKH", "GURUGRAM, MUNICIPAL AREA", "UNDER CONSTRUCTION", "MALE BUYER · HARYANA RATES"]
        for k, r in enumerate(rows):
            q = ease((t - 0.5 - k * 0.3) / 0.3)
            if q > 0: d.text((150, 470 + k * 50), r, font=ImageFont.truetype(PM, 32), fill=(255, 255, 255, int(255 * q)))
        return im.convert("RGB")
    write("method", fr, round(dur * 30), W, H)

def stack(d, t, x, y, items, wmax=760):
    """Running total: base bar of ₹75 lakh plus yellow blocks that grow in at their hit times."""
    base = 75.0; scale = wmax / 85.0
    d.rounded_rectangle((x, y, x + int(base * scale), y + 90), 14, fill=(255, 255, 255, 235))
    d.text((x + 24, y + 18), "₹75 lakh price", font=font("InterDisplay-ExtraBold.otf", 46), fill=INK + (255,))
    tot = base; cx = x + int(base * scale)
    for lab, v, h in items:
        p = ease((t - h) / 0.6)
        if p <= 0: continue
        w = max(4, int(v * scale * 2.2 * p)) if v < 1 else int(v * scale * p)
        d.rectangle((cx + 4, y, cx + 4 + w, y + 90), fill=YEL + (255,)); cx += w + 4; tot += v * p
    return tot

def gst(dur, W=1080, H=1920):
    h = HITS.get("gst", dur * 0.7)
    def fr(t):
        im = bgf(M + "1-4k.jpg", t, dur, W, H, (0.55, 0.5), 1.12, 1.2, blur=16).convert("RGBA")
        im = shade(im, 150); im = shade(im, 215, (70, 300, 1010, 1060), 34); d = ImageDraw.Draw(im)
        d.text((130, 340), "GST", font=ImageFont.truetype(PM, 34), fill=YEL + (255,))
        d.text((130, 395), "5% while it's being built", font=font("InterDisplay-ExtraBold.otf", 58), fill=WHITE + (255,))
        tot = stack(d, t, 130, 540, [("GST", 3.75, h)])
        q = ease((t - h) / 0.6)
        if q > 0: boxed(d, "+₹3.75 lakh", 130, 700, font("InterDisplay-Black.otf", 80))
        d.text((130, 860), f"RUNNING TOTAL  {lakh(round(tot, 2)).upper()}", font=ImageFont.truetype(PM, 34), fill=LT + (255,))
        d.text((130, 960), "LATER: HOW THIS DROPS", font=ImageFont.truetype(PM, 22), fill=LT + (220,))
        return im.convert("RGB")
    write("gst", fr, round(dur * 30), W, H)

def stamp(dur, W=1080, H=1120):
    h = HITS.get("stamp", dur * 0.7)
    def fr(t):
        im = bgf(M + "2-4k.jpg", t, dur, W, H, (0.45, 0.42), 1.0, 1.08).convert("RGBA")
        im = shade(im, 215, (70, 230, 1010, 820), 34); d = ImageDraw.Draw(im)
        d.text((130, 265), "STAMP DUTY", font=ImageFont.truetype(PM, 34), fill=YEL + (255,))
        d.text((130, 320), "7% in Haryana's cities", font=font("InterDisplay-ExtraBold.otf", 58), fill=WHITE + (255,))
        tot = stack(d, t, 130, 450, [("GST", 3.75, -5), ("Stamp", 5.25, h)])
        q = ease((t - h) / 0.6)
        if q > 0: boxed(d, "+₹5.25 lakh", 130, 600, font("InterDisplay-Black.otf", 80))
        d.text((130, 750), f"RUNNING TOTAL  {lakh(round(tot, 2)).upper()}", font=ImageFont.truetype(PM, 34), fill=LT + (255,))
        return im.convert("RGB")
    write("stamp", fr, round(dur * 30), W, H)

def reg(dur, W=1080, H=1920):
    h = HITS.get("reg", dur * 0.5)
    def fr(t):
        im = bgf(M + "3-4k.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.08).convert("RGBA")
        im = shade(im, 215, (70, 300, 1010, 1080), 34); d = ImageDraw.Draw(im)
        d.text((130, 340), "REGISTRATION FEE", font=ImageFont.truetype(PM, 34), fill=YEL + (255,))
        d.text((130, 395), "Haryana slab, ₹70 to 80 lakh", font=font("InterDisplay-ExtraBold.otf", 52), fill=WHITE + (255,))
        tot = stack(d, t, 130, 540, [("GST", 3.75, -5), ("Stamp", 5.25, -5), ("Reg", 0.40, h)])
        q = ease((t - h) / 0.6)
        if q > 0: boxed(d, "+₹40,000", 130, 700, font("InterDisplay-Black.otf", 80))
        d.text((130, 860), f"TOTAL  {lakh(round(tot, 2)).upper()}", font=ImageFont.truetype(PM, 34), fill=LT + (255,))
        d.text((130, 930), "SOURCES: HARYANA STAMP DUTY AND REGISTRATION", font=ImageFont.truetype(PM, 22), fill=LT + (220,))
        d.text((130, 965), "TABLES (CLEARTAX, HOUSING.COM); GST RATE", font=ImageFont.truetype(PM, 22), fill=LT + (220,))
        d.text((130, 1000), "NOTIFICATION 2019. LOAN AND LEGAL FEES LEFT OUT", font=ImageFont.truetype(PM, 22), fill=LT + (220,))
        return im.convert("RGB")
    write("reg", fr, round(dur * 30), W, H)

def rail(img, focus, num, head, big, small, hk, name, dur, W=1080, H=1920):
    h = HITS.get(hk, dur * 0.5)
    def fr(t):
        im = bgf(img, t, dur, W, H, focus, 1.0, 1.08).convert("RGBA")
        p = ease((t - 0.15) / 0.4)
        im = shade(im, int(215 * p), (70, 300, 1010, 800), 34); d = ImageDraw.Draw(im)
        if p <= 0: return im.convert("RGB")
        al = int(255 * p)
        d.text((130, 340), f"HOW IT DROPS  {num} / 2", font=ImageFont.truetype(PM, 32), fill=YEL + (al,))
        d.text((130, 400), head, font=font("InterDisplay-ExtraBold.otf", 60), fill=(255, 255, 255, al))
        q = ease((t - h) / 0.5)
        if q > 0: boxed(d, big, 130, 540, font("InterDisplay-Black.otf", 84))
        d.text((130, 720), small, font=ImageFont.truetype(PM, 28), fill=LT + (al,))
        return im.convert("RGB")
    write(name, fr, round(dur * 30), W, H)

def woman(dur): rail(M + "2-4k.jpg", (0.4, 0.45), 1, "Woman buyer: 5% stamp duty", "≈ ₹1.5 lakh less", "HARYANA. JOINT NAMES: 6%", "woman", "woman", dur)
def cc(dur): rail(M + "4-4k.jpg", (0.5, 0.0), 2, "Completion certificate", "No GST", "READY FLATS: GST DOES NOT APPLY", "cc", "cc", dur)

def fol(dur): follow(series="We Tested It", slot="Every morning · 8:30 am", nxt="Tomorrow: How They Built It #1", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
