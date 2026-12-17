"""Property Mythbusters #1 graphics (explainer world, yellow). Animated RGBA overlays as PNG sequences + follow card mp4."""
import sys, os, math
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw, ImageFilter
ACC = "yellow"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
def seq(name, fn, seconds):
    d = f"gfx/{name}"; os.makedirs(d, exist_ok=True)
    for i in range(int(round(seconds * FPS))): fn(i / FPS).save(f"{d}/{i:04d}.png")
    return d
def panel(d, box, r=26):
    x0, y0, x1, y1 = box
    sh = blank(); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 24), r, fill=(0, 0, 0, 160))
    return sh.filter(ImageFilter.GaussianBlur(22))
def fade(t, a=0.0, d=0.35): return ease((t - a) / d)

# L4: land record screen, owner SELLER -> stamp MUTATION -> BUYER
def record(t):
    im = blank(); p = fade(t, 0, 0.45); oy = int(60 * (1 - p))
    x0, y0, x1, y1 = 110, 640 + oy, 970, 1240 + oy
    im = Image.alpha_composite(im, panel(None, (x0, y0, x1, y1)))
    d = ImageDraw.Draw(im); al = int(255 * p)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33, int(245 * p)), outline=(70, 74, 78, al), width=2)
    d.text((x0 + 40, y0 + 34), "TEHSIL / NAGAR NIGAM RECORD", font=F("Medium", 24), fill=DIM + (al,))
    d.text((x0 + 40, y0 + 84), " ".join("RECORD OF RIGHTS"), font=F("Medium", 26), fill=OFF + (al,))
    rows = [("Khasra / property no.", "•••• / ••"), ("Area", "•••  sq m")]
    for k, (a_, b_) in enumerate(rows):
        yy = y0 + 160 + k * 70
        d.text((x0 + 40, yy), a_, font=F("Regular", 30), fill=DIM + (al,)); d.text((x0 + 480, yy), b_, font=F("Regular", 30), fill=OFF + (al,))
    yy = y0 + 320
    d.line((x0 + 40, yy - 20, x1 - 40, yy - 20), fill=(60, 64, 68, al), width=2)
    d.text((x0 + 40, yy + 8), "Owner", font=F("Regular", 34), fill=DIM + (al,))
    swap = 3.2
    if t < swap:
        d.text((x0 + 480, yy), "SELLER", font=F("Black", 54), fill=OFF + (al,))
    else:
        q = fade(t, swap, 0.3); bb = d.textbbox((x0 + 480, yy), "BUYER", font=F("Black", 54))
        d.rectangle((bb[0] - 12, bb[1] - 10, bb[0] - 12 + (bb[2] - bb[0] + 24) * q, bb[3] + 12), fill=A + (255,))
        d.text((x0 + 480, yy), "BUYER", font=F("Black", 54), fill=INK + (255,))
    if 1.6 < t:  # stamp lands
        q = ease((t - 1.6) / 0.25); s = 1.6 - 0.6 * q
        st = Image.new("RGBA", (520, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((6, 6, 514, 144), 16, outline=A + (int(255 * q),), width=8)
        f = F("Black", 76); tw = sd.textlength("MUTATION", font=f); sd.text(((520 - tw) / 2, 24), "MUTATION", font=f, fill=A + (int(255 * q),))
        st = st.rotate(-8, expand=True, resample=Image.BICUBIC); st = st.resize((int(st.width * s), int(st.height * s)))
        im.alpha_composite(st, (int(560 - st.width / 2), int(y0 + 490 - st.height / 2)))
    return im

# L6: UP Revenue Code s.34 document, then 45 DIN
def doc34(t, total):
    im = blank(); p = fade(t, 0, 0.45); split = total * 0.58
    if t < split + 0.3:
        q = p * (1 - fade(t, split, 0.3)); oy = int(50 * (1 - p)); al = int(255 * q)
        x0, y0, x1, y1 = 120, 600 + oy, 960, 1230 + oy
        d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y0, x1, y1), 20, fill=(244, 241, 234, int(250 * q)))
        d.text((x0 + 50, y0 + 46), "UTTAR PRADESH REVENUE CODE, 2006", font=F("Medium", 26), fill=(90, 90, 90, al))
        d.text((x0 + 50, y0 + 96), "Section 34", font=F("Black", 58), fill=(20, 20, 20, al))
        d.text((x0 + 50, y0 + 170), "Duty to report in cases of transfer", font=F("Regular", 32), fill=(60, 60, 60, al))
        lines = ["Every person obtaining possession", "of land by transfer shall report", "such transfer to the Tahsildar."]
        hl = fade(t, 1.4, 0.6)
        for k, ln in enumerate(lines):
            yy = y0 + 270 + k * 62; f = F("Regular", 36)
            if k >= 1:
                tw = d.textlength(ln, font=f); d.rectangle((x0 + 44, yy - 4, x0 + 44 + (tw + 12) * hl, yy + 50), fill=A + (int(230 * q),))
            d.text((x0 + 50, yy), ln, font=f, fill=(20, 20, 20, al))
        d.text((x0 + 50, y1 - 70), "s. 34(1), paraphrased in part", font=F("Regular", 22), fill=(120, 120, 120, al))
    if t > split:
        q = fade(t, split + 0.1, 0.4); d = ImageDraw.Draw(im)
        n = int(45 * ease((t - split - 0.1) / 1.0))
        f = F("Black", 300); txt = f"{n}"; tw = d.textlength(txt, font=f)
        sh = blank(); ImageDraw.Draw(sh).text((540 - tw / 2 + 6, 610), txt, font=f, fill=(0, 0, 0, int(150 * q)))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
        d.text((540 - tw / 2, 600), txt, font=f, fill=A + (int(255 * q),))
        f2 = F("Black", 84); w2 = d.textlength("DIN", font=f2)
        bb = (540 - w2 / 2 - 20, 960, 540 + w2 / 2 + 20, 1070); d.rectangle(bb, fill=A + (int(255 * q),))
        d.text((540 - w2 / 2, 966), "DIN", font=f2, fill=INK + (int(255 * q),))
        f3 = F("Regular", 34)
        for k, ln in enumerate(["Bina vivaad wala mutation", "UP order, July 2025"]):
            w3 = d.textlength(ln, font=f3); d.text((540 - w3 / 2 + 2, 1110 + k * 52 + 3), ln, font=f3, fill=(0, 0, 0, int(160 * q)))
            d.text((540 - w3 / 2, 1110 + k * 52), ln, font=f3, fill=OFF + (int(255 * q),))
    return im

