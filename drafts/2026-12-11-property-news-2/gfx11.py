"""Animated graphics for Property News #2 (11 Dec 2026 morning): rate pass-through and the EMI vs tenure choice.
Usage: python3 gfx11.py name=dur ...  ; hit times from hits.json (written by prep.py)."""
import sys, json, os, math
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
NAVY = (12, 35, 64); GREY = (170, 180, 190)
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
M = "/home/claude/trueyards-media/library/media/2026-12-11-morning-"
BANK = "/home/claude/trueyards-media/library/stock/ty1211-bank-tower.jpg"

def shade(im, a=150, box=None, r=36):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if box: d.rounded_rectangle(box, r, fill=(8, 18, 32, a))
    else: d.rectangle((0, 0) + im.size, fill=(8, 18, 32, a))
    return Image.alpha_composite(im.convert("RGBA"), ov)

def ctext(d, txt, y, f, fill, W=1080, shadow=True):
    x = (W - d.textlength(txt, font=f)) / 2
    if shadow:
        for ox, oy in ((0, 4), (2, 3)): d.text((x + ox, y + oy), txt, font=f, fill=(0, 0, 0, 150))
    d.text((x, y), txt, font=f, fill=fill); return x

def boxed(d, txt, x, y, f, bg=YEL, fg=INK, pad=(16, 10)):
    bb = d.textbbox((x, y), txt, font=f)
    d.rounded_rectangle((bb[0] - pad[0], bb[1] - pad[1], bb[2] + pad[0], bb[3] + pad[1] + 4), 16, fill=bg + (255,))
    d.text((x, y), txt, font=f, fill=fg + (255,))

def hooktop(dur, W=1080, H=1120):
    """Loan statement; a card where the EMI stays the same while 'EMIs left' counts 240 -> 266."""
    def fr(t):
        im = bgf(M + "1-4k.jpg", t, dur, W, H, (0.42, 0.55), 1.15, 1.25).convert("RGBA")
        a = ease((t - 0.5) / 0.4)
        if a <= 0: return im.convert("RGB")
        im = shade(im, int(200 * a), (110, 560, 970, 800), 30); d = ImageDraw.Draw(im)
        lf = ImageFont.truetype(PM, 30); nf = font("InterDisplay-Black.otf", 84)
        d.text((150, 585), "YOUR EMI", font=lf, fill=(220, 225, 230, int(255 * a)))
        d.text((150, 630), "₹42,290", font=nf, fill=(255, 255, 255, int(255 * a)))
        d.text((150, 735), "SAME", font=lf, fill=(220, 225, 230, int(255 * a)))
        p = ease((t - 1.1) / 1.4); n = round(240 + 26 * p)
        d.text((600, 585), "EMIs LEFT", font=lf, fill=(220, 225, 230, int(255 * a)))
        if p > 0.02: boxed(d, str(n), 600, 630, nf)
        else: d.text((600, 630), str(n), font=nf, fill=(255, 255, 255, int(255 * a)))
        if p > 0.98: d.text((600, 735), "+26", font=lf, fill=YEL + (255,))
        return im.convert("RGB")
    write("hooktop", fr, round(dur * 30), W, H)

BANKS = ["Bank of Baroda", "Bank of India", "Canara Bank", "Indian Bank", "Punjab National Bank", "Union Bank of India", "Indian Overseas Bank*"]
def rates(dur, W=1080, H=1920):
    def fr(t):
        im = bgf(BANK, t, dur, W, H, (0.5, 0.35), 1.0, 1.08, blur=10).convert("RGBA")
        im = shade(im, 120); im = shade(im, 215, (70, 250, 1010, 1470), 34); d = ImageDraw.Draw(im)
        sf = ImageFont.truetype(PM, 30); tf = font("InterDisplay-Black.otf", 64); rf = font("Inter-SemiBold.otf", 44)
        d.text((120, 290), "WEEK OF 4 TO 10 DEC 2026", font=sf, fill=YEL + (255,))
        d.text((120, 340), "Home loan rates, repo-linked", font=font("InterDisplay-ExtraBold.otf", 50), fill=WHITE + (255,))
        for k, b in enumerate(BANKS):
            p = ease((t - 0.35 - k * 0.32) / 0.35)
            if p <= 0: continue
            y = 460 + k * 120; x = 120 - int(60 * (1 - p)); al = int(255 * p)
            d.text((x, y), b, font=rf, fill=(255, 255, 255, al))
            if p > 0.6: boxed(d, "+0.50%", 790, y, font("InterDisplay-Black.otf", 46))
            d.line((120, y + 92, 960, y + 92), fill=(255, 255, 255, 40), width=2)
        d.text((120, 1300), "*RAISED OR ANNOUNCED. NEW RATE FROM 12 DEC", font=ImageFont.truetype(PM, 22), fill=(220, 225, 230, 230))
        d.text((120, 1340), "SOURCES: OUTLOOK MONEY, 7 DEC; PSU CONNECT, 8 DEC", font=ImageFont.truetype(PM, 22), fill=(220, 225, 230, 230))
        d.text((120, 1380), "AFTER RBI'S REPO HIKE TO 6%, 4 DEC", font=ImageFont.truetype(PM, 22), fill=(220, 225, 230, 230))
        return im.convert("RGB")
    write("rates", fr, round(dur * 30), W, H)

