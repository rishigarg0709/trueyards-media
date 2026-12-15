"""Animated graphics for Property Battle #1 (15 Dec 2026 morning, D127 Tuesday): plot vs flat, five rounds, scoreboard.
Usage: python3 gfx15.py name=dur ...  ; hit times from hits.json (written by prep.py)."""
import sys, json, os
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
R = "/home/claude/trueyards-media/library/"
M = R + "media/2026-12-15-morning-"
WIN = R + "stock/ty1215-flats-windows.jpg"
TOW = R + "stock/ty1215-flats-tower.jpg"
LT = (225, 230, 235)
def band(n): return os.path.abspath(f"img/m{n}band.jpg")
def grade(im): return ImageEnhance.Contrast(im.convert("RGB")).enhance(1.05)

def shade(im, a=150, box=None, r=36):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if box: d.rounded_rectangle(box, r, fill=(8, 18, 32, a))
    else: d.rectangle((0, 0) + im.size, fill=(8, 18, 32, a))
    return Image.alpha_composite(im.convert("RGBA"), ov)

def boxed(d, txt, x, y, f, bg=YEL, fg=INK, pad=(16, 10), a=255):
    bb = d.textbbox((x, y), txt, font=f)
    d.rounded_rectangle((bb[0] - pad[0], bb[1] - pad[1], bb[2] + pad[0], bb[3] + pad[1] + 4), 16, fill=bg + (a,))
    d.text((x, y), txt, font=f, fill=fg + (a,))

def score(d, plot, flat, y=300, W=1080, flash=None, fl=0.0):
    """Scoreboard card: PLOT p : f FLAT. flash='plot'|'flat' pops a yellow box on the side that just won (fl 0..1)."""
    d.rounded_rectangle((170, y, W - 170, y + 130), 30, fill=(8, 18, 32, 215))
    lf = ImageFont.truetype(PM, 40); nf = font("InterDisplay-Black.otf", 92)
    for side, lab, val, x in (("plot", "PLOT", plot, 215), ("flat", "FLAT", flat, W - 215)):
        on = flash == side and fl > 0
        tw = d.textlength(lab, font=lf)
        lx = x if side == "plot" else x - tw
        if on:
            d.rounded_rectangle((lx - 14, y + 35, lx + tw + 14, y + 97), 14, fill=YEL + (int(255 * fl),))
            d.text((lx, y + 42), lab, font=lf, fill=INK + (255,))
        else: d.text((lx, y + 42), lab, font=lf, fill=WHITE + (255,))
    s = f"{plot} : {flat}"; d.text(((W - d.textlength(s, font=nf)) / 2, y + 8), s, font=nf, fill=YEL + (255,))

def hooktop(dur, W=1080, H=1120):
    """Empty walled plot beside a bright tower; PLOT and FLAT tags with a yellow VS (frame 0)."""
    def fr(t):
        im = grade(bgf(band(1), t, dur, W, H, (0.5, 0.62), 1.0, 1.08)).convert("RGBA"); d = ImageDraw.Draw(im)
        tf = ImageFont.truetype(PM, 40)
        for lab, x, y in (("PLOT", 90, 830), ("FLAT", 820, 650)):
            tw = d.textlength(lab, font=tf); d.rounded_rectangle((x - 16, y - 10, x + tw + 16, y + 56), 14, fill=(8, 18, 32, 200))
            d.text((x, y), lab, font=tf, fill=WHITE + (255,))
        cx, cy = 560, 760; d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=YEL + (255,))
        vf = font("InterDisplay-Black.otf", 60); d.text((cx - d.textlength("VS", font=vf) / 2, cy - 38), "VS", font=vf, fill=INK + (255,))
        return im.convert("RGB")
    write("hooktop", fr, round(dur * 30), W, H)

