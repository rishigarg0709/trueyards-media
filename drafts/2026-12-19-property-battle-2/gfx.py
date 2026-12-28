"""Property Battle #2 graphics: five round cards (RGBA sequences) + follow card. Explainer world, yellow."""
import sys, os, math, json
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw, ImageFilter
ACC = "yellow"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
def seq(name, fn, seconds):
    d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    for i in range(int(round(seconds * FPS))): fn(i / FPS).save(f"{d}/{i:04d}.png", compress_level=1)
def fade(t, a=0.0, d=0.35): return ease((t - a) / d)
def ctext(d, cx, y, s, f, fill): d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)
X = (290, 790); CITY = ("GURGAON", "NOIDA"); BASE = 1200
def names(d, win, q, al):
    f = F("Black", 46)
    for i in (0, 1):
        tw = d.textlength(CITY[i], font=f)
        if i == win and q > 0: d.rectangle((X[i] - tw / 2 - 20, BASE + 24, X[i] - tw / 2 - 20 + (tw + 40) * q, BASE + 94), fill=A + (255,))
        ctext(d, X[i], BASE + 30, CITY[i], f, (INK if (i == win and q > .6) else OFF) + (al if (i == win or q < .5) else 150,))
def scrim():
    s = blank(); ImageDraw.Draw(s).rounded_rectangle((60, 560, 1020, 1320), 30, fill=(17, 19, 21, 205)); return s
SC = scrim()
def bars(vals, labs, sub, win, ta, hmax=430, style="bar"):
    m = max(vals)
    def fr(t):
        p = fade(t, 0, .3); im = SC.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * p))); d = ImageDraw.Draw(im); al = int(255 * p); q = fade(t, ta, .25)
        for i in (0, 1):
            g = ease((t - .15 - i * .12) / .7); h = hmax * vals[i] / m * g
            lit = i == win and q > 0; c = tuple(int(OFF[k] * .55 + (A[k] - OFF[k] * .55) * (q if lit else 0)) for k in range(3))
            x0, x1 = X[i] - 130, X[i] + 130; y = BASE - h
            if style == "tower":   # building with floors and windows, 2.5D side
                dx, dy = 46, 30
                d.polygon([(x1, BASE), (x1 + dx, BASE - dy), (x1 + dx, y - dy), (x1, y)], fill=tuple(int(v * .55) for v in c) + (al,))
                d.polygon([(x0, y), (x0 + dx, y - dy), (x1 + dx, y - dy), (x1, y)], fill=tuple(int(v * .8) for v in c) + (al,))
                d.rectangle((x0, y, x1, BASE), fill=c + (al,))
                yy = BASE - 34
                while yy > y + 14:
                    for k in range(5): d.rectangle((x0 + 22 + k * 46, yy, x0 + 50 + k * 46, yy + 18), fill=(17, 19, 21, int(al * .75)))
                    yy -= 38
            else: d.rectangle((x0, y, x1, BASE), fill=c + (al,))
            f = F("Black", 78); ctext(d, X[i] + (20 if style == "tower" else 0), y - (138 if style == "tower" else 100), labs[i], f, (A if lit else OFF) + (al,))
        d.line((90, BASE, 990, BASE), fill=OFF + (int(al * .5),), width=2); names(d, win, q, al)
        ctext(d, 540, 580, sub, F("Medium", 28), OFF + (int(al * .85),)); return im
    return fr
def share(ta):
    def fr(t):
        p = fade(t, 0, .3); im = SC.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * p))); d = ImageDraw.Draw(im); al = int(255 * p); q = fade(t, ta, .25); g = ease((t - .15) / .9)
        ctext(d, 540, 580, "NCR office net absorption, Q2 2026", F("Medium", 28), OFF + (int(al * .85),))
        for i, v in enumerate((56, 30)):   # 10x10 window grid per city: lit windows = share
            x0, y0, s = X[i] - 180, 770, 36; n = int(v * g); f = F("Black", 92)
            c = A if (i == 0 and q > 0) else OFF
            ctext(d, X[i], 640, f"{n}%", f, c + (al,))
            for k in range(100):
                r, cc = 9 - k // 10, k % 10; b = (x0 + cc * s, y0 + r * s, x0 + cc * s + 28, y0 + r * s + 28)
                d.rectangle(b, fill=(c if k < n else (60, 64, 68)) + (al if k < n else int(al * .6),))
        names(d, 0, q, al); return im
    return fr
def metro(ta):
    def poly(d, pts, p, c, w):
        L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; left = sum(L) * p; s = [pts[0]]
        for i, l in enumerate(L):
            if left <= 0: break
            r = min(1, left / l); s.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * r, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * r)); left -= l
        if len(s) > 1: d.line(s, fill=c, width=w, joint="curve"); [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=c) for x, y in s]
    N1 = [(590, 720), (720, 720), (790, 830), (790, 1150)]; N2 = [(560, 770), (620, 900), (700, 980), (730, 1150)]; G = [(490, 770), (420, 900), (290, 1000), (290, 1150)]
    def fr(t):
        p = fade(t, 0, .3); im = SC.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * p))); q = fade(t, ta, .25); al = int(255 * p)
        for w, a in ((34, 60), (14, 255)):
            ly = blank(); dl = ImageDraw.Draw(ly)
            poly(dl, G, ease((t - .15) / .9), OFF + (a,), w); c = A if q > 0 else OFF
            poly(dl, N1, ease((t - .25) / .9), c + (a,), w); poly(dl, N2, ease((t - .4) / .9), c + (a,), w)
            im = Image.alpha_composite(im, ly.filter(ImageFilter.GaussianBlur(9)) if w == 34 else ly)
        d = ImageDraw.Draw(im); f = F("Medium", 28); r = fade(t, .8, .3); ar = int(255 * r)
        d.rounded_rectangle((430, 660, 650, 780), 18, fill=OFF + (al,)); ctext(d, 540, 690, "DELHI", F("Black", 50), CHAR + (al,))
        ctext(d, 190, 900, "Yellow Line", f, OFF + (ar,)); d.text((830, 900), "Blue Line", font=f, fill=OFF + (ar,)); ctext(d, 530, 1010, "Magenta Line", f, OFF + (ar,))
        for x in (290, 730, 790): d.ellipse((x - 17, 1133, x + 17, 1167), fill=CHAR + (al,), outline=OFF + (al,), width=6)
        ctext(d, 540, 580, "Direct metro lines to Delhi (schematic)", f, OFF + (int(al * .85),)); names(d, 1, q, al); return im
    return fr