def emis(dur, W=1080, H=1920):
    """Row of envelopes stretching away; 240 EMIs then +26 more."""
    h = HITS.get("six", dur * 0.6)
    def fr(t):
        im = bgf(M + "3-4k.jpg", t, dur, W, H, (0.5, 0.5), 1.0, 1.12).convert("RGBA")
        im = shade(im, 70); d = ImageDraw.Draw(im)
        sf = ImageFont.truetype(PM, 28); nf = font("InterDisplay-Black.otf", 150)
        p = ease((t - 0.2) / 0.5)
        if p > 0:
            im = shade(im, int(200 * p), (110, 300, 970, 760), 34); d = ImageDraw.Draw(im)
            d.text((160, 330), "EMIs TO PAY", font=sf, fill=(225, 230, 235, int(255 * p)))
            q = ease((t - h + 0.3) / 1.0); n = round(240 + 26 * q)
            if q > 0.01: boxed(d, str(n), 160, 390, nf)
            else: d.text((160, 390), "240", font=nf, fill=(255, 255, 255, int(255 * p)))
            if q > 0.95: d.text((560, 470), "+26 EMIs", font=font("InterDisplay-ExtraBold.otf", 72), fill=YEL + (255,))
            d.text((160, 630), "₹50 LAKH · 20 YEARS · 8.15% TO 8.65%", font=ImageFont.truetype(PM, 24), fill=(225, 230, 235, 235))
            d.text((160, 672), "STANDARD EMI FORMULA, EMI KEPT AT ₹42,290", font=ImageFont.truetype(PM, 24), fill=(225, 230, 235, 235))
        return im.convert("RGB")
    write("emis", fr, round(dur * 30), W, H)

def paths(dur, W=1080, H=1120):
    """Two paths at the same 0.5% hike: keep EMI (+26 EMIs, about 11.1 lakh) vs raise EMI (+1,577 a month, about 3.8 lakh)."""
    def fr(t):
        im = bgf(M + "1-4k.jpg", t, dur, W, H, (0.5, 0.6), 1.1, 1.18, blur=14).convert("RGBA")
        im = shade(im, 170); d = ImageDraw.Draw(im)
        sf = ImageFont.truetype(PM, 26); hf = font("InterDisplay-ExtraBold.otf", 44); nf = font("InterDisplay-Black.otf", 62)
        d.text((80, 235), "SAME 0.5% HIKE, TWO WAYS TO PAY", font=sf, fill=YEL + (255,))
        cols = [("Keep the EMI", "+26 EMIs", "≈ ₹11.1 lakh more", 0.2), ("Raise the EMI", "+₹1,577 / month", "≈ ₹3.8 lakh more", 0.6)]
        for k, (h1, n1, n2, t0) in enumerate(cols):
            p = ease((t - t0) / 0.4)
            if p <= 0: continue
            x = 70 + k * 480; y = 285 + int(40 * (1 - p)); al = int(255 * p)
            box = Image.new("RGBA", im.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
            bd.rounded_rectangle((x, y, x + 460, y + 310), 28, fill=(255, 255, 255, int(28 * p)), outline=(255, 255, 255, int(90 * p)), width=3)
            im = Image.alpha_composite(im, box); d = ImageDraw.Draw(im)
            d.text((x + 30, y + 30), h1, font=hf, fill=(255, 255, 255, al))
            d.text((x + 30, y + 110), n1, font=font("InterDisplay-Black.otf", 54 if k else 62), fill=(255, 255, 255, al))
            d.text((x + 30, y + 200), n2, font=font("Inter-SemiBold.otf", 40), fill=(225, 230, 235, al))
        g = ease((t - HITS.get("seven", dur * 0.7) + 0.2) / 0.4)
        if g > 0:
            f = font("InterDisplay-Black.otf", 70); txt = "Gap: about ₹7 lakh"; x = (W - d.textlength(txt, font=f)) / 2
            boxed(d, txt, x, 635 + int(30 * (1 - g)), f)
        d.text((80, 755), "ILLUSTRATION FOR A NEW ₹50 LAKH, 20-YEAR LOAN", font=ImageFont.truetype(PM, 22), fill=(225, 230, 235, 230))
        return im.convert("RGB")
    write("paths", fr, round(dur * 30), W, H)

def choice(dur, W=1080, H=1920):
    """RBI rule: at reset, the borrower chooses. Three options tick on as they are spoken."""
    hs = [HITS.get("higher", 2.4), HITS.get("longer", 3.2), HITS.get("both", 4.0)]
    def fr(t):
        im = bgf(M + "4-4k.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.1).convert("RGBA")
        p = ease((t - 0.2) / 0.4)
        im = shade(im, int(215 * p), (90, 300, 990, 1060), 34); d = ImageDraw.Draw(im)
        if p <= 0: return im.convert("RGB")
        al = int(255 * p)
        d.text((150, 340), "RBI RULE SINCE 2023", font=ImageFont.truetype(PM, 30), fill=YEL + (al,))
        d.text((150, 395), "At reset, you choose:", font=font("InterDisplay-ExtraBold.otf", 56), fill=(255, 255, 255, al))
        for k, lab in enumerate(["Higher EMI", "Longer loan", "Or both"]):
            on = t >= hs[k] - 0.05; y = 530 + k * 150
            d.rounded_rectangle((150, y, 230, y + 80), 18, fill=YEL + (255,) if on else (255, 255, 255, int(50 * p)))
            if on: d.line(((168, y + 42), (186, y + 60), (214, y + 22)), fill=INK + (255,), width=10, joint="curve")
            d.text((270, y + 6), lab, font=font("InterDisplay-ExtraBold.otf", 60), fill=(255, 255, 255, al if on else int(120 * p)))
        d.text((150, 990), "RBI CIRCULAR, 18 AUG 2023, FLOATING-RATE EMI LOANS", font=ImageFont.truetype(PM, 22), fill=(225, 230, 235, al))
        return im.convert("RGB")
    write("choice", fr, round(dur * 30), W, H)

def fol(dur): follow(series="Property News", slot="Every morning · 8:30 am", nxt="Tomorrow: hidden costs of a ₹75 lakh flat", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
