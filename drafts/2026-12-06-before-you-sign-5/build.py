"""Before You Sign #5 (6 Dec 2026 morning, D99 split test: the park-facing flat and PLC), adapted from #4: three layouts, word-by-word captions in series yellow,
animated data graphics, animated follow card. Based on drafts/avatar-pilot-2026-11-30/build2.py."""
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
YEL, INK, WHITE = (255, 210, 63), (15, 26, 23), (255, 255, 255)
F = "/usr/share/fonts/opentype/inter/"; PM = "/home/claude/trueyards-media/scripts/reel/fonts/IBMPlexMono-Bold.ttf"
def font(n, s): return ImageFont.truetype(F + n, s)
ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
for d in ("seg", "ov"): os.makedirs(d, exist_ok=True)
SEGS = json.load(open("segs.json")); FACEPLAN = {p[0]: p[3] for p in json.load(open("face_plan.json"))}
FACESRC = {p[0]: (f"face_{p[4]}.mp4" if len(p) > 4 else "face.mp4") for p in json.load(open("face_plan.json"))}
WORDS = json.load(open("words.json")); T = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 full_vo.mp3", shell=True))
FACE = "face.mp4"; FACE_Y = int(os.environ.get("FACE_Y", "470"))
IMG = {k: f"img/{k}.jpg" for k in "12345"}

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

