"""Animated graphics for Scam Alert #1 (14 Dec 2026 morning, D127): the Kalyan-Dombivli forged-permission case.
Usage: python3 gfx14.py name=dur ...  ; hit times from hits.json (written by prep.py)."""
import sys, json, os
from gfx import write, ease, font, PM, YEL, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont
HITS = json.load(open("hits.json")) if os.path.exists("hits.json") else {}
M = "/home/claude/trueyards-media/library/media/2026-12-14-morning-"
OLD = "/home/claude/trueyards-media/library/stock/ty1214-mum-oldbldg.jpg"
TOW = "/home/claude/trueyards-media/library/stock/ty1214-mum-towers.jpg"
LT = (225, 230, 235)
def band(n): return os.path.abspath(f"img/m{n}band.jpg")

def shade(im, a=150, box=None, r=36):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if box: d.rounded_rectangle(box, r, fill=(8, 18, 32, a))
    else: d.rectangle((0, 0) + im.size, fill=(8, 18, 32, a))
    return Image.alpha_composite(im.convert("RGBA"), ov)

def boxed(d, txt, x, y, f, bg=YEL, fg=INK, pad=(16, 10), a=255):
    bb = d.textbbox((x, y), txt, font=f)
    d.rounded_rectangle((bb[0] - pad[0], bb[1] - pad[1], bb[2] + pad[0], bb[3] + pad[1] + 4), 16, fill=bg + (a,))
    d.text((x, y), txt, font=f, fill=fg + (a,))

def ctext(d, txt, y, f, col, W=1080):
    d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col)

def grade(im):
    """Newsroom Red grade: slightly cooler shadows, a touch more contrast (accent stays yellow)."""
    from PIL import ImageEnhance
    return ImageEnhance.Contrast(im.convert("RGB")).enhance(1.06)

def hooktop(dur, W=1080, H=1120):
    """Partly demolished block with the excavator, slow push-in (frame 0)."""
    def fr(t):
        im = grade(bgf(M + "1-4k.jpg", t, dur, W, H, (0.5, 0.42), 1.0, 1.10)).convert("RGBA")
        im = shade(im, 165, (230, 585, 850, 650), 22); d = ImageDraw.Draw(im)
        ctext(d, "BOMBAY HIGH COURT ORDER · NOV 2024", 600, ImageFont.truetype(PM, 26), LT + (255,))
        return im.convert("RGB")
    write("hooktop", fr, round(dur * 30), W, H)

def blocks(dur, W=1080, H=1920):
    """Real worn Mumbai apartment tower, slow tilt up; pin Kalyan-Dombivli; counter to about 65 buildings; MahaRERA tick."""
    hs, hm = HITS.get("sixty", 1.6), HITS.get("maha", 2.4)
    def fr(t):
        im = bgf(OLD, t, dur, W, H, (0.5, 0.75 - 0.35 * min(1, t / dur)), 1.0, 1.05).convert("RGBA")
        p = ease((t - 0.1) / 0.4); im = shade(im, int(205 * p), (90, 300, 990, 860), 34); d = ImageDraw.Draw(im)
        if p <= 0: return im.convert("RGB")
        al = int(255 * p)
        # pin
        cx, cy = 165, 395
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=YEL + (al,)); d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=INK + (al,))
        d.polygon([(cx - 16, cy + 14), (cx + 16, cy + 14), (cx, cy + 46)], fill=YEL + (al,))
        d.text((210, 365), "KALYAN-DOMBIVLI", font=ImageFont.truetype(PM, 34), fill=YEL + (al,))
        d.text((210, 410), "near Mumbai", font=font("Inter-SemiBold.otf", 40), fill=LT + (al,))
        q = ease((t - hs + 0.1) / 0.9)
        if q > 0:
            n = round(65 * q)
            d.text((140, 500), f"about {n}", font=font("InterDisplay-Black.otf", 120), fill=(255, 255, 255, al))
            d.text((140, 640), "buildings", font=font("InterDisplay-ExtraBold.otf", 66), fill=(255, 255, 255, al))
        r = ease((t - hm + 0.05) / 0.3)
        if r > 0: boxed(d, "MahaRERA registered", 150, 755, font("InterDisplay-Black.otf", 58), a=int(255 * r))
        d.text((60, 1860), "PHOTO: HARSH KHANDELWAL / UNSPLASH", font=ImageFont.truetype(PM, 18), fill=LT + (200,))
        return im.convert("RGB")
    write("blocks", fr, round(dur * 30), W, H)

