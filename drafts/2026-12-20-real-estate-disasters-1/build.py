"""Real Estate Disasters #1 (20 Dec 2026 evening, D128 format D, Hinglish, explainer world, red, avatar D139).
FACELESS=1 env builds the faceless fallback (face lines over visuals)."""
import os, sys, json, subprocess
sys.path.insert(0, "/home/claude/trueyards-media/reels/_explainer")
from explainer import *
from PIL import Image, ImageDraw
ACC = "red"; A = ACCENTS[ACC]; INK = INK_ON[ACC]
R = "/home/claude/trueyards-media/library"; SV = f"{R}/stockvideo"; MD = f"{R}/media"; ST = f"{R}/stock"
for d in ("seg", "ov"): os.makedirs(d, exist_ok=True)
LINES = json.load(open("lines.json")); WORDS = json.load(open("words.json"))
FP = {p[0]: p[3] for p in json.load(open("face_plan.json"))}
# dark pill behind small type so the red numbers read on busy footage
def pill(path, pad=20):
    im = Image.open(path); x0, y0, x1, y1 = im.getbbox(); bg = blank(); ImageDraw.Draw(bg).rounded_rectangle((x0 - pad, y0 - pad + 4, x1 + pad, y1 + pad - 4), 16, fill=(17, 19, 21, 205)); Image.alpha_composite(bg, im).save(path); return path
# spoken number words shown as figures
SHOW = {"chhiyalees": "46", "ek": "\u20b91", "paanch": "\u20b95", "gyarah": "\u20b911"}
for w in WORDS:
    c = w[0].lower().strip(".,?!:")
    if c in SHOW: w[0] = w[0].lower().replace(c, SHOW[c])
T = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 full_vo.mp3", shell=True))
FACELESS = os.environ.get("FACELESS") == "1"
FACE = "face.mp4"; FACE_Y = int(os.environ.get("FACE_Y", "470")); BLEND = 120
def dur(k): return round(LINES[k][3] - LINES[k][2], 3)
def S(k): return LINES[k][2]
def E(k): return LINES[k][3]

def clip(name, d, src, ss=0, dark=0.0, warm=False, w=W, h=H, fx=0.5):
    n = round(d * FPS); g = grade_warm if warm else grade_cool
    dk = f",eq=brightness={-dark}:saturation=0.8" if dark else ""
    run(f"ffmpeg -y -loglevel error -ss {ss} -i {src} -an -vf \"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}:(iw-ow)*{fx},fps={FPS},{g}{dk},{grain_filter(6)},tpad=stop_mode=clone:stop_duration=20,format=yuv420p\" -frames:v {n} {ENC} seg/{name}.mp4")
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
COIN = f"{MD}/2026-12-20-evening-1-4k.jpg"; DUO = f"{MD}/2026-12-20-evening-2-4k.jpg"; RUP = f"{ST}/2026-12-19-rupee.jpg"
TB = f"{ST}/2026-12-20-towers-bright.jpg"; TL = f"{ST}/2026-12-20-towers-blue.jpg"
segs = []
def part(k, f): return round(dur(k) * f, 3)
def rest(k, f): return round(dur(k) - part(k, f), 3)
def padfollow():
    run(f"ffmpeg -y -loglevel error -i gfx/follow.mp4 -vf \"scale=1080:1120,pad=1080:1920:0:200:color=0x111315,fps={FPS},tpad=stop_mode=clone:stop_duration=5,format=yuv420p\" -frames:v {round(dur(9) * FPS)} {ENC} seg/L9.mp4"); return "seg/L9.mp4"
# 0 SPLIT hook: giant coin before half-built towers
segs.append(split("L0", dur(0), FP.get(0, 0), still("top0", dur(0) + 1, COIN, 1.0, 1.1, focus=(0.5, 0.42), w=W, h=TOPH), lambda: still("L0", dur(0), COIN, 1.0, 1.1)))
# 1 FACE
segs.append(face("L1", dur(1), FP.get(1, 0), lambda: clip("L1", dur(1), f"{SV}/ty1220-e-unfinished-1.mp4", ss=1, warm=True)))
# 2 unfinished towers
segs.append(withseq("L2", cat("b2", [still("b2a", part(2, 0.4), TL, 1.0, 1.1, focus=(0.55, 0.4)), clip("b2b", rest(2, 0.4), f"{SV}/ty1220-e-unfinished-2.mp4", ss=1.5, warm=True)]), "gfx/booked"))
# 3 rupee coins, then towers
segs.append(withseq("L3", cat("b3", [clip("b3a", part(3, 0.42), f"{SV}/ty1218c-bricks-3.mp4", ss=1, warm=True, dark=0.05), still("b3b", rest(3, 0.42), RUP, 1.0, 1.12, focus=(0.95, 0.5), dark=0.15)]), "gfx/prices"))
# 4 gavel, then crane
segs.append(withseq("L4", cat("b4", [clip("b4a", part(4, 0.55), f"{SV}/ty1218b-gavel-1.mp4", ss=2, warm=True), clip("b4b", rest(4, 0.55), f"{SV}/ty1220-e-crane-1.mp4", ss=3, warm=True, fx=0.68)]), "gfx/cancel"))
# 5 finished and bare towers, then man on a bare roof
segs.append(withseq("L5", cat("b5", [still("b5a", part(5, 0.5), DUO, 1.0, 1.1), still("b5b", rest(5, 0.5), f"{ST}/2026-12-20-scaffold.jpg", 1.0, 1.1, focus=(0.6, 0.4))]), "gfx/handed"))
# 6 FACE check
segs.append(withseq("L6", face("L6b", dur(6), FP.get(6, 0), lambda: clip("L6b", dur(6), f"{SV}/ty1220-e-crane-1.mp4", ss=9, warm=True, fx=0.68)), "gfx/check"))
# 7 SPLIT send line over real unfinished towers
segs.append(split("L7", dur(7), FP.get(7, 0), still("top7", dur(7) + 1, TB, 1.0, 1.08, focus=(0.5, 0.35), w=W, h=TOPH), lambda: still("L7", dur(7), TB, 1.0, 1.1, focus=(0.45, 0.5))))
# 8 FACE question
segs.append(withseq("L8", face("L8b", dur(8), FP.get(8, 0), lambda: clip("L8b", dur(8), f"{SV}/ty1220-e-unfinished-2.mp4", ss=6, warm=True)), "gfx/vote"))
# 9 SPLIT follow card
segs.append(split("L9", dur(9), FP.get(9, 0), "gfx/follow.mp4", lambda: padfollow()))
base = cat("base", segs)

