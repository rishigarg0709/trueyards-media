"""TrueYards "explainer world" kit (Directive D128, Rishi 16 Dec 2026): the Factory Files look (ads/creatives/fit-ff1)
as one shared template, so every reel looks like the same brand.

Import from a reel build:  sys.path.insert(0, "<repo>/reels/_explainer"); from explainer import *

What it gives you (all 1080x1920, transparent RGBA overlays unless said otherwise):
- ACCENTS / accent_for(series): red for Scam Alert and Real Estate Disasters, yellow for the other morning series,
  teal for the other evening series. One accent per reel.
- captions(words, key, accent, band)   -> [(png, t0, t1)] word-by-word spoken captions, Light sentence, one key word in
  Black on a solid accent block, upper-middle band (never the bottom 35%).
- eyebrow(i, n, label, accent)          -> "02 / 05 · HIGHWAY CONNECTIVITY" spaced caps, top left.
- hook(lines, accent)                   -> frame-0 hook in big type; mark the key word with [brackets].
- tracker(items, active, done, accent)  -> the recurring right-edge panel (checklist, score, totals).
- dark_bg(), grain_filter(), grade_cool / grade_warm   -> the world itself and the footage finish.
- extrude_frames(), route_frames(), web_frames()  -> 2.5D building, dark map route, recreated website screen (animated).
- write_mp4(name, frame_fn, seconds)    -> encodes a frame function to an mp4 at 30 fps.
- sfx(path) -> tick.wav and whoosh.wav synthesised with ffmpeg; music bed stays the cloud-media "music" job (95 to 100 BPM).
- overlay_all(base_mp4, ovs, out_mp4)  -> burns a list of (png, t0, t1) onto a video.
Run this file directly to render demo frames to /tmp/explainer_demo.jpg.
"""
import os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
CHAR, OFF, DIM = (17, 19, 21), (244, 241, 234), (120, 124, 128)
ACCENTS = {"red": (255, 75, 62), "yellow": (255, 210, 63), "teal": (40, 195, 157)}
INK_ON = {"red": (255, 255, 255), "yellow": (26, 20, 0), "teal": (6, 18, 14)}
ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
CAPTION_TOP, CAPTION_BOTTOM = 300, 1240  # captions live in this band; Meta's buttons own the bottom 35%

def F(weight, size):
    return ImageFont.truetype(os.path.join(HERE, f"InterDisplay-{weight}.otf"), size)

def accent_for(series):
    s = series.lower()
    if "scam" in s or "disaster" in s: return "red"
    if any(k in s for k in ("battle", "infra", "myth", "best")): return "yellow"
    return "teal"

def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])

# ---------------- captions ----------------
def _phrases(words, max_words=5):
    ph, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= max_words or w[0][-1:] in ".?!" or (w[0][-1:] == "," and len(cur) >= 3):
            ph.append(cur); cur = []
    if cur: ph.append(cur)
    return ph