def forged(dur, W=1080, H=1920):
    """Permission file with a stamp and a magnifier; 'We never issued these' then FORGED on the yellow box."""
    hn, hf = HITS.get("never", 1.0), HITS.get("forged", 3.0)
    def fr(t):
        im = grade(bgf(M + "2-4k.jpg", t, dur, W, H, (0.55, 0.5), 1.05, 1.18)).convert("RGBA")
        p = ease((t - 0.1) / 0.4); im = shade(im, int(200 * p), (90, 300, 990, 760), 34); d = ImageDraw.Draw(im)
        if p <= 0: return im.convert("RGB")
        al = int(255 * p)
        d.text((140, 335), "THE CIVIC BODY, ON AFFIDAVIT", font=ImageFont.truetype(PM, 30), fill=YEL + (al,))
        q = ease((t - hn + 0.05) / 0.35)
        if q > 0:
            d.text((140, 395), "“We never issued", font=font("InterDisplay-ExtraBold.otf", 70), fill=(255, 255, 255, int(255 * q)))
            d.text((140, 480), "these permissions.”", font=font("InterDisplay-ExtraBold.otf", 70), fill=(255, 255, 255, int(255 * q)))
        r = ease((t - hf + 0.05) / 0.2)
        if r > 0:
            s = int(118 + 40 * (1 - r)); boxed(d, "FORGED", 150, 600, font("InterDisplay-Black.otf", s), a=int(255 * r))
        return im.convert("RGB")
    write("forged", fr, round(dur * 30), W, H)

def ruling(dur, W=1080, H=1920):
    """Gavel and case files; the June 2025 line as a quote card."""
    hl = HITS.get("legal", 3.0)
    def fr(t):
        im = grade(bgf(band(3), t, dur, W, H, (0.62, 0.6), 1.0, 1.07)).convert("RGBA")
        p = ease((t - 0.1) / 0.4); im = shade(im, int(205 * p), (90, 300, 990, 880), 34); d = ImageDraw.Draw(im)
        if p <= 0: return im.convert("RGB")
        al = int(255 * p)
        d.text((140, 335), "BOMBAY HIGH COURT · JUNE 2025", font=ImageFont.truetype(PM, 30), fill=YEL + (al,))
        f = font("InterDisplay-ExtraBold.otf", 68)
        for k, ln in enumerate(("“Just because a building", "is RERA-registered")):
            d.text((140, 400 + k * 85), ln, font=f, fill=(255, 255, 255, al))
        q = ease((t - hl + 0.6) / 0.3)
        if q > 0:
            d.text((140, 570), "doesn't make it", font=f, fill=(255, 255, 255, int(255 * q)))
            boxed(d, "legal.”", 150, 670, font("InterDisplay-Black.otf", 90), a=int(255 * q))
        d.text((140, 815), "SOURCE: FREE PRESS JOURNAL, 28 JUN 2025", font=ImageFont.truetype(PM, 22), fill=LT + (al,))
        return im.convert("RGB")
    write("ruling", fr, round(dur * 30), W, H)

