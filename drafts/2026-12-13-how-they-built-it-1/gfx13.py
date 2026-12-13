"""Animated graphics for How They Built It #1 (13 Dec 2026 morning): how a steel company built Jamshedpur.
Usage: python3 gfx13.py name=dur ...  ; hit times from hits.json (written by prep.py)."""
import sys, json, os
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
M = "/home/claude/trueyards-media/library/media/2026-12-13-morning-"
AVE = "/home/claude/trueyards-media/library/stock/ty1213-jsr-avenue.jpg"
LT = (225, 230, 235)
BAND1 = os.path.abspath("img/m1band.jpg"); BAND5 = os.path.abspath("img/m5band.jpg")

def shade(im, a=150, box=None, r=36):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if box: d.rounded_rectangle(box, r, fill=(8, 18, 32, a))
    else: d.rectangle((0, 0) + im.size, fill=(8, 18, 32, a))
    return Image.alpha_composite(im.convert("RGBA"), ov)

def boxed(d, txt, x, y, f, bg=YEL, fg=INK, pad=(16, 10)):
    bb = d.textbbox((x, y), txt, font=f)
    d.rounded_rectangle((bb[0] - pad[0], bb[1] - pad[1], bb[2] + pad[0], bb[3] + pad[1] + 4), 16, fill=bg + (255,))
    d.text((x, y), txt, font=f, fill=fg + (255,))

def ctext(d, txt, y, f, col, W=1080):
    d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col)

def hooktop(dur, W=1080, H=1120):
    """Real bright tree-lined Jamshedpur road, slow push-in (frame 0). Census kicker under the hook text."""
    def fr(t):
        im = bgf(AVE, t, dur, W, H, (0.5, 0.55), 1.0, 1.10).convert("RGBA")
        im = shade(im, 170, (250, 560, 830, 640), 22); d = ImageDraw.Draw(im)
        ctext(d, "13,37,131 PEOPLE · CENSUS 2011", 578, ImageFont.truetype(PM, 30), LT + (255,))
        return im.convert("RGB")
    write("hooktop", fr, round(dur * 30), W, H)

def onlyone(dur, W=1080, H=1920):
    """Old town plan as texture; card: India's million-plus cities, a counter lands on 1 of 1."""
    h = HITS.get("only", 1.2)
    def fr(t):
        im = bgf(M + "4-4k.jpg", t, dur, W, H, (0.5, 0.45), 1.05, 1.13).convert("RGBA")
        p = ease((t - 0.1) / 0.4); im = shade(im, int(215 * p), (80, 330, 1000, 900), 34); d = ImageDraw.Draw(im)
        if p <= 0: return im.convert("RGB")
        al = int(255 * p)
        d.text((140, 380), "INDIA'S MILLION-PLUS CITIES", font=ImageFont.truetype(PM, 32), fill=YEL + (al,))
        d.text((140, 440), "with no municipal", font=font("InterDisplay-ExtraBold.otf", 66), fill=(255, 255, 255, al))
        d.text((140, 520), "corporation", font=font("InterDisplay-ExtraBold.otf", 66), fill=(255, 255, 255, al))
        q = ease((t - h) / 0.4)
        if q > 0: boxed(d, "Only 1: Jamshedpur", 140, 650, font("InterDisplay-Black.otf", 80))
        d.text((140, 820), "SOURCE: CENSUS 2011, WIKIPEDIA", font=ImageFont.truetype(PM, 24), fill=LT + (al,))
        return im.convert("RGB")
    write("onlyone", fr, round(dur * 30), W, H)

def y1904(dur, W=1080, H=1920):
    """Survey camp at a river bend; year slam 1904 on 'nineteen-oh-four'."""
    h = HITS.get("y1904", 1.0)
    def fr(t):
        im = bgf(BAND1, t, dur, W, H, (0.5, 0.5), 1.0, 1.08).convert("RGBA"); d = ImageDraw.Draw(im)
        q = ease((t - h + 0.1) / 0.25)
        if q > 0:
            s = int(260 + 80 * (1 - q)); f = font("InterDisplay-Black.otf", s)
            d.text(((W - d.textlength("1904", font=f)) / 2 + 4, 330 + 6), "1904", font=f, fill=(0, 0, 0, int(160 * q)))
            d.text(((W - d.textlength("1904", font=f)) / 2, 330), "1904", font=f, fill=YEL + (int(255 * q),))
            f2 = ImageFont.truetype(PM, 32); tx = "THE SEARCH FOR A SITE BEGINS"
            im = shade(im, int(170 * q), ((W - d.textlength(tx, font=f2)) / 2 - 24, 640, (W + d.textlength(tx, font=f2)) / 2 + 24, 700), 16)
            d = ImageDraw.Draw(im); ctext(d, tx, 652, f2, (255, 255, 255, int(255 * q)))
        return im.convert("RGB")
    write("y1904", fr, round(dur * 30), W, H)

