"""Scam Alert #2 (18 Dec 2026 morning, D128 format A, Hinglish, explainer world, red)."""
import os, sys, json, math, subprocess
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw
ACC = "red"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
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
def wt(k, word, nth=0): return [w[1] for w in WORDS if S(k) - .01 <= w[1] < E(k) and w[0].lower().strip(".,:?") == word][nth] - S(k)
TOPH = H // 2 + BLEND; B = f"{SV}/ty1218b"
segs = []
segs.append(split("L0", dur(0), FP[0], clip("top0", dur(0) + 1, f"{B}-balcony-1.mp4", ss=1.0, warm=True, w=W, h=TOPH)))
segs.append(withseq("L1", clip("b1", dur(1), f"{B}-signing-3.mp4", ss=1.0, dark=0.12), "gfx/deal", 0.5))
h2 = 1.5
segs.append(cat("L2", [clip("b2a", h2, f"{B}-lock-1.mp4", ss=0.2), withseq("b2c", clip("b2b", round(dur(2) - h2, 3), f"{B}-balcony-3.mp4", ss=1.0, dark=0.2), "gfx/twice", 0.0)]))
segs.append(face("L3", dur(3), FP[3]))
segs.append(withseq("L4", clip("b4", dur(4), f"{B}-gavel-3.mp4", ss=1.0, dark=0.02), "gfx/court", 0.6))
segs.append(split("L5", dur(5), FP[5], "gfx/refund.mp4"))
h6 = round(wt(6, "ek"), 3)
segs.append(withseq("L6", cat("b6", [clip("b6a", h6, f"{B}-balcony-2.mp4", ss=2.0, dark=0.15), clip("b6b", round(dur(6) - h6, 3), f"{SV}/ty1217-m-office-2.mp4", ss=1.0, dark=0.15)]), "gfx/ec", 0.0))
t3, t4 = round(wt(7, "teen"), 3), round(wt(7, "chaar"), 3)
segs.append(withseq("L7", cat("b7", [clip("b7a", t3, f"{SV}/ty1217-m-office-2.mp4", ss=8.0, dark=0.15), clip("b7b", round(t4 - t3, 3), f"{B}-gavel-2.mp4", ss=2.0, dark=0.25), clip("b7c", round(dur(7) - t4, 3), f"{B}-opendoor-3.mp4", ss=0.5)]), "gfx/rera", 0.0))
segs.append(split("L8", dur(8), FP[8], clip("top8", dur(8) + 1, f"{B}-signing-1.mp4", ss=3.5, warm=True, w=W, h=TOPH)))
segs.append(face("L9", dur(9), FP[9]))
segs.append(split("L10", dur(10), FP[10], "gfx/follow.mp4"))
base = cat("base", segs)

# ---------- overlays ----------
OV = []
scr = blank(); dsc = ImageDraw.Draw(scr)
for y in range(820): dsc.line((0, y, W, y), fill=(0, 0, 0, int(185 * (1 - y / 820) ** 1.2)))
scr.save("ov/scrim.png")
for k in range(10):
    if k != 5: OV.append(("ov/scrim.png", S(k), E(k)))
OV.append((hook(["₹42 lakh diye.", "Flat mein pehle se", "[koi aur]."], ACC, "ov/hook.png", y=200, size=104), 0, E(0)))
tag = blank(); dt = ImageDraw.Draw(tag); ft = F("Medium", 28); s = " ".join("SCAM ALERT") + "   #2"
dt.text((82, 118), s, font=ft, fill=(0, 0, 0, 160)); dt.text((80, 116), s, font=ft, fill=OFF + (255,)); tag.save("ov/tag.png")
OV.append(("ov/tag.png", 0, E(0)))
def label(txt, path):
    im = blank(); d = ImageDraw.Draw(im); f = F("Medium", 26); d.rectangle((80, 156, 98, 174), fill=A + (255,)); d.text((114, 150), " ".join(txt.upper()), font=f, fill=OFF + (235,)); im.save(path); return path
