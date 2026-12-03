"""Animated graphics for Before You Sign #3 (the MahaRERA QR code on property ads). Generic ads only: no project names,
the QR pattern is drawn noise with finder squares (not scannable to anything)."""
import sys, math, random
from gfx import write, ease, font, PM, YEL, INK, OFF, GREY, WHITE
from PIL import Image, ImageDraw, ImageFont, ImageFilter
RED = (230, 59, 46); GRN = (40, 170, 120)

def qr(size, seed=7, fg=INK, bg=WHITE):
    n = 25; c = size / n; rnd = random.Random(seed)
    im = Image.new("RGB", (size, size), bg); d = ImageDraw.Draw(im)
    for y in range(n):
        for x in range(n):
            if rnd.random() < 0.48: d.rectangle((x * c, y * c, (x + 1) * c - 0.5, (y + 1) * c - 0.5), fill=fg)
    for fx, fy in ((0, 0), (n - 7, 0), (0, n - 7)):
        d.rectangle((fx * c, fy * c, (fx + 7) * c, (fy + 7) * c), fill=bg)
        d.rectangle((fx * c, fy * c, (fx + 7) * c - 1, (fy + 7) * c - 1), fill=fg)
        d.rectangle(((fx + 1) * c, (fy + 1) * c, (fx + 6) * c - 1, (fy + 6) * c - 1), fill=bg)
        d.rectangle(((fx + 2) * c, (fy + 2) * c, (fx + 5) * c - 1, (fy + 5) * c - 1), fill=fg)
    return im

def ad_panel(w, h, qsize):
    """A generic property ad (no names): headline, skyline block, small print row with a QR in the corner."""
    im = Image.new("RGB", (w, h), (250, 248, 242)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, int(h * 0.16)), fill=INK)
    t = "NEW LAUNCH"; f = font("InterDisplay-Black.otf", int(h * 0.09)); d.text(((w - d.textlength(t, font=f)) / 2, int(h * 0.03)), t, font=f, fill=YEL)
    f2 = font("InterDisplay-ExtraBold.otf", int(h * 0.075))
    for k, t in enumerate(("2 & 3 BHK homes", "Possession soon*")):
        d.text(((w - d.textlength(t, font=f2)) / 2, int(h * (0.2 + k * 0.1))), t, font=f2, fill=INK)
    # simple skyline
    base = int(h * 0.78); x = int(w * 0.08)
    for k, (bw, bh) in enumerate(((0.12, 0.32), (0.1, 0.4), (0.14, 0.26), (0.11, 0.36), (0.13, 0.22))):
        ww = int(w * bw); hh = int(h * bh); d.rectangle((x, base - hh, x + ww, base), fill=(70 + 25 * k, 110, 130))
        for wy in range(base - hh + 14, base - 10, 22):
            for wx in range(x + 10, x + ww - 10, 20): d.rectangle((wx, wy, wx + 8, wy + 10), fill=(235, 232, 210))
        x += ww + int(w * 0.03)
    d.rectangle((0, base, w, h), fill=(230, 226, 214))
    f3 = font("Inter-SemiBold.otf", int(h * 0.028))
    d.text((int(w * 0.05), base + int(h * 0.05)), "*Terms apply. Images are artist's impressions.", font=f3, fill=GREY)
    im.paste(qr(qsize), (w - qsize - int(w * 0.04), h - qsize - int(h * 0.025)))
    return im, (w - qsize - int(w * 0.04), h - qsize - int(h * 0.025), qsize)