def captions(words, key, accent="red", band="top", out_dir="ov", size=74, t_end=None):
    """words: [[text, t0, t1], ...] (Hinglish as spoken, Roman script). key: set of words (lowercase, no punctuation)
    that get the accent block, at most one per phrase. band: "top" (default, FF1 style: left-aligned under the eyebrow, for full
    visuals; graphics keep y 300 to 560 free), "face" (centred at chest height on full face), "split" (just above the seam)."""
    os.makedirs(out_dir, exist_ok=True)
    A, INK = ACCENTS[accent], INK_ON[accent]
    light, black = F("Light", size), F("Black", size)
    out, n = [], 0
    ph = _phrases(words)
    for pi, p in enumerate(ph):
        nxt = ph[pi + 1][0][1] if pi + 1 < len(ph) else (t_end or p[-1][2] + 0.6)
        toks = [w[0] for w in p]
        ki = next((i for i, t in enumerate(toks) if t.lower().strip(".,?!") in key), None)
        for ti in range(len(p)):
            im = blank(); d = ImageDraw.Draw(im)
            fonts = [black if j == ki else light for j in range(len(toks))]
            lines, cur = [], []
            for j, t in enumerate(toks):
                trial = cur + [j]
                wdt = sum(d.textlength(toks[k] + " ", font=fonts[k]) for k in trial)
                if wdt > 900 and cur: lines.append(cur); cur = [j]
                else: cur = trial
            lines.append(cur)
            lh = int(size * 1.22); total = lh * len(lines)
            y = {"top": 300, "face": 1080 - total // 2, "split": 960 - 60 - total}.get(band, 300)
            for ln in lines:
                wdt = sum(d.textlength(toks[k] + " ", font=fonts[k]) for k in ln) - d.textlength(" ", font=light)
                x = 80 if band in ("top", "split") else (W - wdt) / 2
                for k in ln:
                    t, f = toks[k], fonts[k]; spoken = k <= ti
                    if k == ki and spoken:
                        bb = d.textbbox((x, y), t, font=f)
                        sh = blank(); ImageDraw.Draw(sh).rectangle((bb[0] - 14, bb[1] - 10, bb[2] + 14, bb[3] + 12), fill=(0, 0, 0, 120))
                        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
                        d.rectangle((bb[0] - 14, bb[1] - 10, bb[2] + 14, bb[3] + 12), fill=A + (255,))
                        d.text((x, y), t, font=f, fill=INK + (255,))
                    else:
                        a = 255 if spoken else 90
                        d.text((x + 2, y + 3), t, font=f, fill=(0, 0, 0, int(a * 0.55)))
                        d.text((x, y), t, font=f, fill=OFF + (a,))
                    x += d.textlength(t + " ", font=f)
                y += lh
            path = f"{out_dir}/cap{n:04d}.png"; im.save(path); n += 1
            t0 = p[ti][1]; t1 = p[ti + 1][1] if ti + 1 < len(p) else nxt
            out.append((path, t0, max(t1, t0 + 0.05)))
    return out

# ---------------- eyebrow, hook, tracker ----------------
def eyebrow(i, n, label, accent="red", path=None, y=150):
    im = blank(); d = ImageDraw.Draw(im); f = F("Medium", 26)
    a = f"{i:02d} / {n:02d}"; b = "   " + " ".join(label.upper())
    d.text((80, y), a, font=f, fill=ACCENTS[accent] + (255,))
    d.text((80 + d.textlength(a, font=f), y), b, font=f, fill=OFF + (230,))
    path = path or f"ov/eyebrow{i:02d}.png"; os.makedirs(os.path.dirname(path) or ".", exist_ok=True); im.save(path); return path

def hook(lines, accent="red", path="ov/hook.png", y=240, size=104):
    """lines: ["Registry ho gayi,", "phir bhi [maalik] nahi."]  [word] = accent block. Big, bright, on frame 0."""
    im = blank(); d = ImageDraw.Draw(im); A, INK = ACCENTS[accent], INK_ON[accent]
    for ln in lines:
        parts = ln.replace("]", "[").split("[")
        f_l, f_b = F("Regular", size), F("Black", size)
        wdt = sum(d.textlength(p, font=(f_b if i % 2 else f_l)) for i, p in enumerate(parts))
        while wdt > 940:
            size -= 4; f_l, f_b = F("Regular", size), F("Black", size)
            wdt = sum(d.textlength(p, font=(f_b if i % 2 else f_l)) for i, p in enumerate(parts))
        x = 80
        for i, p in enumerate(parts):
            f = f_b if i % 2 else f_l
            if i % 2:
                bb = d.textbbox((x, y), p, font=f); d.rectangle((bb[0] - 14, bb[1] - 12, bb[2] + 14, bb[3] + 14), fill=A + (255,))
                d.text((x, y), p, font=f, fill=INK + (255,))
            else:
                d.text((x + 3, y + 4), p, font=f, fill=(0, 0, 0, 150)); d.text((x, y), p, font=f, fill=OFF + (255,))
            x += d.textlength(p, font=f)
        y += int(size * 1.18)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True); im.save(path); return path