def growth(dur, W=1080, H=1920):
    """Round 1: plot side push-in; rising bars 50-70% vs 20-30%; tick PLOT."""
    hp, hf, hw = HITS.get("fifty", 1.6), HITS.get("flats", 4.0), HITS.get("plot1", dur - 0.7)
    def fr(t):
        im = grade(bgf(band(1), t, dur, W, H, (0.12, 0.8), 1.05, 1.15)).convert("RGBA")
        im = shade(im, 200, (80, 480, 1000, 1150), 34); d = ImageDraw.Draw(im)
        fl = ease((t - hw) / 0.25)
        score(d, 1 if fl > 0 else 0, 0, flash="plot", fl=fl)
        d.text((130, 510), "PRICE GROWTH, 2 YEARS", font=ImageFont.truetype(PM, 32), fill=YEL + (255,))
        for k, (lab, val, v, col, h) in enumerate((("Plots", "50-70%", 70, YEL, hp), ("Flats", "20-30%", 30, LT, hf))):
            y = 590 + k * 250; p = ease((t - h + 0.05) / 0.8)
            d.text((130, y), lab, font=font("InterDisplay-ExtraBold.otf", 56), fill=WHITE + (255,))
            bw = int(800 * v / 72 * p);
            if p > 0:
                d.rounded_rectangle((130, y + 80, 130 + max(bw, 2), y + 190), 20, fill=col + (255,))
                tf = font("InterDisplay-Black.otf", 80)
                tx = 130 + bw - d.textlength(val, font=tf) - 24 if bw > 420 else 130 + bw + 20
                d.text((tx, y + 86), val, font=tf, fill=(INK if bw > 420 else WHITE) + (int(255 * min(1, p * 2)),))
        d.text((130, 1095), "REPORTED, 2022 TO 2024 (LIVEMINT)", font=ImageFont.truetype(PM, 22), fill=LT + (255,))
        return im.convert("RGB")
    write("growth", fr, round(dur * 30), W, H)