def letter(dur, W=1080, H=1920):
    """The letter on a desk, then the hand-drawn plan with wide avenues; the asked-for words appear as spoken."""
    keys = [("wide streets", "wide"), ("shady trees", "shady"), ("parks", "parks"), ("football grounds", "football")]
    cut = HITS.get("parks", dur * 0.5) - 0.1
    def fr(t):
        if t < cut: im = bgf(M + "2-4k.jpg", t, dur, W, H, (0.5, 0.45), 1.15, 1.25)
        else: im = bgf(M + "4-4k.jpg", t - cut, dur, W, H, (0.5, 0.45), 1.10, 1.20)
        im = im.convert("RGBA"); im = shade(im, 190, (90, 300, 990, 300 + 120 + 4 * 92), 34); d = ImageDraw.Draw(im)
        d.text((140, 330), "THE FOUNDER'S LETTER ASKED FOR", font=ImageFont.truetype(PM, 30), fill=YEL + (255,))
        for k, (txt, hk) in enumerate(keys):
            q = ease((t - HITS.get(hk, 1 + k) + 0.05) / 0.3)
            if q > 0:
                y = 400 + k * 92 + int(20 * (1 - q))
                d.text((140, y), "✓ " if False else "", font=font("InterDisplay-Black.otf", 68), fill=YEL)
                d.rectangle((140, y + 22, 158, y + 40), fill=YEL + (int(255 * q),))
                d.text((180, y), txt, font=font("InterDisplay-ExtraBold.otf", 64), fill=(255, 255, 255, int(255 * q)))
        return im.convert("RGB")
    write("letter", fr, round(dur * 30), W, H)

def steel(dur, W=1080, H=1120):
    """1910s blast furnace; 1912 then Sakchi -> Jamshedpur, 1919."""
    h1, h2 = HITS.get("y1912", 0.8), HITS.get("y1919", 2.5)
    def fr(t):
        im = bgf(M + "3-4k.jpg", t, dur, W, H, (0.5, 0.4), 1.0, 1.08).convert("RGBA")
        im = shade(im, 200, (120, 250, 960, 570), 30); d = ImageDraw.Draw(im)
        q1 = ease((t - h1 + 0.1) / 0.3); q2 = ease((t - h2 + 0.1) / 0.3)
        if q2 <= 0 and q1 > 0:
            ctext(d, "FIRST STEEL INGOT", 290, ImageFont.truetype(PM, 32), YEL + (int(255 * q1),))
            ctext(d, "1912", 340, font("InterDisplay-Black.otf", 180), (255, 255, 255, int(255 * q1)))
        if q2 > 0:
            ctext(d, "RENAMED IN 1919", 290, ImageFont.truetype(PM, 32), YEL + (int(255 * q2),))
            f = font("InterDisplay-Black.otf", 92)
            ctext(d, "Sakchi", 345, f, (200, 205, 210, int(255 * q2)))
            fb = font("InterDisplay-Black.otf", 92); tx = "→ Jamshedpur"
            boxed(d, tx, (W - d.textlength(tx, font=fb)) / 2, 455, fb)
        return im.convert("RGB")
    write("steel", fr, round(dur * 30), W, H)

def utility(dur, W=1080, H=1920):
    """The real avenue (tighter crop); three ticks as spoken: water, waste, roads."""
    keys = [("Water", "water"), ("Waste", "waste"), ("Roads", "roads")]
    def fr(t):
        im = bgf(AVE, t, dur, W, H, (0.35, 0.35), 1.25, 1.35).convert("RGBA")
        im = shade(im, 200, (90, 320, 990, 860), 34); d = ImageDraw.Draw(im)
        d.text((140, 360), "RUN BY THE COMPANY'S UTILITY ARM", font=ImageFont.truetype(PM, 29), fill=YEL + (255,))
        d.text((140, 410), "in its leased area, today", font=font("Inter-SemiBold.otf", 44), fill=LT + (255,))
        for k, (txt, hk) in enumerate(keys):
            q = ease((t - HITS.get(hk, 1 + k) + 0.05) / 0.3)
            if q > 0: boxed(d, "✓ " + txt if False else txt, 160, 520 + k * 110, font("InterDisplay-Black.otf", 76))
        d.text((140, 880 - 40), "", font=ImageFont.truetype(PM, 24), fill=LT)
        return im.convert("RGB")
    write("utility", fr, round(dur * 30), W, H)

def township(dur, W=1080, H=1920):
    """Keys on a maintenance agreement; the question (full-frame visual)."""
    o = 190
    def fr(t):
        im = bgf(BAND5, t, dur, W, H, (0.5, 0.5), 1.0, 1.06).convert("RGBA")
        p = ease((t - 0.3) / 0.4); im = shade(im, int(200 * p), (110, 140 + o, 970, 420 + o), 30); d = ImageDraw.Draw(im)
        if p > 0:
            ctext(d, "BEFORE YOU BUY IN A TOWNSHIP", 170 + o, ImageFont.truetype(PM, 30), YEL + (int(255 * p),))
            ctext(d, "Who runs it after", 225 + o, font("InterDisplay-Black.otf", 76), (255, 255, 255, int(255 * p)))
            ctext(d, "the builder?", 315 + o, font("InterDisplay-Black.otf", 76), (255, 255, 255, int(255 * p)))
        return im.convert("RGB")
    write("township", fr, round(dur * 30), W, H)

def fol(dur): follow(series="How They Built It", slot="Every morning · 8:30 am", nxt="Tomorrow: Scam Alert #1", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