OV.append((label("Patna · 2012", "ov/l1.png"), S(1), E(1))); OV.append((label("Double sale", "ov/l2.png"), S(2), E(2)))
OV.append((label("Consumer commission · 2024", "ov/l3.png"), S(3), E(3))); OV.append((label("High Court · 2026", "ov/l4.png"), S(4), E(4)))
e1 = S(6) + h6; e3 = S(7) + t3; e4 = S(7) + t4
OV.append((label("14 saal ka case", "ov/l6.png"), S(6), e1))
for i, lab, x, y in ((1, "EC", e1, E(6)), (2, "RERA list", S(7), e3), (3, "10% rule", e3, e4), (4, "Site visit", e4, E(7))): OV.append((eyebrow(i, 4, lab, ACC, f"ov/eb{i}.png"), x, y))
pl = blank(); ImageDraw.Draw(pl).rounded_rectangle((640, 1218, 1052, 1494), 18, fill=(17, 19, 21, 190)); pl.save("ov/plate.png"); OV.append(("ov/plate.png", e1, E(7)))
bd = blank(); dbd = ImageDraw.Draw(bd)
for y in range(660, 1000): dbd.line((0, y, W, y), fill=(0, 0, 0, int(150 * math.sin(math.pi * (y - 660) / 340))))
bd.save("ov/band.png"); OV.append(("ov/band.png", S(8), E(8)))
TR = ["EC", "Booked units", "10% rule", "Khud dekho"]
for i, (x, y) in enumerate(((e1, E(6)), (S(7), e3), (e3, e4), (e4, E(7)))): OV.append((tracker(TR, i, set(range(i)), ACC, f"ov/tr{i}.png", title="Checklist"), x, y))
kc = blank(); dk = ImageDraw.Draw(kc); f1 = F("Medium", 30); f2 = F("Black", 150)
dk.text((80, 250), " ".join("COMMENT"), font=f1, fill=OFF + (255,))
bb = dk.textbbox((94, 310), "TITLE", font=f2); dk.rectangle((bb[0] - 16, bb[1] - 16, bb[2] + 16, bb[3] + 18), fill=A + (255,)); dk.text((94, 310), "TITLE", font=f2, fill=INK + (255,))
dk.text((82, 522), "Checklist DM mein", font=F("Light", 48), fill=(0, 0, 0, 150)); dk.text((80, 520), "Checklist DM mein", font=F("Light", 48), fill=OFF + (255,))
kc.save("ov/kit.png"); OV.append(("ov/kit.png", S(9) + 0.2, E(9)))
sl = blank(); ds = ImageDraw.Draw(sl); fs = F("Regular", 22)
for j, txt in enumerate(["Source: Patna High Court, 26 Nov 2026 (LiveLaw copy, Law Chakra); RERA Act 2016 s.11, s.13", "Representative footage (Pixabay) and illustration"]):
    x = (W - ds.textlength(txt, font=fs)) / 2; ds.text((x + 1, 1772 + j * 32), txt, font=fs, fill=(0, 0, 0, 180)); ds.text((x, 1770 + j * 32), txt, font=fs, fill=OFF + (220,))
sl.save("ov/src.png"); OV.append(("ov/src.png", S(1), E(2))); OV.append(("ov/src.png", S(4), E(4))); OV.append(("ov/src.png", S(6), E(7)))
KEY = {"registry", "possession", "2011", "khaarij", "unfair", "sauda", "wapas", "9", "pehle", "encumbrance", "registered", "booked", "10", "kaun", "dost", "emi", "khatam", "chaudah"}
for k, lay, s0, e0 in LINES:
    if k in (0, 9, 10): continue
    ws = [w for w in WORDS if s0 - 0.01 <= w[1] < e0]
    OV += captions(ws, KEY, ACC, band="split" if lay == "SPLIT" else "top", out_dir=f"ov/c{k:02d}", size=70, t_end=e0)

overlay_all(base, OV, "video.mp4")

# ---------- audio: voice, 96 BPM bed, whoosh on cuts into visuals, tick when the tracker lights ----------
tick, whoosh = sfx("sfx")
wh = [S(1) - .12, S(2) - .12, S(4) - .12, S(6) - .12, e1 - .12, S(7) - .12, e3 - .12, e4 - .12, S(10) - .12]; tk = [e1 + .1, S(7) + .1, e3 + .1, e4 + .1, S(9) + .3]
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