def split(name, dur, off, top_img=None, top_clip=None, focus=(0.5, 0.5), z0=1.0, z1=1.06):
    n = round(dur * FPS); FACE = FACESRC.get(name, "face.mp4")
    if top_clip: top_in, top_f = f"-i {top_clip}", f"[0:v]scale={W}:{H // 2},fps={FPS},tpad=stop_mode=clone:stop_duration=3,setsar=1[top]"
    else:
        inp, f = kb(still(name, top_img, W, H // 2, focus), n, W, H // 2, z0, z1); top_in, top_f = inp, f"[0:v]{f},setsar=1[top]"
    run(f"ffmpeg -y -loglevel error {top_in} -ss {off} -i {FACE} -filter_complex "
        f"\"{top_f};[1:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,crop={W}:{H // 2}:0:{FACE_Y},setsar=1[bot];"
        f"[top][bot]vstack=inputs=2,format=yuv420p[v]\" -map [v] -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

S = {s[0]: s for s in SEGS}
def d(k): return round(S[k][3] - S[k][2], 3)
segs = [
    split("A", d("A"), FACEPLAN["A"], top_clip="gfx/hooktop.mp4"),
    clip("B", d("B"), "gfx/twins.mp4"),
    vis("C", d("C"), "img/park.jpg", focus=(0.5, 0.55), z0=1.0, z1=1.06),
    face("D", d("D"), FACEPLAN["D"]),
    clip("E", d("E"), "gfx/plan.mp4"),
    vis("F", d("F"), "img/1.jpg", focus=(0.5, 0.25), z0=1.0, z1=1.1),
    clip("G", d("G"), "gfx/maths.mp4"),
    vis("L", d("L"), "img/4.jpg", focus=(0.5, 0.22), z0=1.0, z1=1.08, zoom=1.9),
    split("H", d("H"), FACEPLAN["H"], top_clip="gfx/layoutplan.mp4"),
    face("I", d("I"), FACEPLAN["I"]),
    face("J", d("J"), FACEPLAN["J"]),
    split("K", d("K"), FACEPLAN["K"], top_clip="gfx/follow.mp4"),
]
open("seg/list.txt", "w").write("".join(f"file '{os.path.basename(s)}'\n" for s in segs))
run("cd seg && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy base.mp4")

# ---------- captions: 3 to 4 word phrases, the spoken word lights up in series yellow ----------
def layout(t):
    for n, k, a, b in SEGS:
        if a - 0.01 <= t < b: return n, k
    return "K", "split"
GRAPHIC = {"E", "G"}
def merge(ws):
    out=[]; i=0
    L=lambda k: ws[k][0].lower() if k < len(ws) else ""
    while i < len(ws):
        w=ws[i]; b=L(i)
        def put(txt, j): out.append([txt, w[1], ws[j][2]])
        out.append([w[0].replace("...",""), w[1], w[2]]); i+=1
    return out
def figures(ws):
    out = []; i = 0
    low = lambda k: ws[k][0].lower().strip(".,?:!") if k < len(ws) else ""
    def tail(k): return ws[k][0][-1] if ws[k][0][-1] in ".,?:!" else ""
    while i < len(ws):
        seq = [low(i + k) for k in range(6)]
        if seq[:5] == ["four", "and", "a", "half", "lakh"]:
            j = i + 5 if seq[5] == "rupees" else i + 4
            out.append(["₹4.5\u00a0lakh" + tail(j), ws[i][1], ws[j][2]]); i = j + 1; continue
        if seq[:2] in (["one", "hundred"], ["five", "hundred"], ["three", "hundred"]):
            j = i + 2 if seq[2] == "rupees" else i + 1
            out.append(["₹" + {"one": "100", "five": "500", "three": "300"}[seq[0]] + tail(j), ws[i][1], ws[j][2]]); i = j + 1; continue
        if seq[:4] == ["fifteen", "hundred", "square", "feet"]:
            out.append(["1,500", ws[i][1], ws[i + 1][2]]); out.append(["sq\u00a0ft" + tail(i + 3), ws[i + 2][1], ws[i + 3][2]]); i += 4; continue
        if seq[:2] == ["square", "foot"]:
            out.append(["sq\u00a0ft" + tail(i + 1), ws[i][1], ws[i + 1][2]]); i += 2; continue
        if seq[:3] == ["p", "l", "c"]:
            out.append(["PLC" + tail(i + 2), ws[i][1], ws[i + 2][2]]); i += 3; continue
        out.append([ws[i][0].replace("...", ""), ws[i][1], ws[i][2]]); i += 1
    return out
WORDS = figures(WORDS)
CF = font("InterDisplay-Black.otf", 74)
phr, cur = [], []
for w in WORDS:
    cur.append(w)
    end = w[0][-1] in ".?!,"
    if len(cur) >= 4 or (end and len(cur) >= 2) or w[0].endswith(("?", ".")):
        phr.append(cur); cur = []
if cur: phr.append(cur)
OV = []
def ov(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def clean(t): return t.replace("...", "").replace("thirty-one", "31").replace("forty-three", "43")
NUM = {"twelve": "1,200", "hundred": "", "eight": "", "forty.": "840.", "forty": "40", "thirty-one": "31%", "forty-three.": "43%.",
       "forty-three": "43%", "percent": "", "percent,": ",", "2019...": "2019", "2025.": "2025.", "O": "OC", "C": ""}
def disp(words):
    """Turn spoken words into display tokens (numbers as figures). Returns [(token, idx_of_word)]."""
    out = []; i = 0
    while i < len(words):
        w = words[i][0]; base = w.lower()
        if base == "twelve" and i + 1 < len(words) and words[i + 1][0].lower().startswith("hundred"):
            out.append(("1,200" + ("" if words[i + 1][0][-1].isalpha() else words[i + 1][0][-1]), i, i + 1)); i += 2; continue
        if base == "eight" and i + 2 < len(words) and words[i + 1][0] == "hundred" and words[i + 2][0] == "and":
            out.append(("840" + words[i + 3][0][len("forty"):] if i + 3 < len(words) else "840", i, i + 3)); i += 4; continue
        if base == "eight" and i + 1 < len(words) and words[i + 1][0].startswith("forty"):
            out.append(("840", i, i + 1)); i += 2; continue
        if base.startswith("thirty-one"): out.append(("31%", i, i + 1)); i += 2 if i + 1 < len(words) and words[i + 1][0].startswith("percent") else 1; continue
        if base.startswith("forty-three"):
            nxt = i + 1 < len(words) and words[i + 1][0].startswith("percent")
            out.append(("43%" + (words[i + 1][0][len("percent"):] if nxt else w[len("forty-three"):]), i, i + (1 if nxt else 0))); i += 2 if nxt else 1; continue
        if base == "forty" and i + 1 < len(words) and words[i + 1][0].startswith("percent"):
            out.append(("40%", i, i + 1)); i += 2; continue
        if base == "o" and i + 1 < len(words) and words[i + 1][0] == "C": out.append(("OC", i, i + 1)); i += 2; continue
        out.append((w.replace("...", "").replace("2019", "2019"), i, i)); i += 1
    return out
KEY = {"PLC.","preferential","super","built-up","approved","layout","RERA","agreement","feature","friend","more."}
k = 0
for ph in phr:
    toks = [(w[0], i, i) for i, w in enumerate(ph)]
    if ph[0][1] < S['A'][3] - 0.05 or ph[0][1] >= S['K'][2] - 0.05: continue
    t_start, t_end = ph[0][1], ph[-1][2] + 0.12
    nxt = phr[phr.index(ph) + 1][0][1] if phr.index(ph) + 1 < len(phr) else T
    t_end = min(max(t_end, min(nxt, t_end + 0.35)), nxt)
    n, kind = layout(t_start)
    for ti, (tok, a, b) in enumerate(toks):
        ws, we = ph[a][1], (toks[ti + 1] and ph[toks[ti + 1][1]][1]) if ti + 1 < len(toks) else t_end
        im = ov(); dr = ImageDraw.Draw(im)
        line = " ".join(t for t, _, _ in toks)
        lines, cur2 = [], ""
        for t_, _, _ in toks:
            c = (cur2 + " " + t_).strip()
            if dr.textlength(c, font=CF) > 900 and cur2: lines.append(cur2); cur2 = t_
            else: cur2 = c
        lines.append(cur2)
        lh = 92; total = lh * len(lines)
        if kind == "face": y = 1400 - total / 2
        elif kind == "split": y = 930 - total
        elif n in GRAPHIC: y = 1530 - total / 2
        else: y = 980 - total / 2
        idx = 0
        for ln in lines:
            x = (W - dr.textlength(ln, font=CF)) / 2
            for t_ in ln.split(" "):
                tw = dr.textlength(t_, font=CF)
                active = idx == ti
                col = YEL if active else WHITE
                if active and t_ in KEY or (active and any(ch.isdigit() for ch in t_)):
                    bb = dr.textbbox((x, y), t_, font=CF)
                    dr.rounded_rectangle((bb[0] - 12, bb[1] - 10, bb[2] + 12, bb[3] + 12), 16, fill=YEL + (255,)); col = INK
                else:
                    for ox, oy in ((0, 6), (3, 4), (-3, 4)): dr.text((x + ox, y + oy), t_, font=CF, fill=(0, 0, 0, 150))
                dr.text((x, y), t_, font=CF, fill=col + (255,), stroke_width=0 if col == INK else 3, stroke_fill=(0, 0, 0, 255))
                x += tw + dr.textlength(" ", font=CF); idx += 1
            y += lh
        p = f"ov/c{k:03d}.png"; im.save(p); OV.append((p, ws, we)); k += 1

def label(txt, xy, name, t0, t1, size=28, fill=WHITE, bg=(0, 0, 0, 120), center=False, fnt=None):
    im = ov(); dr = ImageDraw.Draw(im); f = fnt or font("Inter-SemiBold.otf", size); x, y = xy
    if center: x = (W - dr.textlength(txt, font=f)) / 2
    bb = dr.textbbox((x, y), txt, font=f)
    dr.rounded_rectangle((bb[0] - 16, bb[1] - 10, bb[2] + 16, bb[3] + 10), 14, fill=bg)
    dr.text((x, y), txt, font=f, fill=fill + (255,)); p = f"ov/{name}.png"; im.save(p); OV.append((p, t0, t1))

# hook: big title on the top half for the first 5 s, series tag on frame 0
def hook():
    f = font("InterDisplay-Black.otf", 96)
    def card(name, a, b, lines, y=360):
        im = ov(); dr = ImageDraw.Draw(im)
        for txt, hi in lines:
            x = (W - dr.textlength(txt, font=f)) / 2; cx = x
            for w_ in txt.split(" "):
                ww = dr.textlength(w_, font=f)
                if hi and w_.strip(".,") in hi:
                    bb = dr.textbbox((cx, y), w_, font=f); dr.rounded_rectangle((bb[0] - 14, bb[1] - 12, bb[2] + 14, bb[3] + 16), 20, fill=YEL + (255,))
                    dr.text((cx, y), w_, font=f, fill=INK + (255,))
                else:
                    for ox, oy in ((0, 6), (3, 4)): dr.text((cx + ox, y + oy), w_, font=f, fill=(0, 0, 0, 170))
                    dr.text((cx, y), w_, font=f, fill=WHITE + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
                cx += ww + dr.textlength(" ", font=f)
            y += 112
        p = f"ov/{name}.png"; im.save(p); OV.append((p, a, b))
    card("h1", 0, S["A"][3], [("That park view", []), ("can cost you", []), ("₹4.5 lakh.", ["₹4.5", "lakh"])], y=560)
hook()
label("BEFORE YOU SIGN  #5", (60, 60), "tag", 0, S["A"][3], fnt=ImageFont.truetype(PM, 40), fill=INK, bg=YEL + (255,))
label("Rates: Sobha, Brigade Group PLC guides (indicative)", (0, 1700), "src1", S["F"][2], S["F"][3], size=26, center=True)
label("Billed on super built-up area: Sobha, Godrej Properties guides", (0, 1700), "src2", S["G"][2], S["G"][3], size=26, center=True)
label("Before you pay PLC, check 2 things", (0, 330), "chk", S["L"][2], S["L"][3], fnt=font("InterDisplay-ExtraBold.otf", 56), fill=WHITE, bg=(18, 18, 20, 230), center=True)
label("RERA Act 2016, s. 4(2)(d), 11(1)(b): layout plan on the state RERA site", (0, 1760), "src3", S["H"][2], S["H"][3], size=24, center=True)
label("1. Park on the approved layout (state RERA site)", (0, 250), "c1", S["I"][2], S["I"][3], fnt=font("InterDisplay-ExtraBold.otf", 42), fill=WHITE, bg=(18, 18, 20, 220), center=True)
label("2. The feature named in your agreement", (0, 350), "c2", S["I"][2] + 1.0, S["I"][3], fnt=font("InterDisplay-ExtraBold.otf", 42), fill=WHITE, bg=(18, 18, 20, 220), center=True)
label("General information, not legal advice. Rules vary by state.", (0, 1760), "src4", S["I"][2], S["I"][3], size=24, center=True)
OV.sort(key=lambda o: (0 if "/miss" in o[0] else 1, o[1]))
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