def tracker(items, active=None, done=(), accent="red", path=None, title=None, values=None):
    """Right-edge panel. items: short labels. active: index lit now. done: indices ticked in the accent.
    values: optional list of strings shown right-aligned (scores, running totals)."""
    im = blank(); d = ImageDraw.Draw(im); A = ACCENTS[accent]
    f, fv, ft = F("Medium", 24), F("Black", 26), F("Medium", 20)
    x1 = W - 60; rows = len(items); y0 = 1380 - rows * 26
    if title: d.text((x1 - d.textlength(" ".join(title.upper()), font=ft), y0 - 44), " ".join(title.upper()), font=ft, fill=DIM + (255,))
    for i, lab in enumerate(items):
        y = y0 + i * 52; lit = i == active or i in done
        col = (OFF + (255,)) if lit else (DIM + (170,))
        num = values[i] if values else f"{i + 1:02d}"
        tw = d.textlength(num, font=fv); d.text((x1 - tw, y), num, font=fv, fill=(A + (255,)) if lit else col)
        lw = d.textlength(lab.upper(), font=f); d.text((x1 - tw - 18 - lw, y + 2), lab.upper(), font=f, fill=col)
        bx = x1 - tw - 18 - lw - 40
        if i in done:
            d.rectangle((bx, y + 4, bx + 24, y + 28), fill=A + (255,))
            d.line((bx + 5, y + 16, bx + 10, y + 22, bx + 20, y + 8), fill=(255, 255, 255, 255), width=4)
        else:
            d.rectangle((bx, y + 4, bx + 24, y + 28), outline=col, width=2)
    path = path or f"ov/tracker_{active}_{'-'.join(map(str, sorted(done)))}.png"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True); im.save(path); return path

# ---------------- the world ----------------
def dark_bg(vignette=True):
    im = Image.new("RGB", (W, H), CHAR)
    if vignette:
        v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
        for r in range(0, 900, 6): dv.ellipse((W / 2 - 1100 + r, H / 2 - 1500 + r, W / 2 + 1100 - r, H / 2 + 1500 - r), fill=int(28 * r / 900))
        im = Image.composite(Image.new("RGB", (W, H), (30, 33, 37)), im, v.filter(ImageFilter.GaussianBlur(60)))
    return im

grade_cool = "eq=saturation=0.85:contrast=1.04,colorbalance=bs=0.03:bm=0.02"
grade_warm = "eq=saturation=1.08:contrast=1.03,colorbalance=rs=0.04:rm=0.03:bh=-0.02"
def grain_filter(strength=7): return f"noise=alls={strength}:allf=t"

def write_mp4(name, frame_fn, seconds, out_dir="gfx"):
    d = f"{out_dir}/{name}"; os.makedirs(d, exist_ok=True); n = int(round(seconds * FPS))
    for i in range(n): frame_fn(i / FPS).convert("RGB").save(f"{d}/{i:04d}.jpg", quality=92)
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -i {d}/%04d.jpg {ENC} {out_dir}/{name}.tmp.mp4 && mv {out_dir}/{name}.tmp.mp4 {out_dir}/{name}.mp4")
    return f"{out_dir}/{name}.mp4"

