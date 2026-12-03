"""Why India Looks Like This #16 (3 Dec 2026 evening, black water tanks). From Before You Sign #2 (2 Dec 2026 morning, OC vs possession letter), adapted from #1: three layouts, word-by-word captions in series yellow,
animated data graphics, animated follow card. Based on drafts/avatar-pilot-2026-11-30/build2.py."""
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
YEL, INK, WHITE = (40, 195, 157), (6, 18, 14), (255, 255, 255)
F = "/usr/share/fonts/opentype/inter/"; PM = "/home/claude/trueyards-media/scripts/reel/fonts/IBMPlexMono-Bold.ttf"
def font(n, s): return ImageFont.truetype(F + n, s)
ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"
for d in ("seg", "ov"): os.makedirs(d, exist_ok=True)
SEGS = json.load(open("segs.json")); FACEPLAN = {p[0]: p[3] for p in json.load(open("face_plan.json"))}
FACESRC = {p[0]: (f"face_{p[4]}.mp4" if len(p) > 4 else "face.mp4") for p in json.load(open("face_plan.json"))}
WORDS = json.load(open("words.json")); T = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 full_vo.mp3", shell=True))
FACE = "face.mp4"; FACE_Y = int(os.environ.get("FACE_Y", "470"))
IMG = {k: f"img/{k}.jpg" for k in "1234rt"}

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
C1 = 1.2
def padclip(name, dur, src):
    n = round(dur * FPS)
    run(f"ffmpeg -y -loglevel error -i {src} -vf \"scale={W}:{H//2},pad={W}:{H}:0:{H//4}:0x0B0F14,fps={FPS},tpad=stop_mode=clone:stop_duration=3,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"
segs = [
    vis("A", d("A"), IMG["4"], (0.5, 0.6), 1.0, 1.06),
    vis("B1", 2.0, IMG["4"], (0.5, 0.5), 1.06, 1.0),
    vis("B2", round(d("B") - 2.0, 3), IMG["4"], (0.25, 0.85), 1.0, 1.08, zoom=1.4),
    vis("C1", C1, IMG["3"], (0.5, 0.45), 1.0, 1.06),
    clip("C2", round(d("C") - C1, 3), "gfx/clock.mp4"),
    vis("D", d("D"), IMG["t"], (0.5, 0.6), 1.0, 1.08),
    vis("E1", round(d("E") / 2, 3), IMG["1"], (0.5, 0.4), 1.0, 1.06),
    vis("E2", round(d("E") - round(d("E") / 2, 3), 3), IMG["1"], (0.5, 0.75), 1.08, 1.16, zoom=1.35),
    vis("F", d("F"), IMG["4"], (0.1, 0.9), 1.05, 1.18, zoom=1.6),
    vis("G1", round(d("G") / 2, 3), IMG["2"], (0.5, 0.5), 1.0, 1.06),
    vis("G2", round(d("G") - round(d("G") / 2, 3), 3), IMG["2"], (0.85, 0.55), 1.0, 1.08, zoom=1.5),
    vis("H1", round(d("H") / 2, 3), IMG["3"], (0.2, 0.7), 1.0, 1.08, zoom=1.4),
    vis("H2", round(d("H") - round(d("H") / 2, 3), 3), IMG["1"], (0.75, 0.85), 1.1, 1.0, zoom=1.6),
    vis("I", d("I"), IMG["4"], (0.5, 0.45), 1.0, 1.07),
    padclip("J", d("J"), "gfx/follow.mp4"),
]
open("seg/list.txt", "w").write("".join(f"file '{os.path.basename(s)}'\n" for s in segs))
run("cd seg && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy base.mp4")

# ---------- captions: 3 to 4 word phrases, the spoken word lights up in series yellow ----------
def layout(t):
    for n, k, a, b in SEGS:
        if a - 0.01 <= t < b: return n, "visual"
    return "J", "visual"
GRAPHIC = {"C"}
def merge(ws):
    out=[]; i=0
    L=lambda k: ws[k][0].lower().strip(".,?!") if k < len(ws) else ""
    while i < len(ws):
        w=ws[i]; b=L(i); tail=lambda j: "".join(c for c in ws[j][0][-1:] if c in ".,?!")
        if b=="twenty" and L(i+1).startswith("twenty-one"): out.append(["2021"+tail(i+1), w[1], ws[i+1][2]]); i+=2; continue
        if b=="twenty": out.append(["20"+tail(i), w[1], w[2]]); i+=1; continue
        if b=="four": out.append(["4"+tail(i), w[1], w[2]]); i+=1; continue
        out.append([w[0].replace("...",""), w[1], w[2]]); i+=1
    return out
WORDS = merge(WORDS)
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
KEY = {"20","4","black.","black?","black","algae","Puri","Puri,","2021.","gravity","opaque","dark,","upstairs.","dry"}
k = 0
for ph in phr:
    toks = [(w[0], i, i) for i, w in enumerate(ph)]
    if ph[0][1] < S['A'][3] - 0.05 or ph[0][1] >= S['J'][2] - 0.05: continue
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
        elif n in GRAPHIC: y = 1590 - total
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
    f = font("InterDisplay-Black.otf", 118)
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
            y += 136
        p = f"ov/{name}.png"; im.save(p); OV.append((p, a, b))
    card("h1", 0, S["A"][3], [("Indian taps", []), ("run dry about", []), ("20 hours", ["20"]), ("a day.", [])], y=290)
hook()
label("WHY INDIA LOOKS LIKE THIS  #16", (60, 170), "tag", 0, S["A"][3], fnt=ImageFont.truetype(PM, 40), fill=INK, bg=YEL + (255,))
label("Sources: The Conversation, 2023; World Bank", (0, 1660), "src1", S["B"][2], S["B"][3], size=24, center=True)
label("Puri, Odisha, July 2021. Source: ThePrint, 2 Apr 2024", (0, 1660), "src2", S["H"][2], S["H"][3], size=24, center=True)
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
run("ffmpeg -y -loglevel error -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest reel.tmp.mp4 && mv reel.tmp.mp4 reel_faceless.mp4")
print("done", subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 reel_faceless.mp4", shell=True).decode().strip())
