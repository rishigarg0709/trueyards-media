"""Infrastructure Effect #1 (16 Dec 2026 morning, D127 Wednesday): what Jewar airport really changes. Adapted from Property Battle #1."""
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
YEL, INK, WHITE = (255, 210, 63), (15, 26, 23), (255, 255, 255)
F = "/usr/share/fonts/opentype/inter/"; PM = "/home/claude/trueyards-media/scripts/reel/fonts/IBMPlexMono-Bold.ttf"
def font(n, s): return ImageFont.truetype(F + n, s)
ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
for d in ("seg", "ov"): os.makedirs(d, exist_ok=True)
SEGS = json.load(open("segs.json")); FACEPLAN = {p[0]: p[3] for p in json.load(open("face_plan.json"))}
WORDS = json.load(open("words.json")); HITS = json.load(open("hits.json"))
T = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 full_vo.mp3", shell=True))
FACE = "face.mp4"; FACE_Y = int(os.environ.get("FACE_Y", "470")); BLEND = 160

def run(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(c)

def fit(img, w, h, focus=(0.5, 0.5), zoom=1.0):
    im = Image.open(img).convert("RGB"); iw, ih = im.size; r = max(w / iw, h / ih) * zoom
    nw, nh = int(iw * r), int(ih * r); im = im.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus[0]); y = int((nh - h) * focus[1]); return im.crop((x, y, x + w, y + h))

def still(name, img, w, h, focus, zoom=1.0):
    p = f"seg/{name}.png"; fit(img, w * 2, h * 2, focus, zoom).save(p); return p

def kb(png, n, w, h, z0, z1):
    return f"-framerate {FPS} -loop 1 -i {png}", f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={FPS}"