def extrude_frames(accent="red", floors=3, limit_floor=3, label_a="PLOT SIZE", label_b="ALLOWED LIMIT", t_grow=(0.3, 2.3)):
    """2.5D line drawing: a plot outline on the ground, a block extrudes floor by floor up to a dashed limit."""
    A = ACCENTS[accent]
    def iso(x, y, z): return (540 + (x - y) * 0.87 * 230, 1180 + (x + y) * 0.5 * 230 - z * 150)
    base = dark_bg()
    def fr(t):
        im = base.copy(); d = ImageDraw.Draw(im)
        g = [iso(0, 0, 0), iso(1, 0, 0), iso(1, 1, 0), iso(0, 1, 0)]
        for i in range(4):
            a, b = g[i], g[(i + 1) % 4]
            for s in range(0, 20, 2): d.line((a[0] + (b[0] - a[0]) * s / 20, a[1] + (b[1] - a[1]) * s / 20, a[0] + (b[0] - a[0]) * (s + 1) / 20, a[1] + (b[1] - a[1]) * (s + 1) / 20), fill=DIM, width=3)
        h = floors * ease((t - t_grow[0]) / (t_grow[1] - t_grow[0]))
        for k in range(int(math.ceil(h))):
            z0, z1 = k, min(k + 1, h)
            top = [iso(0.1, 0.1, z1), iso(0.9, 0.1, z1), iso(0.9, 0.9, z1), iso(0.1, 0.9, z1)]
            bot = [iso(0.1, 0.1, z0), iso(0.9, 0.1, z0), iso(0.9, 0.9, z0), iso(0.1, 0.9, z0)]
            d.polygon([bot[1], bot[2], top[2], top[1]], fill=(36, 39, 43), outline=OFF)
            d.polygon([bot[2], bot[3], top[3], top[2]], fill=(28, 31, 34), outline=OFF)
            d.polygon(top, fill=(46, 50, 55), outline=OFF)
        lim = [iso(0.1, 0.1, limit_floor), iso(0.9, 0.1, limit_floor), iso(0.9, 0.9, limit_floor), iso(0.1, 0.9, limit_floor)]
        for i in range(4):
            a, b = lim[i], lim[(i + 1) % 4]
            for s in range(0, 16, 2): d.line((a[0] + (b[0] - a[0]) * s / 16, a[1] + (b[1] - a[1]) * s / 16, a[0] + (b[0] - a[0]) * (s + 1) / 16, a[1] + (b[1] - a[1]) * (s + 1) / 16), fill=A, width=4)
        f = F("Medium", 26)
        d.text((iso(0, 1, 0)[0] - 40, iso(0, 1, 0)[1] + 20), " ".join(label_a), font=f, fill=DIM)
        d.text((lim[1][0] + 30, lim[1][1] - 20), " ".join(label_b), font=f, fill=A)
        return im
    return fr

def route_frames(accent="red", start_label="YOUR PLOT", end_label="HIGHWAY", seconds=4.0):
    """Dark map with a faint street grid and an accent route drawing itself from a pin to a highway."""
    A = ACCENTS[accent]; base = dark_bg(); d0 = ImageDraw.Draw(base)
    for k in range(-20, 40): d0.line((k * 70, 0, k * 70 - 900, H), fill=(26, 29, 32), width=2); d0.line((k * 70 - 900, 0, k * 70, H), fill=(24, 27, 30), width=2)
    d0.line((900, 300, 700, 1700), fill=(70, 74, 78), width=14); d0.text((760, 330), " ".join(end_label), font=F("Medium", 24), fill=DIM)
    pts = [(220, 1300), (380, 1210), (470, 1080), (620, 1000), (720, 880), (790, 760)]
    def fr(t):
        im = base.copy(); d = ImageDraw.Draw(im); p = ease(t / (seconds * 0.7)); n = max(2, int(len(pts) * p * 10))
        seq = []
        for i in range(len(pts) - 1):
            for s in range(10): seq.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * s / 10, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * s / 10))
        seq = seq[:n]
        if len(seq) > 1: d.line(seq, fill=A, width=10, joint="curve")
        d.ellipse((pts[0][0] - 18, pts[0][1] - 18, pts[0][0] + 18, pts[0][1] + 18), fill=A)
        d.text((pts[0][0] - 60, pts[0][1] + 34), " ".join(start_label), font=F("Medium", 24), fill=OFF)
        return im
    return fr

def web_frames(site="rera.haryana.gov.in", title="REGISTRATION SEARCH", query="RC/REP/HARERA/GGM/...", result="Registered", note="Layout, approvals and completion date on record", accent="red", seconds=4.0):
    """A recreated government website panel: the query types itself, then the result row appears. Blur real numbers."""
    A = ACCENTS[accent]; base = dark_bg()
    def fr(t):
        im = base.copy(); d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = 120, 640, 960, 1120
        d.rounded_rectangle((x0, y0, x1, y1), 26, fill=(26, 29, 33), outline=(60, 64, 68), width=2)
        d.text((x0 + 40, y0 + 34), site, font=F("Medium", 24), fill=DIM)
        d.text((x0 + 40, y0 + 84), " ".join(title), font=F("Medium", 24), fill=OFF)
        d.rounded_rectangle((x0 + 40, y0 + 140, x1 - 40, y0 + 220), 12, fill=(17, 19, 21), outline=(80, 84, 88), width=2)
        k = int(len(query) * ease(t / (seconds * 0.45)))
        d.text((x0 + 64, y0 + 160), query[:k] + ("|" if int(t * 3) % 2 else ""), font=F("Regular", 34), fill=OFF)
        if t > seconds * 0.55:
            a = int(255 * ease((t - seconds * 0.55) / 0.4))
            d.rectangle((x0 + 40, y0 + 270, x0 + 72, y0 + 302), fill=A)
            d.line((x0 + 46, y0 + 287, x0 + 54, y0 + 296, x0 + 67, y0 + 277), fill=(255, 255, 255), width=4)
            d.text((x0 + 90, y0 + 266), result, font=F("Black", 34), fill=OFF)
            d.text((x0 + 40, y0 + 330), note, font=F("Regular", 26), fill=DIM)
        return im
    return fr