CHECKS = ["State RERA site", "City building dept", "Lawyer's report"]
def rail(d, done, cur, W=1080, y0=560, a=255):
    """Thin numbered rail on the right: covered points ticked, current one yellow, the rest dimmed (D115)."""
    x = W - 92; f = ImageFont.truetype(PM, 34)
    d.line((x + 20, y0, x + 20, y0 + 2 * 170), fill=(255, 255, 255, int(a * 0.35)), width=3)
    for k in range(3):
        y = y0 + k * 170
        if k < done: d.ellipse((x - 4, y - 24, x + 44, y + 24), fill=YEL + (a,)); d.text((x + 7, y - 20), "✓", font=font("InterDisplay-Black.otf", 34), fill=INK + (a,))
        elif k == cur: d.ellipse((x - 4, y - 24, x + 44, y + 24), fill=YEL + (a,)); d.text((x + 10, y - 19), str(k + 1), font=f, fill=INK + (a,))
        else: d.ellipse((x - 4, y - 24, x + 44, y + 24), outline=(255, 255, 255, int(a * 0.5)), width=3); d.text((x + 10, y - 19), str(k + 1), font=f, fill=(255, 255, 255, int(a * 0.5)))

def check(name, dur, img, focus, num, title, sub, hk, W=1080, H=1920, sub_hk=None, credit=None, z=(1.0, 1.08)):
    h = HITS.get(hk, 0.4); hs = HITS.get(sub_hk, h + 0.8) if sub_hk else h + 0.8
    def fr(t):
        im = grade(bgf(img, t, dur, W, H, focus, *z)).convert("RGBA")
        im = shade(im, 205, (80, 300, 940, 300 + 330), 34); d = ImageDraw.Draw(im)
        d.text((130, 330), f"CHECK {num} OF 3", font=ImageFont.truetype(PM, 30), fill=YEL + (255,))
        q = ease((t - h + 0.1) / 0.3)
        if q > 0:
            boxed(d, title, 140, 395, font("InterDisplay-Black.otf", 70), a=int(255 * q))
        r = ease((t - hs + 0.05) / 0.35)
        if r > 0:
            for k, ln in enumerate(sub): d.text((140, 510 + k * 56), ln, font=font("Inter-SemiBold.otf", 44), fill=(255, 255, 255, int(255 * r)))
        rail(d, num - 1, num - 1, W, 760)
        if credit: d.text((60, H - 60), credit, font=ImageFont.truetype(PM, 18), fill=LT + (200,))
        return im.convert("RGB")
    write(name, fr, round(dur * 30), W, H)

def check1(dur): check("check1", dur, band(4), (0.55, 0.5), 1, "State RERA site", ["Match project name, promoter", "and address"], "one", sub_hk="match")
def check2(dur): check("check2", dur, band(5), (0.40, 0.95), 2, "City building dept", ["Approved plan and", "commencement certificate"], "two", sub_hk="plan")
def check3(dur, W=1080, H=1120):
    h = HITS.get("lawyer", 0.6)
    def fr(t):
        im = bgf(TOW, t, dur, W, H, (0.5, 0.35), 1.0, 1.07).convert("RGBA")
        im = shade(im, 205, (80, 250, 940, 250 + 300), 34); d = ImageDraw.Draw(im)
        d.text((130, 280), "CHECK 3 OF 3", font=ImageFont.truetype(PM, 30), fill=YEL + (255,))
        q = ease((t - h + 0.1) / 0.3)
        if q > 0: boxed(d, "Lawyer's report", 140, 345, font("InterDisplay-Black.otf", 70), a=int(255 * q))
        r = ease((t - h - 0.6) / 0.35)
        if r > 0: d.text((140, 460), "Title and every permission", font=font("Inter-SemiBold.otf", 44), fill=(255, 255, 255, int(255 * r)))
        rail(d, 2, 2, W, 290)
        d.text((60, 600), "PHOTO: ZOSHUA COLAH / UNSPLASH", font=ImageFont.truetype(PM, 18), fill=LT + (200,))
        return im.convert("RGB")
    write("check3", fr, round(dur * 30), W, H)

def fol(dur): follow(series="Scam Alert", slot="Every morning · 8:30 am", nxt="Tomorrow: Property Battle #1, plot vs flat", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