def rent(dur, W=1080, H=1920):
    """Round 2: empty plot behind a locked gate, ₹0 rent; cut to lit flat windows on 'Flat.'"""
    hn, hw = HITS.get("nothing", 1.8), HITS.get("flat2", dur - 0.7)
    def fr(t):
        if t < hw - 0.05:
            im = grade(bgf(M + "2-4k.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.10)).convert("RGBA")
        else:
            im = bgf(TOW, t - hw, 1.5, W, H, (0.5, 0.35), 1.0, 1.04).convert("RGBA")
        im = shade(im, 200, (80, 480, 1000, 900), 34); d = ImageDraw.Draw(im)
        fl = ease((t - hw) / 0.25)
        score(d, 1, 1 if fl > 0 else 0, flash="flat", fl=fl)
        if t < hw - 0.05:
            d.text((130, 510), "EMPTY PLOT, RENT PER MONTH", font=ImageFont.truetype(PM, 32), fill=YEL + (255,))
            q = ease((t - hn + 0.1) / 0.3)
            if q > 0: boxed(d, "₹0", 150, 600, font("InterDisplay-Black.otf", int(170 + 40 * (1 - q))), a=int(255 * q))
        else:
            d.text((130, 510), "FLAT", font=ImageFont.truetype(PM, 32), fill=YEL + (255,))
            d.text((130, 580), "Can earn rent", font=font("InterDisplay-Black.otf", 90), fill=WHITE + (255,))
            d.text((130, 690), "from the day it's ready", font=font("Inter-SemiBold.otf", 48), fill=LT + (255,))
            d.text((60, H - 60), "PHOTO: OMKAR JADHAV / UNSPLASH", font=ImageFont.truetype(PM, 18), fill=LT + (200,))
        return im.convert("RGB")
    write("rent", fr, round(dur * 30), W, H)

def loan(dur, W=1080, H=1920):
    """Round 3: loan desk; bars up to 90% vs often 60-70%; tick FLAT."""
    h9, h7, hw = HITS.get("ninety", 1.4), HITS.get("seventy", 3.0), HITS.get("flat3", dur - 0.7)
    def fr(t):
        im = grade(bgf(band(3), t, dur, W, H, (0.42, 0.85), 1.05, 1.14)).convert("RGBA")
        im = shade(im, 205, (80, 480, 1000, 1170), 34); d = ImageDraw.Draw(im)
        fl = ease((t - hw) / 0.25)
        score(d, 1, 2 if fl > 0 else 1, flash="flat", fl=fl)
        d.text((130, 510), "BANK LENDS, % OF VALUE", font=ImageFont.truetype(PM, 32), fill=YEL + (255,))
        for k, (lab, val, v, col, h) in enumerate((("Flat (home loan)", "up to 90%", 90, YEL, h9), ("Plot (plot loan)", "60-70%", 70, LT, h7))):
            y = 590 + k * 250; p = ease((t - h + 0.05) / 0.7)
            d.text((130, y), lab, font=font("InterDisplay-ExtraBold.otf", 56), fill=WHITE + (255,))
            bw = int(800 * v / 92 * p)
            if p > 0:
                d.rounded_rectangle((130, y + 80, 130 + max(bw, 2), y + 190), 20, fill=col + (255,))
                tf = font("InterDisplay-Black.otf", 76)
                tx = 130 + bw - d.textlength(val, font=tf) - 24 if bw > 460 else 130 + bw + 20
                d.text((tx, y + 88), val, font=tf, fill=(INK if bw > 460 else WHITE) + (int(255 * min(1, p * 2)),))
        d.text((130, 1095), "UP TO 90% ON SMALLER LOANS (RBI LTV RULES)", font=ImageFont.truetype(PM, 22), fill=LT + (255,))
        return im.convert("RGB")
    write("loan", fr, round(dur * 30), W, H)

def taxtop(dur, W=1080, H=1120):
    """Round 4 (split top): tax papers and calculator; 'Loan deduction on a plot: none until you build'; tick FLAT."""
    hn, hw = HITS.get("no", 0.6), HITS.get("flat4", dur - 0.7)
    def fr(t):
        im = grade(bgf(band(4), t, dur, W, H, (0.35, 0.5), 1.0, 1.08)).convert("RGBA")
        im = shade(im, 205, (80, 470, 1000, 760), 34); d = ImageDraw.Draw(im)
        fl = ease((t - hw) / 0.25)
        score(d, 1, 3 if fl > 0 else 2, y=300, flash="flat", fl=fl)
        d.text((130, 500), "HOME LOAN TAX DEDUCTION", font=ImageFont.truetype(PM, 30), fill=YEL + (255,))
        q = ease((t - hn + 0.05) / 0.3)
        if q > 0:
            d.text((130, 555), "On a plot:", font=font("InterDisplay-ExtraBold.otf", 60), fill=WHITE + (int(255 * q),))
            boxed(d, "none till you build", 150, 650, font("InterDisplay-Black.otf", 62), a=int(255 * q))
        return im.convert("RGB")
    write("taxtop", fr, round(dur * 30), W, H)

def freedom(dur, W=1080, H=1920):
    """Round 5: house going up on a plot; 'Build what you want, when you want'; tick PLOT."""
    hb, hw = HITS.get("build", 1.3), HITS.get("plot5", dur - 0.7)
    def fr(t):
        im = grade(bgf(M + "5-4k.jpg", t, dur, W, H, (0.5, 0.45), 1.0, 1.10)).convert("RGBA")
        im = shade(im, 200, (80, 480, 1000, 900), 34); d = ImageDraw.Draw(im)
        fl = ease((t - hw) / 0.25)
        score(d, 2 if fl > 0 else 1, 3, flash="plot", fl=fl)
        d.text((130, 510), "FREEDOM", font=ImageFont.truetype(PM, 32), fill=YEL + (255,))
        q = ease((t - hb + 0.05) / 0.3)
        if q > 0:
            d.text((130, 575), "Build what you want,", font=font("InterDisplay-ExtraBold.otf", 66), fill=WHITE + (int(255 * q),))
            boxed(d, "when you want", 150, 690, font("InterDisplay-Black.otf", 74), a=int(255 * q))
        return im.convert("RGB")
    write("freedom", fr, round(dur * 30), W, H)

def fol(dur): follow(series="Property Battle", slot="Every morning · 8:30 am", nxt=("Tomorrow: Infrastructure Effect #1", "What Jewar airport really changes"), dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