def sfx(out_dir="sfx"):
    os.makedirs(out_dir, exist_ok=True)
    run(f"ffmpeg -y -loglevel error -f lavfi -i \"sine=f=1800:d=0.06\" -af \"afade=t=out:st=0.01:d=0.05,volume=0.5\" {out_dir}/tick.wav")
    run(f"ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.35:c=pink\" -af \"highpass=f=600,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.2,volume=0.35\" {out_dir}/whoosh.wav")
    return f"{out_dir}/tick.wav", f"{out_dir}/whoosh.wav"

def overlay_all(base_mp4, ovs, out_mp4, script="ov/filter.txt"):
    inputs = " ".join(f"-i {p}" for p, _, _ in ovs); chain, last = [], "[0:v]"
    for i, (p, a, b) in enumerate(ovs, 1):
        lab = f"[v{i}]"; chain.append(f"{last}[{i}:v]overlay=0:0:enable='between(t,{a:.3f},{b - 0.001:.3f})'{lab}"); last = lab
    os.makedirs(os.path.dirname(script) or ".", exist_ok=True); open(script, "w").write(";".join(chain))
    run(f"ffmpeg -y -loglevel error -i {base_mp4} {inputs} -filter_complex_script {script} -map \"{last}\" {ENC} {out_mp4}")
    return out_mp4

if __name__ == "__main__":
    os.chdir("/tmp"); os.makedirs("/tmp/exdemo", exist_ok=True)
    acc = "red"
    frames = []
    f1 = dark_bg().convert("RGBA")
    f1 = Image.alpha_composite(f1, Image.open(hook(["Registry ho gayi,", "phir bhi [maalik] nahi."], acc, "/tmp/exdemo/hook.png")))
    frames.append(f1)
    f2 = extrude_frames(acc)(2.5).convert("RGBA")
    for p in (eyebrow(4, 5, "FAR · Floor area ratio", acc, "/tmp/exdemo/eb.png"), tracker(["Roads", "Highway", "Subsidy", "FAR", "RERA"], 3, {0, 1, 2}, acc, "/tmp/exdemo/tr.png")):
        f2 = Image.alpha_composite(f2, Image.open(p))
    caps = captions([["Plot", 0, .3], ["size", .3, .6], ["se", .6, .8], ["zyada", .8, 1.1], ["important", 1.1, 1.5], ["hai", 1.5, 1.7], ["FAR.", 1.7, 2.2]], {"far"}, acc, out_dir="/tmp/exdemo/cap")
    f2 = Image.alpha_composite(f2, Image.open(caps[-1][0])); frames.append(f2)
    f3 = route_frames("yellow")(3.5).convert("RGBA")
    f3 = Image.alpha_composite(f3, Image.open(eyebrow(2, 5, "Highway connectivity", "yellow", "/tmp/exdemo/eb2.png"))); frames.append(f3)
    f4 = web_frames(accent="teal")(3.8).convert("RGBA")
    f4 = Image.alpha_composite(f4, Image.open(tracker(["Plot", "Flat"], None, (), "teal", "/tmp/exdemo/tr2.png", title="Score", values=["2", "1"]))); frames.append(f4)
    sheet = Image.new("RGB", (W * 4 // 3, H // 3))
    for i, f in enumerate(frames): sheet.paste(f.convert("RGB").resize((W // 3, H // 3)), (i * W // 3, 0))
    sheet.save("/tmp/explainer_demo.jpg", quality=90); print("demo /tmp/explainer_demo.jpg")