def vis(name, dur, img, focus=(0.5, 0.5), z0=1.0, z1=1.08, zoom=1.0):
    n = round(dur * FPS); inp, f = kb(still(name, img, W, H, focus, zoom), n, W, H, z0, z1)
    run(f"ffmpeg -y -loglevel error {inp} -vf \"{f},format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

def clip(name, dur, src):
    n = round(dur * FPS)
    run(f"ffmpeg -y -loglevel error -i {src} -vf \"scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=3,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

def face(name, dur, off):
    n = round(dur * FPS)
    run(f"ffmpeg -y -loglevel error -ss {off} -i {FACE} -an -vf \"scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

# gradient mask for the soft seam: the top visual (960 + BLEND px) fades out over its last 2*BLEND px into the face below
mk = Image.new("L", (W, H // 2 + BLEND), 255); md = ImageDraw.Draw(mk)
for y in range(2 * BLEND):
    v = int(255 * (1 - y / (2 * BLEND - 1)) ** 1.4); md.line((0, H // 2 - BLEND + y, W, H // 2 - BLEND + y), fill=v)
mk.save("seg/mask.png")

def split(name, dur, off, top_clip):
    n = round(dur * FPS); TH = H // 2 + BLEND
    run(f"ffmpeg -y -loglevel error -i {top_clip} -ss {off} -i {FACE} -loop 1 -i seg/mask.png -filter_complex "
        f"\"[0:v]scale={W}:{TH}:force_original_aspect_ratio=increase,crop={W}:{TH},fps={FPS},tpad=stop_mode=clone:stop_duration=3,format=rgba[t0];"
        f"[2:v]format=gray,scale={W}:{TH}[m];[t0][m]alphamerge[top];"
        f"[1:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,crop={W}:{H // 2 + BLEND}:0:{FACE_Y - BLEND},pad={W}:{H}:0:{H // 2 - BLEND},setsar=1[bot];"
        f"[bot][top]overlay=0:0:shortest=0,format=yuv420p[v]\" -map [v] -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

S = {s[0]: s for s in SEGS}
def d(k): return round(S[k][3] - S[k][2], 3)
segs = [
    split("A", d("A"), FACEPLAN["A"], "gfx/hookland.mp4"),
    clip("B", d("B"), "gfx/hookland2.mp4"),
    clip("C", d("C"), "gfx/terminal.mp4"),
    split("D", d("D"), FACEPLAN["D"], "gfx/capacity.mp4"),
    clip("E", d("E"), "gfx/metro.mp4"),
    clip("F", d("F"), "gfx/emptyland.mp4"),
    clip("G", d("G"), "gfx/emptyland2.mp4"),
    face("H", d("H"), FACEPLAN["H"]),
    face("I", d("I"), FACEPLAN["I"]),
    split("J", d("J"), FACEPLAN["J"], "gfx/follow.mp4"),
]
open("seg/list.txt", "w").write("".join(f"file '{os.path.basename(s)}'\n" for s in segs))
run("cd seg && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy base.mp4")

def layout(t):
    for n, k, a, b in SEGS:
        if a - 0.01 <= t < b: return n, k
    return "J", "split"
GRAPHIC = {"B", "C", "E", "F", "G"}

# ---------- spoken words to display tokens (figures for numbers) ----------
PHR = [(("thirty-eight","percent."),"38%."),(("ninety-four","percent"),"94%"),(("june","fifteenth,","twenty","twenty-six."),"15 June 2026."),(("twelve","million"),"12 million"),(("seventy","million"),"70 million"),(("twenty-forties.",),"2040s."),(("twenty","twenty-five"),"2025"),(("thirty-five","hundred"),"3,500")]
def figures(ws):
    out = []; i = 0
    low = lambda k: ws[k][0].lower().strip(".,?:!") if k < len(ws) else ""
    while i < len(ws):
        for ph, rep in PHR:
            if all(low(i + j) == p for j, p in enumerate(ph)):
                e = i + len(ph) - 1; tl = ws[e][0][-1] if ws[e][0][-1] in ".,?:!" else ""
                out.append([rep + tl, ws[i][1], ws[e][2]]); i = e + 1; break
        else:
            out.append([ws[i][0].replace("...", ""), ws[i][1], ws[i][2]]); i += 1
    return out
WORDS = figures(WORDS)
# key word per phrase: gets the single yellow accent box once spoken
KEY = {"38%.", "94%", "can't.", "15 June 2026.", "12 million", "70 million", "2040s.", "metro.", "plan.", "first.", "later.", "built,", "friend"}
CF = font("InterDisplay-Bold.otf", 70)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    end = w[0][-1] in ".?!,"
    if len(cur) >= 4 or (end and len(cur) >= 2) or w[0].endswith(("?", ".")):
        phr.append(cur); cur = []
if cur: phr.append(cur)
OV = []
def ov(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
k = 0
for pi, ph in enumerate(phr):
    if ph[0][1] < S['A'][3] - 0.05 or ph[0][1] >= S['J'][2] - 0.05: continue
    t_end = ph[-1][2] + 0.12
    nxt = phr[pi + 1][0][1] if pi + 1 < len(phr) else T
    t_end = min(max(t_end, min(nxt, t_end + 0.35)), nxt)
    n, kind = layout(ph[0][1])
    keyi = next((i for i, w in enumerate(ph) if w[0] in KEY or w[0].strip(".,?") in KEY or w[0].strip(".,?")+'.' in KEY ), None)
    for ti in range(len(ph)):
        ws = ph[ti][1]; we = ph[ti + 1][1] if ti + 1 < len(ph) else t_end
        im = ov(); dr = ImageDraw.Draw(im)
        toks = [w[0] for w in ph]
        lines, cur2 = [], []
        for idx, t_ in enumerate(toks):
            c = " ".join(toks[j] for j in cur2 + [idx])
            if dr.textlength(c, font=CF) > 920 and cur2: lines.append(cur2); cur2 = [idx]
            else: cur2.append(idx)
        lines.append(cur2)
        lh = 90; total = lh * len(lines)
        if kind == "face": y = 1420 - total / 2
        elif kind == "split": y = H // 2 - 40 - total
        elif n in GRAPHIC: y = 1610 - total / 2
        else: y = 1000 - total / 2
        if kind == "visual":
            mw = max(dr.textlength(" ".join(toks[j] for j in ln), font=CF) for ln in lines)
            sh_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh_)
            sd.rounded_rectangle(((W - mw) / 2 - 40, y - 24, (W + mw) / 2 + 40, y + total + 10), 30, fill=(8, 18, 32, 150))
            im = Image.alpha_composite(im, sh_.filter(ImageFilter.GaussianBlur(14))); dr = ImageDraw.Draw(im)
        for ln in lines:
            txt = " ".join(toks[j] for j in ln); x = (W - dr.textlength(txt, font=CF)) / 2
            for j in ln:
                t_ = toks[j]; tw = dr.textlength(t_, font=CF); spoken = j <= ti
                if j == keyi and spoken:
                    bb = dr.textbbox((x, y), t_, font=CF)
                    dr.rounded_rectangle((bb[0] - 12, bb[1] - 10, bb[2] + 12, bb[3] + 12), 14, fill=YEL + (255,))
                    dr.text((x, y), t_, font=CF, fill=INK + (255,))
                else:
                    a = 255 if spoken else 150
                    for ox, oy in ((0, 5), (2, 3), (-2, 3)): dr.text((x + ox, y + oy), t_, font=CF, fill=(0, 0, 0, int(a * 0.6)))
                    dr.text((x, y), t_, font=CF, fill=WHITE + (a,), stroke_width=2, stroke_fill=(0, 0, 0, int(a * 0.8)))
                x += tw + dr.textlength(" ", font=CF)
            y += lh
        p = f"ov/c{k:03d}.png"; im.save(p); OV.append((p, ws, we)); k += 1

def smallcaps(txt, y, name, t0, t1, size=24):
    im = ov(); dr = ImageDraw.Draw(im); f = ImageFont.truetype(PM, size); txt = txt.upper()
    x = (W - dr.textlength(txt, font=f)) / 2
    for ox, oy in ((0, 2), (2, 2)): dr.text((x + ox, y + oy), txt, font=f, fill=(0, 0, 0, 170))
    dr.text((x, y), txt, font=f, fill=(235, 240, 245, 235)); p = f"ov/{name}.png"; im.save(p); OV.append((p, t0, t1))

def chapter(num, words_, t0, t1):
    im = ov(); dr = ImageDraw.Draw(im); f = ImageFont.truetype(PM, 30); x, y = 60, 150
    s1 = f"{num} / 05"; s2 = "  " + words_.upper()
    dr.rounded_rectangle((x - 14, y - 12, x + 24 + dr.textlength(s1 + s2, font=f) + 18, y + 48), 12, fill=(8, 18, 32, 150))
    dr.rectangle((x, y + 4, x + 8, y + 36), fill=YEL + (255,))
    for ox, oy in ((0, 2), (2, 2)): dr.text((x + 24 + ox, y + oy), s1 + s2, font=f, fill=(0, 0, 0, 160))
    dr.text((x + 24, y), s1, font=f, fill=YEL + (255,)); dr.text((x + 24 + dr.textlength(s1, font=f), y), s2, font=f, fill=WHITE + (255,))
    p = f"ov/ch{num}.png"; im.save(p); OV.append((p, t0, t1))

# hook: big text on frame 0 on the top half (D73), key words on the yellow box
def hook():
    im = ov(); dr = ImageDraw.Draw(im)
    for txt, size, y, boxall in (("Land near Jewar: up 38%", 92, 215, False), ("94% of plots unbuilt", 112, 345, True)):
        f = font("InterDisplay-Black.otf", size)
        while dr.textlength(txt, font=f) > 940: size -= 2; f = font("InterDisplay-Black.otf", size)
        x = (W - dr.textlength(txt, font=f)) / 2
        if boxall:
            bb = dr.textbbox((x, y), txt, font=f); dr.rounded_rectangle((bb[0] - 22, bb[1] - 14, bb[2] + 22, bb[3] + 18), 22, fill=YEL + (255,))
            dr.text((x, y), txt, font=f, fill=INK + (255,))
        else:
            for ox, oy in ((0, 6), (3, 4)): dr.text((x + ox, y + oy), txt, font=f, fill=(0, 0, 0, 170))
            dr.text((x, y), txt, font=f, fill=WHITE + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    p = "ov/h1.png"; im.save(p); OV.append((p, 0, S["A"][3]))
hook()
im = ov(); dr = ImageDraw.Draw(im); tf = ImageFont.truetype(PM, 36); tag = "INFRASTRUCTURE EFFECT  #1"
dr.rounded_rectangle((50, 110, 50 + dr.textlength(tag, font=tf) + 40, 170), 12, fill=YEL + (255,)); dr.text((70, 118), tag, font=tf, fill=INK + (255,))
im.save("ov/tag.png"); OV.append(("ov/tag.png", 0, S["A"][3]))
chapter("01", "Built", S["C"][2], S["C"][3])
chapter("02", "Planned", S["D"][2], S["D"][3])
chapter("03", "Not built yet", S["E"][2], S["E"][3])
chapter("04", "Proven", S["F"][2], S["F"][3])
chapter("05", "The lesson", S["G"][2], S["G"][3])
smallcaps("Sources: Wikipedia (NIA, YEIDA) · ANAROCK via Business Today 2022", 1790, "src1", S["C"][2], S["G"][3], 19)
smallcaps("Invest UP survey via Business Today 2025", 1820, "src2", S["C"][2], S["G"][3], 19)
smallcaps("Stock footage: Pixabay · not the Jewar site", 1850, "legal1", S["B"][2], S["G"][3], 19)
def bignum(name, txt, sub, t0, t1, y=560):
    im = ov(); dr = ImageDraw.Draw(im); f = font("InterDisplay-Black.otf", 260); x = (W - dr.textlength(txt, font=f)) / 2
    bb = dr.textbbox((x, y), txt, font=f); dr.rounded_rectangle((bb[0] - 30, bb[1] - 24, bb[2] + 30, bb[3] + 30), 30, fill=YEL + (255,))
    dr.text((x, y), txt, font=f, fill=INK + (255,)); sf = font("InterDisplay-Bold.otf", 52)
    for k, line in enumerate(sub):
        sx = (W - dr.textlength(line, font=sf)) / 2
        for ox, oy in ((0, 4), (2, 3)): dr.text((sx + ox, bb[3] + 70 + k * 66 + oy), line, font=sf, fill=(0, 0, 0, 180))
        dr.text((sx, bb[3] + 70 + k * 66), line, font=sf, fill=WHITE + (255,), stroke_width=2, stroke_fill=(0, 0, 0, 200))
    p = f"ov/{name}.png"; im.save(p); OV.append((p, t0, t1))
bignum("b94", "94%", ("of ~3,500 industrial plots", "undeveloped (2025 survey)"), S["F"][2] + HITS["ninety"], S["F"][3])
def card(name, lines, t0, t1, y=420):
    im = ov(); dr = ImageDraw.Draw(im); f = font("InterDisplay-Bold.otf", 58); lh = 92
    mw = max(dr.textlength(l, font=f) for l, _ in lines)
    sh_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh_)
    sd.rounded_rectangle(((W - mw) / 2 - 50, y - 40, (W + mw) / 2 + 50, y + lh * len(lines) + 10), 34, fill=(12, 14, 16, 200))
    im = Image.alpha_composite(im, sh_); dr = ImageDraw.Draw(im)
    for k, (l, hot) in enumerate(lines):
        x = (W - dr.textlength(l, font=f)) / 2; yy = y + k * lh
        if hot:
            bb = dr.textbbox((x, yy), l, font=f); dr.rounded_rectangle((bb[0] - 14, bb[1] - 10, bb[2] + 14, bb[3] + 12), 14, fill=YEL + (255,))
            dr.text((x, yy), l, font=f, fill=INK + (255,))
        else: dr.text((x, yy), l, font=f, fill=WHITE + (255,))
    p = f"ov/{name}.png"; im.save(p); OV.append((p, t0, t1))
card("boxes", [("Built", True), ("Planned", False), ("Not built yet", False), ("Proven", False)], S["B"][2] + 0.2, S["B"][3])
card("built", [("Flights since 15 June 2026", False), ("1 runway · 1 terminal", False), ("12 million a year", True)], S["C"][2] + HITS["twelve"] - 0.2, S["C"][3])
card("notbuilt", [("Direct metro  ✗", True), ("Rapid rail (RRTS)  ✗", False), ("Both still planned", False)], S["E"][2] + HITS["no"], S["E"][3])
card("lesson", [("Land prices: first", True), ("Jobs, metro, neighbours:", False), ("years later", False)], S["G"][2] + HITS["jobs"] - 0.3, S["G"][3])
inputs = " ".join(f"-i {p}" for p, _, _ in OV)
chain, last = [], "[0:v]"
for i, (p, a, b) in enumerate(OV, 1):
    lab = f"[v{i}]"; chain.append(f"{last}[{i}:v]overlay=0:0:enable='between(t,{a:.3f},{b - 0.001:.3f})'{lab}"); last = lab
open("ov/filter.txt", "w").write(";".join(chain))
run(f"ffmpeg -y -loglevel error -i seg/base.mp4 {inputs} -filter_complex_script ov/filter.txt -map \"{last}\" {ENC} video.mp4")
run(f"ffmpeg -y -loglevel error -i full_vo.mp3 -i music.mp3 -filter_complex "
    f"\"[0:a]apad=whole_dur={T}[vo];[1:a]aloop=loop=-1:size=2e9,atrim=0:{T},volume=0.09,afade=t=out:st={T - 1.5}:d=1.5[m];"
    f"[vo][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]\" -map [a] -c:a aac -b:a 192k mix.m4a")
run("ffmpeg -y -loglevel error -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest reel.tmp.mp4 && mv reel.tmp.mp4 reel.mp4")
print("done", subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 reel.mp4", shell=True).decode().strip())
