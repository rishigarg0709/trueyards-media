"""Billion Dollar Property #2 (17 Dec 2026 evening, D128 format D, Hinglish, explainer world, teal, avatar D139).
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
GG = f"{MD}/2026-12-17-evening-1-4k.jpg"
segs = []
# 0 SPLIT hook over bright Gurugram towers
segs.append(split("L0", dur(0), FP.get(0, 0), still("top0", dur(0) + 1, GG, 1.0, 1.08, w=W, h=TOPH),
                  lambda: still("L0", dur(0), GG, 1.0, 1.1)))
def trim(name, src, d, ss=0):
    n = round(d * FPS)
    run(f"ffmpeg -y -loglevel error -ss {ss} -i {src} -an -vf \"fps={FPS},tpad=stop_mode=clone:stop_duration=20,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"
# 1 golf aerial then route map
h1 = round(dur(1) * 0.45, 3)
segs.append(cat("L1", [clip("b1a", h1, f"{SV}/ty1217-e-golf-3.mp4", ss=2.0), trim("b1b", "gfx/route.mp4", round(dur(1) - h1, 3), ss=0.3)]))
# 2 FACE 190 crore (faceless: lounge photo)
segs.append(face("L2", dur(2), FP.get(2, 0), lambda: still("L2", dur(2), f"{ST}/2026-12-17-lounge.jpg", 1.05, 1.15, dark=0.1)))
# 3 bare shell floor + size and rate panel
segs.append(withseq("L3", still("b3", dur(3), f"{MD}/2026-12-17-evening-2.png", 1.0, 1.12, dark=0.25), "gfx/rate", 0.1))
# 4+5 bars chart over skyline footage
d45 = round(dur(4) + dur(5), 3)
b45 = cat("b45", [still("b4", round(dur(4) * 0.4, 3), f"{MD}/2026-12-17-evening-2.png", 1.15, 1.25, focus=(0.8, 0.4)),
                  clip("b5", round(d45 - round(dur(4) * 0.4, 3), 3), f"{SV}/ty1217-e-skyline-1.mp4", ss=1.0, dark=0.35)])
segs.append(withseq("L45", b45, "gfx/bars", round(dur(4) * 0.4, 3)))
# 6 itna kyun: hotel atrium
segs.append(clip("L6", dur(6), f"{SV}/ty1217-e-interior-1.mp4", ss=3.0, warm=True))
# 7 golf view
segs.append(cat("L7", [clip("b7a", round(dur(7) * 0.55, 3), f"{SV}/ty1217-e-golf-2.mp4", ss=1.0),
                       clip("b7b", round(dur(7) - round(dur(7) * 0.55, 3), 3), f"{SV}/ty1217-e-golf-3.mp4", ss=6.0)]))
# 8 services: lounge photo then atrium
segs.append(cat("L8", [still("b8a", round(dur(8) * 0.55, 3), f"{ST}/2026-12-17-lounge.jpg", 1.0, 1.1),
                       clip("b8b", round(dur(8) - round(dur(8) * 0.55, 3), 3), f"{SV}/ty1217-e-interior-1.mp4", ss=12.0, warm=True)]))
# 9 deals cards over towers
segs.append(withseq("L9", still("b9", dur(9), f"{MD}/2026-12-17-evening-1.png", 1.1, 1.2, focus=(0.5, 0.2), dark=0.3), "gfx/deals", 0.0))
# 10 SPLIT send line over Gurugram
segs.append(split("L10", dur(10), FP.get(10, 0), clip("top10", dur(10) + 1, f"{SV}/ty1217-e-golf-3.mp4", ss=14.0, w=W, h=TOPH),
                  lambda: clip("L10", dur(10), f"{SV}/ty1217-e-golf-3.mp4", ss=14.0)))
# 11 FACE verdict (faceless: golf aerial darkened)
segs.append(face("L11", dur(11), FP.get(11, 0), lambda: clip("L11", dur(11), f"{SV}/ty1217-e-golf-3.mp4", ss=10.0, dark=0.3)))
# 12 SPLIT follow card
segs.append(split("L12", dur(12), FP.get(12, 0), "gfx/follow.mp4", lambda: trim("L12", "gfx/follow_full.mp4", dur(12))))
base = cat("base", segs)

OV = []
scr = blank(); dsc = ImageDraw.Draw(scr)
for y in range(820): dsc.line((0, y, W, y), fill=(0, 0, 0, int(175 * (1 - y / 820) ** 1.3)))
scr.save("ov/scrim.png")
for k in range(12): OV.append(("ov/scrim.png", S(k), E(k)))
OV.append((hook(["Is flat ki sirf", "stamp duty:", "[₹13 crore]."], ACC, "ov/hook.png", y=200, size=104), 0, E(0)))
tag = blank(); dt = ImageDraw.Draw(tag); ft = F("Medium", 28); s_ = " ".join("BILLION DOLLAR PROPERTY") + "   #2"
dt.text((82, 118), s_, font=ft, fill=(0, 0, 0, 160)); dt.text((80, 116), s_, font=ft, fill=A + (255,)); tag.save("ov/tag.png")
OV.append(("ov/tag.png", 0, E(1)))
for i, k, lab in ((1, 2, "The deal"), (2, 3, "Per sq ft"), (3, 4, "The twist"), (4, 6, "Kyun"), (5, 9, "Buyers")):
    OV.append((eyebrow(i, 5, lab, ACC, f"ov/eb{i}.png"), S(k), E(k) if k != 6 else E(8)))
TR = ["View", "Service", "Buyers"]
OV.append((tracker(TR, None, set(), ACC, "ov/tr6.png", title="Kyun"), S(6) + 0.8, E(6)))
OV.append((tracker(TR, 0, set(), ACC, "ov/tr7.png", title="Kyun"), S(7), E(7)))
OV.append((tracker(TR, 1, {0}, ACC, "ov/tr8.png", title="Kyun"), S(8), E(8)))
sl = blank(); ds = ImageDraw.Draw(sl); fs = F("Regular", 22)
for j, txt in enumerate(["Sources: Business Standard, The Tribune (Dec 2024); GeoSquare, Realty Today (Nov 2025)", "Reported registration data. Representative footage (Pixabay, Unsplash) and illustration"]):
    x = (W - ds.textlength(txt, font=fs)) / 2; ds.text((x + 1, 1772 + j * 32), txt, font=fs, fill=(0, 0, 0, 180)); ds.text((x, 1770 + j * 32), txt, font=fs, fill=OFF + (220,))
sl.save("ov/src.png"); OV.append(("ov/src.png", S(2), E(9)))
DISP = {"terah": "13", "nabbe": "190", "solah": "16,290", "atharah": "₹1.18", "baais": "₹22,500", "sattar": "270"}
KEY = {"stamp", "190", "register", "1.18", "twist", "22,500", "paanch", "kyun?", "view,", "services,", "100", "270", "dost", "worth", "pagalpan?", "follow"}
def fix(ws):
    out = []; skip = 0
    for i, w in enumerate(ws):
        t = w[0]; low = t.lower().strip(",.:?")
        if skip: skip -= 1; out[-1][2] = w[2]; continue
        if low == "terah": out.append(["₹13", w[1], w[2]]); continue
        if low == "ek" and i + 2 < len(ws) and ws[i + 1][0] == "sau" and ws[i + 2][0].startswith("nabbe"): out.append(["₹190", w[1], ws[i + 2][2]]); skip = 2; continue
        if low == "solah": out.append(["16,290", w[1], w[2]]); skip = 4; continue
        if low == "ek" and i + 3 < len(ws) and ws[i + 1][0] == "lakh" and ws[i + 2][0] == "atharah": out.append(["₹1.18", w[1], w[2]]); out.append(["lakh", ws[i + 1][1], ws[i + 3][2]]); skip = 3; continue
        if low == "saadhe": out.append(["₹22,500", w[1], ws[i + 2][2]]); skip = 2; continue
        if low == "sau" and i + 1 < len(ws) and ws[i + 1][0] == "crore" and (i == 0 or ws[i - 1][0] != "do"): out.append(["₹100", w[1], w[2]]); continue
        if low == "do" and i + 2 < len(ws) and ws[i + 1][0] == "sau" and ws[i + 2][0] == "sattar": out.append(["₹270", w[1], ws[i + 2][2]]); skip = 2; continue
        out.append(list(w))
    for o in out:
        if o[0] in ("₹13", "₹190", "₹1.18", "₹22,500", "₹100", "₹270"): pass
    return out
KEY |= {"₹13", "₹190", "₹1.18", "₹22,500", "₹100", "₹270", "16,290"}
for k, lay, s0, e0 in LINES:
    if k in (0, 12): continue
    ws = fix([w for w in WORDS if s0 - 0.01 <= w[1] < e0])
    band = "top"
    if lay == "SPLIT" and not FACELESS: band = "split"
    OV += captions(ws, KEY, ACC, band=band, out_dir=f"ov/c{k:02d}", size=70, t_end=e0)
OV.append(("gfx/verdict", S(11), E(11))) if False else None
overlay_all(base, OV, "video0.mp4")
run(f"ffmpeg -y -loglevel error -i video0.mp4 -framerate {FPS} -itsoffset {S(11)} -i gfx/verdict/%04d.png -filter_complex \"[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]\" -map [v] {ENC} video.mp4")

tick, whoosh = sfx("sfx")
wh = [S(k) - 0.12 for k in (1, 3, 4, 6, 7, 9, 12)]; tk = [S(3) + 2.3, S(4) + 2.8, S(7) + 0.1, S(8) + 0.1, S(9) + 0.2, S(9) + 2.8]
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