def topscrim():
    s = blank(); d = ImageDraw.Draw(s)
    for y in range(820): d.line((0, y, W, y), fill=(0, 0, 0, int(185 * (1 - y / 820) ** 1.1)))
    return s
TS = topscrim()
def score(t):   # final scoreboard on the face
    im = TS.copy(); p = fade(t, .1, .35); d = ImageDraw.Draw(im); al = int(255 * p)
    for i, (x, v, ta) in enumerate(((80, "3", .7), (560, "2", 1.3))):
        n = ("NOIDA", "GURGAON")[i]; q = fade(t, ta, .2); win = i == 0
        d.rounded_rectangle((x, 200, x + 440, 440), 24, fill=(A if win else CHAR) + (int((250 if win else 215) * p),))
        c = INK if win else OFF; d.text((x + 32, 222), n, font=F("Black", 46), fill=c + (al,)); d.text((x + 32, 272), v, font=F("Black", 140), fill=c + (int(255 * q),))
    d.text((80, 140), " ".join("SIRF IN 5 ROUNDS PAR"), font=F("Medium", 26), fill=OFF + (al,)); return im
def debate(t):
    im = TS.copy(); d = ImageDraw.Draw(im); f = F("Black", 76); x = 80
    for i, n in enumerate(("GURGAON", "NOIDA")):
        q = fade(t, .05 + i * .25, .3); tw = d.textlength(n, font=f)
        d.rectangle((x, 230, x + (tw + 40) * q, 345), fill=A + (255,))
        if q > .7: d.text((x + 20, 240), n, font=f, fill=INK + (255,))
        x += tw + 40
        if i == 0: d.text((x + 22, 240), "ya", font=F("Light", 76), fill=OFF + (int(255 * q),)); x += 22 + d.textlength("ya", font=F("Light", 76)) + 22
        else: d.text((x + 16, 232), "?", font=F("Black", 96), fill=OFF + (int(255 * q),))
    return im
def follow(t):
    im = dark_bg().crop((0, 0, W, 1120)).convert("RGBA"); d = ImageDraw.Draw(im); p = fade(t, .05, .4); f1 = F("Medium", 28)
    d.text((80, 230), " ".join("EVERY MORNING · 8:30 AM"), font=f1, fill=A + (int(255 * p),)); d.text((80, 300), "Follow", font=F("Light", 66), fill=OFF + (int(255 * p),))
    q = fade(t, .3, .4); f3 = F("Black", 66); w = d.textlength("@trueyards.in", font=f3); d.rectangle((66, 386, 66 + (w + 28) * q, 476), fill=A + (255,))
    if q > .6: d.text((80, 392), "@trueyards.in", font=f3, fill=INK + (255,))
    r = fade(t, .8, .4); a = int(255 * r); d.text((80, 545), " ".join("SATURDAY"), font=f1, fill=DIM + (a,)); d.text((80, 590), "Property Battle #3", font=F("Black", 56), fill=OFF + (a,)); d.text((80, 668), "Freehold ya leasehold?", font=F("Light", 48), fill=OFF + (a,))
    s = fade(t, 1.1, .3)
    if s > 0:
        on = t > 2.3; pl = 1 - .06 * max(0, 1 - abs(t - 2.3) / .12); bw, bh = int(360 * pl), int(92 * pl); tx = "Following" if on else "+ Follow"
        d.rounded_rectangle((80, 775, 80 + bw, 775 + bh), 46, fill=(A if on else OFF) + (int(255 * s),)); ft = F("Black", 40); d.text((80 + (bw - d.textlength(tx, font=ft)) / 2, 775 + (bh - 48) / 2), tx, font=ft, fill=CHAR + (int(255 * s),))
    return im
if __name__ == "__main__":
    L = json.load(open("lines.json")); AN = json.load(open("ans.json")); dur = {l[0]: l[3] - l[2] for l in L}; ta = {k: AN[str(k)] - L[k][2] for k in range(1, 6)}
    seq("r1", bars((13350, 10780), ("₹13,350", "₹10,780"), "Average price per sq ft, Q2 2026", 1, ta[1]), dur[1] + .2)
    seq("r2", bars((117, 125), ("+117%", "+125%"), "Price growth, 2019 to Q2 2026", 1, ta[2], 400, "tower"), dur[2] + .2)
    seq("r3", bars((4.3, 3.9), ("4.3%", "3.9%"), "Rental yield, Q2 2026", 0, ta[3]), dur[3] + .2)
    seq("r4", share(ta[4]), dur[4] + .2); seq("r5", metro(ta[5]), dur[5] + .2); seq("score", score, dur[6] + .2); seq("debate", debate, dur[7])
    write_mp4("follow", follow, dur[8] + .6); print("gfx ok")
