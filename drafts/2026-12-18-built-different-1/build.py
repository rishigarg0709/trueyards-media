"""Built Different #1 (18 Dec 2026 evening, D128 format D, Hinglish, explainer world, teal, avatar D139).
FACELESS=1 env builds the faceless fallback (face lines over visuals)."""
import os, sys, json, subprocess
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw
ACC = "teal"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
R = "/home/claude/trueyards-media/library"; SV = f"{R}/stockvideo"; MD = f"{R}/media"; ST = f"{R}/stock"
for d in ("seg", "ov"): os.makedirs(d, exist_ok=True)
LINES = json.load(open("lines.json")); WORDS = json.load(open("words.json"))
FP = {p[0]: p[3] for p in json.load(open("face_plan.json"))}
T = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 full_vo.mp3", shell=True))
FACELESS = os.environ.get("FACELESS") == "1"
FACE = "face.mp4"; FACE_Y = int(os.environ.get("FACE_Y", "470")); BLEND = 120
def dur(k): return round(LINES[k][3] - LINES[k][2], 3)
def S(k): return LINES[k][2]
def E(k): return LINES[k][3]

def clip(name, d, src, ss=0, dark=0.0, warm=False, w=W, h=H):
    n = round(d * FPS); g = grade_warm if warm else grade_cool
    dk = f",eq=brightness={-dark}:saturation=0.8" if dark else ""
    run(f"ffmpeg -y -loglevel error -ss {ss} -i {src} -an -vf \"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={FPS},{g}{dk},{grain_filter(6)},tpad=stop_mode=clone:stop_duration=20,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4")
    return f"seg/{name}.mp4"

def still(name, d, img, z0=1.0, z1=1.1, focus=(0.5, 0.5), dark=0.0, w=W, h=H):
    n = round(d * FPS); im = Image.open(img).convert("RGB"); iw, ih = im.size; r = max(2 * w / iw, 2 * h / ih)
    im = im.resize((int(iw * r), int(ih * r)), Image.LANCZOS); x = int((im.width - 2 * w) * focus[0]); y = int((im.height - 2 * h) * focus[1])
    im.crop((x, y, x + 2 * w, y + 2 * h)).save(f"seg/{name}.png")
    dk = f",eq=brightness={-dark}:saturation=0.85" if dark else ""
    run(f"ffmpeg -y -loglevel error -framerate {FPS} -loop 1 -i seg/{name}.png -vf \"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={FPS}{dk},{grain_filter(5)},format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4")
    return f"seg/{name}.mp4"

def withseq(name, base, seqdir, delay=0.0):
    run(f"ffmpeg -y -loglevel error -i {base} -framerate {FPS} -itsoffset {delay} -i {seqdir}/%04d.png -filter_complex \"[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]\" -map [v] {ENC} seg/{name}.mp4")
    return f"seg/{name}.mp4"