def adhook(W=1080, H=960, dur=4.2):
    """Split top half for the hook: blurred real Mumbai street, a generic ad board, push-in to the QR corner with a red ring."""
    bg = Image.open("img/street.jpg").convert("RGB")
    r = max(W * 1.3 / bg.width, H * 1.3 / bg.height); bg = bg.resize((int(bg.width * r), int(bg.height * r)))
    bg = bg.crop(((bg.width - int(W * 1.3)) // 2, int(bg.height * 0.25), (bg.width - int(W * 1.3)) // 2 + int(W * 1.3), int(bg.height * 0.25) + int(H * 1.3)))
    panel, (qx, qy, qs) = ad_panel(700, 620, 120)
    comp = bg.copy(); px, py = (comp.width - 700) // 2, (comp.height - 620) // 2 + 40
    ImageDraw.Draw(comp).rectangle((px - 14, py - 14, px + 714, py + 634), fill=(40, 40, 40))
    comp.paste(panel, (px, py)); cx, cy = px + qx + qs / 2, py + qy + qs / 2
    def fr(t):
        z = 1.0 + 1.1 * ease((t - 0.6) / 2.6)
        vw, vh = W * 1.3 / z, H * 1.3 / z
        ccx = comp.width / 2 + (cx - comp.width / 2) * ease((t - 0.6) / 2.6); ccy = comp.height / 2 + (cy - comp.height / 2) * ease((t - 0.6) / 2.6)
        x0 = max(0, min(comp.width - vw, ccx - vw / 2)); y0 = max(0, min(comp.height - vh, ccy - vh / 2))
        im = comp.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)
        g = Image.new("L", (1, H)); [g.putpixel((0, y), int(170 * max(0, 1 - y / 520))) for y in range(H)]
        im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g.resize((W, H)))
        if t >= 0:
            d = ImageDraw.Draw(im); sx = (cx - x0) * W / vw; sy = (cy - y0) * H / vh
            rr = qs / 2 * W / vw * 1.55 + 10 * math.sin(t * 6)
            d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), outline=RED, width=12)
        return im
    write("adhook", fr, int(dur * 30), W, H)

def paper(W=1080, H=1920, dur=5.0):
    """Real newspaper photo with a generic property ad laid on it; the QR corner gets a red ring and a label."""
    bg = Image.open("img/newspaper.jpg").convert("RGB")
    r = max(W / bg.width, H / bg.height) * 1.15; bg = bg.resize((int(bg.width * r), int(bg.height * r)))
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    panel, (qx, qy, qs) = ad_panel(760, 680, 110)
    panel = panel.rotate(-4, expand=True, fillcolor=(0, 0, 0)); mask = Image.new("L", panel.size, 0)
    mask.paste(255, (0, 0, panel.width, panel.height)); mask = panel.convert("L").point(lambda v: 255 if v > 3 else 0)
    def fr(t):
        im = bg.copy(); a = ease(t / 0.6); px = 160; py = 560 + int(60 * (1 - a))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((px + 20, py + 30, px + panel.width + 20, py + panel.height + 30), fill=(0, 0, 0, 90))
        im.paste(sh.filter(ImageFilter.GaussianBlur(18)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
        im.paste(panel, (px, py), mask); d = ImageDraw.Draw(im)
        qcx, qcy = px + qx + qs / 2 + 30, py + qy + qs / 2 + 20
        if t > 1.2:
            b = ease((t - 1.2) / 0.5); rr = 40 + 70 * b
            d.ellipse((qcx - rr, qcy - rr, qcx + rr, qcy + rr), outline=RED, width=12)
        if t > 1.8:
            f = font("InterDisplay-Black.otf", 64); tx = "THIS SQUARE"; tw = d.textlength(tx, font=f)
            x = qcx - tw - 40; y = qcy + 150
            d.rounded_rectangle((x - 24, y - 14, x + tw + 24, y + 84), 18, fill=RED); d.text((x, y), tx, font=f, fill=WHITE)
        return im
    write("paper", fr, int(dur * 30), W, H)

def rule(W=1080, H=1920, dur=4.0):
    """Skyline photo with the date stamp: MahaRERA, compulsory from 1 Aug 2023, on every ad."""
    bg = Image.open("img/byculla.jpg").convert("RGB")
    r = max(W / bg.width, H / bg.height) * 1.05; bg = bg.resize((int(bg.width * r), int(bg.height * r)))
    def fr(t):
        z = 1 + 0.06 * t / dur; vw, vh = W / z, H / z; x0 = (bg.width - vw) * 0.55; y0 = (bg.height - vh) / 2
        im = bg.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, H), fill=(0, 0, 0, 70))
        a = ease((t - 0.3) / 0.35)
        if a > 0:
            d.rounded_rectangle((90, 330, 990, 840), 34, fill=(250, 248, 242, int(240 * a)))
            d.text((140, 380), "MAHARERA ORDER", font=ImageFont.truetype(PM, 38), fill=INK + (int(255 * a),))
            d.text((140, 440), "QR code compulsory", font=font("InterDisplay-Black.otf", 74), fill=INK + (int(255 * a),))
            d.text((140, 530), "on every project ad", font=font("Inter-SemiBold.otf", 54), fill=INK + (int(255 * a),))
            d.text((140, 610), "papers · hoardings · websites · social media", font=font("Inter-SemiBold.otf", 34), fill=GREY + (int(255 * a),))
        b = ease((t - 1.0) / 0.3)
        if b > 0:
            st = Image.new("RGBA", (560, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
            sd.rounded_rectangle((6, 6, 554, 164), 22, outline=RED, width=10); f = font("InterDisplay-Black.otf", 92)
            tx = "1 AUG 2023"; sd.text(((560 - sd.textlength(tx, font=f)) / 2, 26), tx, font=f, fill=RED)
            s = 1.6 - 0.6 * b; st = st.rotate(-7, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * s), int(st.height * s)))
            ov.alpha_composite(st, (int(540 - st.width / 2), int(960 - st.height / 2)))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        return im
    write("rule", fr, int(dur * 30), W, H)