# L7: Supreme Court card
def sc(t):
    im = blank(); p = fade(t, 0, 0.45); oy = int(50 * (1 - p)); al = int(255 * p)
    x0, y0, x1, y1 = 110, 620 + oy, 970, 1220 + oy
    im = Image.alpha_composite(im, panel(None, (x0, y0, x1, y1)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y0, x1, y1), 20, fill=(244, 241, 234, int(250 * p)))
    d.text((x0 + 50, y0 + 46), "SUPREME COURT OF INDIA  ·  6 SEP 2021", font=F("Medium", 26), fill=(90, 90, 90, al))
    d.text((x0 + 50, y0 + 96), "Jitendra Singh v State of MP", font=F("Black", 44), fill=(20, 20, 20, al))
    q1 = ["\u201cMutation entry does not confer", "any right, title or interest\u201d"]
    hl = fade(t, 1.0, 0.7); f = F("Regular", 38)
    for k, ln in enumerate(q1):
        yy = y0 + 200 + k * 64; tw = d.textlength(ln, font=f)
        d.rectangle((x0 + 44, yy - 4, x0 + 44 + (tw + 12) * hl, yy + 52), fill=A + (int(230 * p),))
        d.text((x0 + 50, yy), ln, font=f, fill=(20, 20, 20, al))
    d.text((x0 + 50, y0 + 360), "\u201conly for the fiscal purpose\u201d", font=F("Regular", 38), fill=(20, 20, 20, al))
    q2 = fade(t, 2.6, 0.4); f2 = F("Black", 50)
    d.text((x0 + 50, y0 + 460), "Mutation \u2260 ownership", font=f2, fill=(20, 20, 20, int(255 * q2 * p)))
    return im

# L11: animated follow card (top half of the split, 1080x1120)
def follow(t):
    im = dark_bg().crop((0, 0, W, 1120)).convert("RGBA"); d = ImageDraw.Draw(im)
    p = fade(t, 0.1, 0.5)
    f1 = F("Medium", 28); s1 = " ".join("EVERY MORNING · 8:30 AM")
    d.text((80, 230), s1, font=f1, fill=A + (int(255 * p),))
    f2 = F("Light", 66); f3 = F("Black", 66)
    d.text((80, 300 + int(30 * (1 - p))), "Follow", font=f2, fill=OFF + (int(255 * p),))
    q = fade(t, 0.5, 0.5); w = d.textlength("@trueyards.in", font=f3)
    d.rectangle((66, 386, 66 + (w + 28) * q, 476), fill=A + (255,))
    if q > 0.6: d.text((80, 392), "@trueyards.in", font=f3, fill=INK + (255,))
    r = fade(t, 1.1, 0.5)
    d.text((80, 560), " ".join("NEXT"), font=f1, fill=DIM + (int(255 * r),))
    d.text((80, 610 + int(20 * (1 - r))), "Property Mythbusters #2", font=F("Black", 54), fill=OFF + (int(255 * r),))
    d.text((80, 690 + int(20 * (1 - r))), "Kya property ke daam kabhi girte hain?", font=F("Light", 42), fill=OFF + (int(255 * r),))
    # pulsing follow button
    s = fade(t, 1.6, 0.4); pulse = 1 + 0.04 * math.sin(max(0, t - 2.0) * 5)
    if s > 0:
        bw, bh = int(360 * pulse), int(96 * pulse); bx, by = 80, 830
        d.rounded_rectangle((bx, by, bx + bw, by + bh), 48, fill=OFF + (int(255 * s),))
        ft = F("Black", 40); tw = d.textlength("+ FOLLOW", font=ft); d.text((bx + (bw - tw) / 2, by + (bh - 48) / 2), "+ FOLLOW", font=ft, fill=CHAR + (int(255 * s),))
    return im

if __name__ == "__main__":
    import json
    L = json.load(open("lines.json"))  # [[idx, layout, t0, t1]]
    dur = {l[0]: l[3] - l[2] for l in L}
    seq("record", record, dur[3] + 0.5)
    seq("doc34", lambda t: doc34(t, dur[5]), dur[5] + 0.5)
    seq("sc", sc, dur[6] + 0.5)
    write_mp4("follow", lambda t: follow(t).convert("RGB"), dur[10] + 1.0)
    print("gfx ok")