OV = []
scr = blank(); dsc = ImageDraw.Draw(scr)
for y in range(820): dsc.line((0, y, W, y), fill=(0, 0, 0, int(165 * (1 - y / 820) ** 1.3)))
scr.save("ov/scrim.png")
for k in (0, 2, 3, 4, 5, 7): OV.append(("ov/scrim.png", S(k), E(k)))
OV.append((hook(["Noida mein flat.", "Sirf [\u20b91]", "per sq ft."], ACC, "ov/hook.png", y=190, size=118), 0, E(0)))
tag = blank(); dt = ImageDraw.Draw(tag); ft = F("Medium", 28); s_ = " ".join("REAL ESTATE DISASTERS") + "   #1"
dt.text((82, 118), s_, font=ft, fill=(0, 0, 0, 200)); dt.text((80, 116), s_, font=ft, fill=OFF + (255,)); tag.save("ov/tag.png")
OV.append(("ov/tag.png", 0, E(0)))
for i, k, lab in ((1, 1, "Amrapali, Noida"), (2, 2, "Booking"), (3, 3, "Audit"), (4, 4, "Court"), (5, 5, "Aaj")):
    OV.append((pill(eyebrow(i, 5, lab, ACC, f"ov/eb{i}.png")), S(k), E(k)))
for k, act, done in ((2, 0, ()), (3, 1, (0,)), (4, 1, (0,)), (5, 2, (0, 1))):
    OV.append((pill(tracker(["Booking", "Court", "Wait"], act, done, ACC, f"ov/tr{k}.png", values=["2011", "2019", "2026"])), S(k), E(k)))
sl = blank(); ds = ImageDraw.Draw(sl); fs = F("Medium", 23)
for y in range(1640, H): ds.line((0, y, W, y), fill=(0, 0, 0, int(170 * (y - 1640) / 280)))
for j, txt in enumerate(["Representative footage. Criminal trials are pending.", "Sources: Supreme Court 2019; Deccan Herald 2019; PTI Dec 2026; The Statesman Oct 2026"]):
    x = (W - ds.textlength(txt, font=fs)) / 2; ds.text((x + 1, 1772 + j * 32), txt, font=fs, fill=(0, 0, 0, 180)); ds.text((x, 1770 + j * 32), txt, font=fs, fill=OFF + (220,))
sl.save("ov/src.png"); OV.append(("ov/src.png", 0, E(8)))
KEY = {"nahi", "amrapali", "46", "ruk", "auditors", "500", "\u20b91", "cancel", "nbcc", "24", "wait", "sabak", "quarterly", "dost", "sasta", "comment"}
for k, lay, s0, e0 in LINES:
    if k in (0, 9): continue
    ws = [w for w in WORDS if s0 - 0.01 <= w[1] < e0]
    band = "top"
    if lay == "SPLIT" and not FACELESS: band = "split"
    if lay == "FACE": band = "face"
    OV += captions(ws, KEY, ACC, band=band, out_dir=f"ov/c{k:02d}", size=70, t_end=e0)
overlay_all(base, OV, "video.mp4")

tick, whoosh = sfx("sfx")
def at(k, word, n=0):
    return [w[1] for w in WORDS if S(k) - 0.01 <= w[1] < E(k) and w[0].lower().strip(".,?!") == word][n]
wh = [S(k) - 0.12 for k in (2, 3, 4, 5, 7, 9)]; tk = [at(2, "46"), at(3, "500"), at(3, "\u20b91"), at(3, "\u20b95"), at(3, "\u20b911"), at(4, "cancel"), at(4, "nbcc"), at(5, "hazaaron"), at(6, "rera"), at(6, "project"), at(6, "quarterly"), S(8) + 0.9, S(8) + 1.25]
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
