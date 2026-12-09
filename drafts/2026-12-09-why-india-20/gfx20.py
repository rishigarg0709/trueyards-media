"""Animated graphics for Why India Looks Like This #20 (why Indian streets have so few dustbins). Usage: python3 gfx20.py name=dur ..."""
import sys, json, os
import gfx
from gfx import write, ease, font, PM, INK, WHITE, follow
from gfx5 import bgf
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
TEAL = (40, 195, 157); gfx.YEL = TEAL
def bright(im, b=1.12, c=1.06): return ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(b)).enhance(c)

def hooktop(dur, W=1080, H=1120):
    def fr(t): return bright(bgf("img/2c.jpg", t, dur, W, H, (0.45, 0.5), 1.0, 1.12), 1.15)
    write("hooktop", fr, round(dur * 30), W, H)

def switchtop(dur, W=1080, H=1120):
    def fr(t): return bright(bgf("img/5.jpg", t, dur, W, H, (0.75, 0.62), 1.15, 1.28))
    write("switchtop", fr, round(dur * 30), W, H)

def wetdry(dur, W=1080, H=1920, t1=0.5, t2=1.3):
    """Two household buckets at a doorstep; WET and DRY tags pop in turn."""
    def fr(t):
        im = bright(bgf("img/4.jpg", t, dur, W, H, (0.62, 0.16), 1.55, 1.68)).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = font("InterDisplay-Black.otf", 74)
        for k, (txt, x, tt, col, tc) in enumerate((("WET", 300, t1, (90, 170, 110), WHITE), ("DRY", 760, t2, (70, 130, 210), WHITE))):
            a = ease((t - tt) / 0.35)
            if a <= 0: continue
            tw = d.textlength(txt, font=f); y = 360 + int(40 * (1 - a))
            d.rounded_rectangle((x - tw / 2 - 30, y, x + tw / 2 + 30, y + 110), 24, fill=col + (int(240 * a),))
            d.text((x - tw / 2, y + 14), txt, font=f, fill=tc + (int(255 * a),))
            d.polygon([(x - 18, y + 108), (x + 18, y + 108), (x, y + 136)], fill=col + (int(240 * a),))
        return Image.alpha_composite(im, ov).convert("RGB")
    write("wetdry", fr, round(dur * 30), W, H)

def fol(dur): follow(series="Why India Looks Like This #20", slot="Every evening · 6 pm", nxt="Next: why milestones have coloured tops", dur=dur)

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n, v = a.split("="); globals()[n](float(v))