def cat(name, parts):
    open(f"seg/{name}.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    run(f"cd seg && ffmpeg -y -loglevel error -f concat -safe 0 -i {name}.txt -c copy {name}.mp4"); return f"seg/{name}.mp4"

def face(name, d, off, alt):
    if FACELESS: return alt()
    n = round(d * FPS)
    run(f"ffmpeg -y -loglevel error -ss {off} -i {FACE} -an -vf \"scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

mk = Image.new("L", (W, H // 2 + BLEND), 255); md = ImageDraw.Draw(mk)
for y in range(2 * BLEND):
    md.line((0, H // 2 - BLEND + y, W, H // 2 - BLEND + y), fill=int(255 * (1 - y / (2 * BLEND - 1)) ** 1.4))
mk.save("seg/mask.png")
def split(name, d, off, top, alt):
    if FACELESS: return alt()
    n = round(d * FPS); TH = H // 2 + BLEND
    run(f"ffmpeg -y -loglevel error -i {top} -ss {off} -i {FACE} -loop 1 -i seg/mask.png -filter_complex "
        f"\"[0:v]scale={W}:{TH}:force_original_aspect_ratio=increase,crop={W}:{TH},fps={FPS},tpad=stop_mode=clone:stop_duration=20,format=rgba[t0];"
        f"[2:v]format=gray,scale={W}:{TH}[m];[t0][m]alphamerge[top];"
        f"[1:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,crop={W}:{H // 2 + BLEND}:0:{FACE_Y - BLEND},pad={W}:{H}:0:{H // 2 - BLEND},setsar=1[bot];"
        f"[bot][top]overlay=0:0:shortest=0,format=yuv420p[v]\" -map [v] -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

TOPH = H // 2 + BLEND
IMG1 = f"{MD}/2026-12-18-evening-1-4k.jpg"; IMG2 = f"{MD}/2026-12-18-evening-2-4k.jpg"
segs = []
def trim(name, src, d, ss=0):
    n = round(d * FPS)
    run(f"ffmpeg -y -loglevel error -ss {ss} -i {src} -an -vf \"fps={FPS},tpad=stop_mode=clone:stop_duration=20,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"
def padfollow():
    run(f"ffmpeg -y -loglevel error -i gfx/follow.mp4 -vf \"scale=1080:1120,pad=1080:1920:0:200:color=0x111315,fps={FPS},tpad=stop_mode=clone:stop_duration=5,format=yuv420p\" -frames:v {round(dur(9) * FPS)} {ENC} seg/L9.mp4"); return "seg/L9.mp4"
def part(k, f): return round(dur(k) * f, 3)
def rest(k, f): return round(dur(k) - part(k, f), 3)
# 0 SPLIT hook over the bright printed building
segs.append(split("L0", dur(0), FP.get(0, 0), still("top0", dur(0) + 1, IMG1, 1.0, 1.1, focus=(0.5, 0.47), w=W, h=TOPH), lambda: still("L0", dur(0), IMG1, 1.0, 1.12)))
# 1 Bengaluru footage, then the pin
segs.append(cat("L1", [clip("b1a", part(1, 0.5), f"{SV}/ty1218c-blr-1.mp4", warm=True), trim("b1b", "gfx/pinmap.mp4", rest(1, 0.5))]))
# 2 FACE with the two bars (faceless: site crew)
segs.append(withseq("L2", face("L2b", dur(2), FP.get(2, 0), lambda: clip("L2b", dur(2), f"{SV}/ty1218c-concrete-2.mp4")), "gfx/bars", 0.0))
# 3 printer drawing, mixer footage for "special concrete", back to the drawing
p1, p2 = part(3, 0.46), part(3, 0.24)
segs.append(cat("L3", [trim("b3a", "gfx/printer.mp4", p1), clip("b3b", p2, f"{SV}/ty1218c-wall-1.mp4", ss=4.0, warm=True, dark=-0.12), trim("b3c", "gfx/printer.mp4", round(dur(3) - p1 - p2, 3), ss=p1 + p2)]))
# 4 wall section with labels
segs.append(withseq("L4", still("b4", dur(4), IMG2, 1.0, 1.1, focus=(0.5, 0.3), dark=0.15), "gfx/wall", 0.0))
# 5 cost card over real site footage
segs.append(withseq("L5", clip("b5", dur(5), f"{SV}/ty1218c-concrete-1.mp4", dark=0.15), "gfx/cost", 0.0))
# 6 FACE caveat
segs.append(face("L6", dur(6), FP.get(6, 0), lambda: still("L6", dur(6), IMG1, 1.1, 1.2, dark=0.1)))
# 7 SPLIT send line over an Indian house going up
segs.append(split("L7", dur(7), FP.get(7, 0), clip("top7", dur(7) + 1, f"{SV}/ty1218c-workers-2.mp4", warm=True, w=W, h=TOPH), lambda: clip("L7", dur(7), f"{SV}/ty1218c-workers-2.mp4", warm=True)))
# 8 FACE question with HAAN / NA
segs.append(withseq("L8", face("L8b", dur(8), FP.get(8, 0), lambda: still("L8b", dur(8), IMG1, 1.2, 1.1)), "gfx/vote", 0.0))
# 9 SPLIT follow card
segs.append(split("L9", dur(9), FP.get(9, 0), "gfx/follow.mp4", lambda: padfollow()))
base = cat("base", segs)

OV = []
scr = blank(); dsc = ImageDraw.Draw(scr)
for y in range(820): dsc.line((0, y, W, y), fill=(0, 0, 0, int(165 * (1 - y / 820) ** 1.3)))
scr.save("ov/scrim.png")
for k in (0, 1, 3, 4, 5, 7): OV.append(("ov/scrim.png", S(k), E(k)))
OV.append((hook(["[43 din] mein", "bani building."], ACC, "ov/hook.png", y=200, size=112), 0, E(0)))
tag = blank(); dt = ImageDraw.Draw(tag); ft = F("Medium", 28); s_ = " ".join("BUILT DIFFERENT") + "   #1"
dt.text((82, 118), s_, font=ft, fill=(0, 0, 0, 160)); dt.text((80, 116), s_, font=ft, fill=A + (255,)); tag.save("ov/tag.png")
OV.append(("ov/tag.png", 0, E(0)))
for i, k, lab in ((1, 1, "Post office"), (2, 2, "Time"), (3, 3, "Kaise"), (4, 4, "Deewar"), (5, 5, "Kharcha")):
    OV.append((eyebrow(i, 5, lab, ACC, f"ov/eb{i}.png"), S(k), E(k)))
sl = blank(); ds = ImageDraw.Draw(sl); fs = F("Regular", 22)
for j, txt in enumerate(["Sources: Deccan Herald/PTI 18 Aug 2023; 3D Printing Industry; The Engineer", "Representative footage (Pixabay) and illustration"]):
    x = (W - ds.textlength(txt, font=fs)) / 2; ds.text((x + 1, 1772 + j * 32), txt, font=fs, fill=(0, 0, 0, 180)); ds.text((x, 1770 + j * 32), txt, font=fs, fill=OFF + (220,))
sl.save("ov/src.png"); OV.append(("ov/src.png", S(1), E(5)))
KEY = {"2023", "1,021", "aath", "robotic", "layer", "jaldi", "jud", "teen", "reinforcement", "neev", "26", "40", "demonstrator", "saste", "saabit", "dost", "printed", "na"}
for k, lay, s0, e0 in LINES:
    if k in (0, 9): continue
    ws = [w for w in WORDS if s0 - 0.01 <= w[1] < e0]
    band = "top"
    if lay == "SPLIT" and not FACELESS: band = "split"
    if lay == "FACE": band = "face"
    OV += captions(ws, KEY, ACC, band=band, out_dir=f"ov/c{k:02d}", size=70, t_end=e0)
overlay_all(base, OV, "video.mp4")

tick, whoosh = sfx("sfx")
wh = [S(k) - 0.12 for k in (1, 3, 4, 5, 7, 9)]; tk = [S(2) + 0.2, S(4) + 0.2, S(4) + 1.2, S(4) + 2.4, S(5) + 2.3, E(8) - 1.4]
ins = "-i full_vo.mp3 -i music.mp3 " + " ".join(f"-i {whoosh}" for _ in wh) + " " + " ".join(f"-i {tick}" for _ in tk)
fl = [f"[0:a]apad=whole_dur={T}[vo]", f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{T},volume=0.10,afade=t=out:st={T - 1.5}:d=1.5[m]"]
lab = []
for i, t in enumerate(wh + tk):
    ms = int(max(0, t) * 1000); fl.append(f"[{i + 2}:a]adelay={ms}|{ms},volume={0.8 if i < len(wh) else 0.6}[s{i}]"); lab.append(f"[s{i}]")
fl.append(f"[vo][m]{''.join(lab)}amix=inputs={2 + len(lab)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
open("ov/afilter.txt", "w").write(";".join(fl))
run(f"ffmpeg -y -loglevel error {ins} -filter_complex_script ov/afilter.txt -map [a] -c:a aac -b:a 192k mix.m4a")
run("ffmpeg -y -loglevel error -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest reel-master.mp4")
print("done", subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 reel-master.mp4", shell=True).decode().strip())