def fined(W=1080, H=1920, dur=3.6):
    """628 projects fined, counting up, with the city split (Housing.com, 8 Jul 2024)."""
    rows = [("Mumbai region", 312), ("Pune", 250), ("Nagpur", 66)]
    def fr(t):
        im = Image.new("RGB", (W, H), OFF); d = ImageDraw.Draw(im)
        d.text((80, 300), "FINED BY MAHARERA, 2024", font=ImageFont.truetype(PM, 36), fill=INK)
        p = ease(t / 1.6); v = round(628 * p); f = font("InterDisplay-Black.otf", 300)
        d.text((70, 360), f"{v}", font=f, fill=INK)
        d.text((80, 700), "projects with no QR code", font=font("InterDisplay-ExtraBold.otf", 60), fill=INK)
        d.text((80, 775), "or registration number in ads", font=font("Inter-SemiBold.otf", 46), fill=GREY)
        for k, (lab, n) in enumerate(rows):
            q = ease((t - 0.6 - k * 0.25) / 0.6); y = 920 + k * 170
            d.text((80, y), lab, font=font("Inter-SemiBold.otf", 44), fill=INK)
            bw = int(860 * n / 312 * q); d.rounded_rectangle((80, y + 62, 80 + max(bw, 1), y + 140), 16, fill=RED if k == 0 else (INK if k == 1 else GREY))
            if q > 0.1:
                tf = font("InterDisplay-Black.otf", 60); num = f"{round(n * q)}"
                tx = 80 + bw - d.textlength(num, font=tf) - 20 if bw > 200 else 80 + bw + 20
                d.text((tx, y + 66), num, font=tf, fill=WHITE if bw > 200 else INK)
        d.text((80, 1790), "Source: Housing.com, 8 Jul 2024", font=font("Inter-SemiBold.otf", 28), fill=GREY)
        return im
    write("fined", fr, int(dur * 30), W, H)

