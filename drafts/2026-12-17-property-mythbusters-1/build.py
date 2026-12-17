"""Property Mythbusters #1 (17 Dec 2026 morning, D128 format A, Hinglish, explainer world, yellow)."""
import os, sys, json, subprocess
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw
ACC = "yellow"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
R = "/home/claude/trueyards-media/library"; SV = f"{R}/stockvideo"; MD = f"{R}/media"
for d in ("seg", "ov"): os.makedirs(d, exist_ok=True)
LINES = json.load(open("lines.json")); WORDS = json.load(open("words.json"))
FP = {p[0]: p[3] for p in json.load(open("face_plan.json"))}
T = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 full_vo.mp3", shell=True))
FACE = "face.mp4"; FACE_Y = int(os.environ.get("FACE_Y", "470")); BLEND = 120
def dur(k): return round(LINES[k][3] - LINES[k][2], 3)
def S(k): return LINES[k][2]
def E(k): return LINES[k][3]
FIN = f"{grade_cool},{grain_filter(6)}"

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

def face(name, d, off):
    n = round(d * FPS)
    run(f"ffmpeg -y -loglevel error -ss {off} -i {FACE} -an -vf \"scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

mk = Image.new("L", (W, H // 2 + BLEND), 255); md = ImageDraw.Draw(mk)
for y in range(2 * BLEND):
    md.line((0, H // 2 - BLEND + y, W, H // 2 - BLEND + y), fill=int(255 * (1 - y / (2 * BLEND - 1)) ** 1.4))
mk.save("seg/mask.png")
def split(name, d, off, top):
    n = round(d * FPS); TH = H // 2 + BLEND
    run(f"ffmpeg -y -loglevel error -i {top} -ss {off} -i {FACE} -loop 1 -i seg/mask.png -filter_complex "
        f"\"[0:v]scale={W}:{TH}:force_original_aspect_ratio=increase,crop={W}:{TH},fps={FPS},tpad=stop_mode=clone:stop_duration=20,format=rgba[t0];"
        f"[2:v]format=gray,scale={W}:{TH}[m];[t0][m]alphamerge[top];"
        f"[1:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,crop={W}:{H // 2 + BLEND}:0:{FACE_Y - BLEND},pad={W}:{H}:0:{H // 2 - BLEND},setsar=1[bot];"
        f"[bot][top]overlay=0:0:shortest=0,format=yuv420p[v]\" -map [v] -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"

# ---------- segments ----------
TOPH = H // 2 + BLEND
segs = []
segs.append(split("L0", dur(0), FP[0], clip("top0", dur(0) + 1, f"{SV}/ty1217-m-sign-3.mp4", ss=0.5, w=W, h=TOPH)))
segs.append(clip("L1", dur(1), f"{SV}/ty1217-m-street-1.mp4", ss=1.0, warm=True))
segs.append(face("L2", dur(2), FP[2]))
segs.append(withseq("L3", clip("b3", dur(3), f"{SV}/ty1217-m-office-2.mp4", ss=1.0, dark=0.22), "gfx/record", 0.6))
h4 = round(dur(4) * 0.5, 3)
segs.append(cat("L4", [still("b4a", h4, f"{MD}/2026-12-17-morning-2.png", 1.15, 1.3, focus=(0.75, 0.42)),
                       clip("b4b", round(dur(4) - h4, 3), f"{SV}/ty1217-m-office-1.mp4", ss=0.3)]))
segs.append(withseq("L5", clip("b5", dur(5), f"{SV}/ty1217-m-office-2.mp4", ss=6.0, dark=0.3), "gfx/doc34", 0.2))
segs.append(withseq("L6", still("b6", dur(6), f"{MD}/2026-12-17-morning-1.png", 1.0, 1.08, focus=(0.5, 0.35), dark=0.3), "gfx/sc", 0.2))
segs.append(clip("L7", dur(7), f"{SV}/ty1217-m-keys-3.mp4", ss=0.5))
segs.append(split("L8", dur(8), FP[8], clip("top8", dur(8) + 1, f"{SV}/ty1217-m-keys-1.mp4", ss=1.0, warm=True, w=W, h=TOPH)))
segs.append(face("L9", dur(9), FP[9]))
segs.append(split("L10", dur(10), FP[10], "gfx/follow.mp4"))
base = cat("base", segs)

# ---------- overlays ----------
OV = []
OV.append((hook(["Registry ho gayi.", "Record mein maalik", "abhi bhi [seller]."], ACC, "ov/hook.png", y=200, size=100), 0, E(0)))
tag = blank(); dt = ImageDraw.Draw(tag); ft = F("Medium", 28); s = " ".join("PROPERTY MYTHBUSTERS") + "   #1"
dt.text((82, 118), s, font=ft, fill=(0, 0, 0, 160)); dt.text((80, 116), s, font=ft, fill=A + (255,)); tag.save("ov/tag.png")
OV.append(("ov/tag.png", 0, E(0)))
for i, k, lab in ((1, 1, "Myth"), (2, 3, "The step"), (3, 4, "The risk"), (4, 5, "The rule"), (5, 6, "The twist")):
    OV.append((eyebrow(i, 5, lab, ACC, f"ov/eb{i}.png"), S(k), E(k)))
TR = ["Sale deed", "Mutation", "Tax record"]
OV.append((tracker(TR, 1, {0}, ACC, "ov/tr3.png", title="Checklist"), S(3), E(3)))
OV.append((tracker(TR, 2, {0}, ACC, "ov/tr4.png", title="Checklist"), S(4), E(4)))
OV.append((tracker(TR, 1, {0}, ACC, "ov/tr5.png", title="Checklist"), S(5), E(5)))
OV.append((tracker(TR, None, {0, 1, 2}, ACC, "ov/tr7.png", title="Checklist"), S(7), E(7)))
# kit card on the face (line 9)
kc = blank(); dk = ImageDraw.Draw(kc); f1 = F("Medium", 30); f2 = F("Black", 120)
dk.text((80, 300), " ".join("COMMENT"), font=f1, fill=OFF + (255,))
bb = dk.textbbox((80, 350), "MUTATION", font=f2); dk.rectangle((bb[0] - 16, bb[1] - 14, bb[2] + 16, bb[3] + 18), fill=A + (255,))
dk.text((80, 350), "MUTATION", font=f2, fill=INK + (255,))
dk.text((82, 522), "Checklist DM mein", font=F("Light", 48), fill=(0, 0, 0, 150)); dk.text((80, 520), "Checklist DM mein", font=F("Light", 48), fill=OFF + (255,))
kc.save("ov/kit.png"); OV.append(("ov/kit.png", S(9) + 0.25, E(9)))
# sources and footage line on the rule segments
sl = blank(); ds = ImageDraw.Draw(sl); fs = F("Regular", 22)
for j, txt in enumerate(["Sources: UP Revenue Code 2006 s.34; UP order Jul 2025 (FPJ); Supreme Court 6 Sep 2021", "Representative footage (Pixabay) and illustration"]):
    x = (W - ds.textlength(txt, font=fs)) / 2; ds.text((x + 1, 1772 + j * 32), txt, font=fs, fill=(0, 0, 0, 180)); ds.text((x, 1770 + j * 32), txt, font=fs, fill=OFF + (220,))
sl.save("ov/src.png"); OV.append(("ov/src.png", S(3), E(7)))
# captions: per line, band by layout; skip line 0 (hook carries it) and line 10 (follow card carries it)
KEY = {"khatam", "ownership", "mutation", "kharij", "tax", "sawaal", "tehsildar", "45", "saboot", "dono", "dost", "checklist", "record"}
for k, lay, s0, e0 in LINES:
    if k in (0, 9, 10): continue
    ws = [w for w in WORDS if s0 - 0.01 <= w[1] < e0]
    band = {"FACE": "face", "SPLIT": "split", "VISUAL": "top"}[lay]
    if k in (3, 5, 6): band = "top"
    OV += captions(ws, KEY, ACC, band=band, out_dir=f"ov/c{k:02d}", size=70, t_end=e0)
# kit line caption sits under the card
ws = [w for w in WORDS if S(9) - 0.01 <= w[1] < E(9)]
OV += [(p, a, b) for p, a, b in captions(ws, set(), ACC, band="face", out_dir="ov/c09", size=60, t_end=E(9))]
overlay_all(base, OV, "video.mp4")

# ---------- audio: voice, 96 BPM bed, whoosh on cuts into visuals, tick when the tracker lights ----------
tick, whoosh = sfx("sfx")
wh = [S(k) - 0.12 for k in (1, 3, 4, 5, 6, 7, 10)]; tk = [S(3) + 0.1, S(4) + 0.1, S(7) + 0.1, S(9) + 0.3]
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