def phone(W=1080, H=1920, dur=5.2, ticks=(0.6, 1.9, 3.0)):
    """Generic phone screen (no real project): official project page, three rows tick in."""
    rows = [("Completion date", "the date registered with RERA"), ("Approvals", "plans the authority passed"), ("Complaints", "cases filed against the project")]
    def fr(t):
        im = Image.new("RGB", (W, H), (20, 24, 28)); d = ImageDraw.Draw(im)
        a = ease(t / 0.5); py = 170 + int(80 * (1 - a))
        d.rounded_rectangle((110, py, 970, py + 1640), 80, fill=(8, 10, 12)); d.rounded_rectangle((140, py + 40, 940, py + 1600), 56, fill=OFF)
        d.rounded_rectangle((440, py + 60, 640, py + 92), 16, fill=(8, 10, 12))
        d.text((190, py + 150), "OFFICIAL PROJECT PAGE", font=ImageFont.truetype(PM, 32), fill=GREY)
        d.text((190, py + 200), "State RERA", font=font("InterDisplay-Black.otf", 72), fill=INK)
        d.rounded_rectangle((190, py + 300, 890, py + 360), 14, fill=(225, 229, 227))
        d.text((210, py + 310), "Registration no.  P5 . . . . . . . .", font=font("Inter-SemiBold.otf", 34), fill=GREY)
        for k, (h1, h2) in enumerate(rows):
            y = py + 430 + k * 290; q = ease((t - ticks[k]) / 0.45)
            col = YEL if k == 0 else WHITE
            d.rounded_rectangle((190, y, 890, y + 240), 28, fill=col if q > 0 else (235, 238, 236), outline=(210, 214, 212), width=3)
            d.text((230, y + 50), h1, font=font("InterDisplay-ExtraBold.otf", 54), fill=INK)
            d.text((230, y + 130), h2, font=font("Inter-SemiBold.otf", 36), fill=(90, 98, 95))
            if q > 0:
                r = int(40 * q); cx, cy = 820, y + 72
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GRN)
                if q > 0.7: d.line((cx - 18, cy + 2, cx - 4, cy + 16), fill=WHITE, width=9); d.line((cx - 4, cy + 16, cx + 20, cy - 14), fill=WHITE, width=9)
        return im
    write("phone", fr, int(dur * 30), W, H)

def state(W=1080, H=1920, dur=4.6):
    """Other states: type the RERA number on your state's RERA website (lower parel photo, search bar animation)."""
    bg = Image.open("img/lowerparel.jpg").convert("RGB")
    r = max(W / bg.width, H / bg.height) * 1.05; bg = bg.resize((int(bg.width * r), int(bg.height * r)))
    typed = "RERA number  ·  your state"
    def fr(t):
        z = 1 + 0.07 * t / dur; vw, vh = W / z, H / z; x0 = (bg.width - vw) * 0.6; y0 = (bg.height - vh) / 2
        im = bg.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); d.rectangle((0, 0, W, H), fill=(0, 0, 0, 60))
        a = ease((t - 0.2) / 0.4)
        if a > 0:
            d.text((100, 330), "NOT IN MAHARASHTRA?", font=ImageFont.truetype(PM, 40), fill=YEL + (int(255 * a),))
            d.rounded_rectangle((90, 400, 990, 520), 60, fill=(250, 250, 250, int(245 * a)))
            n = int(len(typed) * max(0, min(1, (t - 0.7) / 1.6))); f = font("Inter-SemiBold.otf", 44)
            d.text((150, 436), typed[:n] + ("|" if int(t * 3) % 2 == 0 else ""), font=f, fill=INK + (255,))
            d.ellipse((900, 425, 960, 485), outline=INK + (255,), width=7); d.line((950, 476, 972, 498), fill=INK + (255,), width=8)
        return Image.alpha_composite(im, ov).convert("RGB")
    write("state", fr, int(dur * 30), W, H)

if __name__ == "__main__":
    for f in sys.argv[1:]: globals()[f]()
