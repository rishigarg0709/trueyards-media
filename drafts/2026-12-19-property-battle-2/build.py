"""Property Battle #2 (19 Dec 2026 morning, D128 format B, two voices, Hinglish, explainer world, yellow)."""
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
TOPH = H // 2 + BLEND; ANS = {int(k): v for k, v in json.load(open("ans.json")).items()}; ST = f"{R}/stock/2026-12-19-"
def half(name, d):   # frame 0: Gurgaon photo left, residential towers right
    n = round(d * FPS); hw = W // 2
    a = still(name + "a", d, ST + "gurgaon.jpg", 1.0, 1.08, focus=(0.28, 0.6), w=hw, h=TOPH); b = still(name + "b", d, "img/gen-mid.jpg", 1.0, 1.08, focus=(0.93, 0.5), w=hw, h=TOPH)
    run(f"ffmpeg -y -loglevel error -i {a} -i {b} -filter_complex \"[0:v]eq=brightness=0.02:contrast=1.08:saturation=1.15[a];[1:v]eq=brightness=0.03[b];[a][b]hstack,drawbox=x={hw - 3}:y=0:w=6:h={TOPH}:color=white:t=fill,format=yuv420p[v]\" -map [v] -frames:v {n} {ENC} seg/{name}.mp4"); return f"seg/{name}.mp4"
segs = [split("L0", dur(0), FP[0], half("top0", dur(0) + .5))]
segs.append(withseq("L1", still("b1", dur(1), ST + "gurgaon.jpg", 1.0, 1.1, focus=(0.3, 0.5), dark=0.06), "gfx/r1"))
segs.append(withseq("L2", still("b2", dur(2), ST + "highrise.jpg", 1.0, 1.1, focus=(0.35, 0.5), dark=0.06), "gfx/r2"))
segs.append(withseq("L3", clip("b3", dur(3), f"{SV}/ty1218b-lock-1.mp4", ss=0.2, dark=0.06, warm=True), "gfx/r3"))
segs.append(withseq("L4", still("b4", dur(4), ST + "cybercity.jpg", 1.25, 1.4, focus=(0.45, 0.25), dark=0.04), "gfx/r4"))
segs.append(withseq("L5", clip("b5", dur(5), f"{SV}/ty1219-m-metro-1.mp4", ss=1.0, dark=0.04), "gfx/r5"))
segs.append(withseq("L6", face("f6", dur(6), FP[6]), "gfx/score")); segs.append(withseq("L7", face("f7", dur(7), FP[7]), "gfx/debate"))
segs.append(split("L8", dur(8), FP[8], "gfx/follow.mp4"))
base = cat("base", segs)
OV = []
scr = blank(); dsc = ImageDraw.Draw(scr)
for y in range(820): dsc.line((0, y, W, y), fill=(0, 0, 0, int(175 * (1 - y / 820) ** 1.3)))
scr.save("ov/scrim.png")
for k in range(6): OV.append(("ov/scrim.png", S(k), E(k)))
OV.append((hook(["Gurgaon 24% mehenga.", "Phir bhi [Noida] jeeta."], ACC, "ov/hook.png", y=200, size=100), 0, E(0)))
tag = blank(); dt = ImageDraw.Draw(tag); ft = F("Medium", 28); s = " ".join("PROPERTY BATTLE") + "   #2"
dt.text((82, 118), s, font=ft, fill=(0, 0, 0, 160)); dt.text((80, 116), s, font=ft, fill=A + (255,)); tag.save("ov/tag.png"); OV.append(("ov/tag.png", 0, E(0)))
G = N = 0
def sc_panel(g, n, act, p):
    im = blank(); d = ImageDraw.Draw(im); f = F("Medium", 30); fb = F("Black", 44); x = 60
    d.rounded_rectangle((60, 1340, 1020, 1424), 20, fill=(17, 19, 21, 235)); d.text((92, 1365), " ".join("SCORE"), font=F("Medium", 24), fill=OFF + (170,))
    for x0, c, v, i in ((330, "GURGAON", g, 0), (690, "NOIDA", n, 1)):
        if act == i: d.rounded_rectangle((x0 - 24, 1348, x0 + 290, 1416), 14, fill=A + (255,))
        col = INK if act == i else OFF; d.text((x0, 1364), c, font=f, fill=col + (255,)); d.text((x0 + 226, 1354), str(v), font=fb, fill=col + (255,))
    im.save(p); return p
for k, lab, win in ((1, "Daam", 1), (2, "Badhat", 1), (3, "Rent yield", 0), (4, "Office demand", 0), (5, "Delhi metro", 1)):
    OV.append((eyebrow(k, 5, lab, ACC, f"ov/eb{k}.png"), S(k), E(k)))
    OV.append((sc_panel(G, N, None, f"ov/t{k}a.png"), S(k), ANS[k])); G += win == 0; N += win == 1
    OV.append((sc_panel(G, N, win, f"ov/t{k}b.png"), ANS[k], E(k)))
sl = blank(); ds = ImageDraw.Draw(sl); fs = F("Medium", 23); ds.rounded_rectangle((60, 1436, 1020, 1520), 16, fill=(17, 19, 21, 190))
for j, txt in enumerate(["Sources: ANAROCK Q2 2026; JLL Q2 2026; ThePrint 29 Nov 2026", "Representative footage (Unsplash, Pixabay) and illustration"]):
    x = (W - ds.textlength(txt, font=fs)) / 2; ds.text((x + 1, 1451 + j * 32), txt, font=fs, fill=(0, 0, 0, 200)); ds.text((x, 1449 + j * 32), txt, font=fs, fill=OFF + (230,))
sl.save("ov/src.png"); OV.append(("ov/src.png", S(1), E(5)))
SHOW = {"chaubees": "24", "pachees": "125"}
KEY = {"noida", "gurgaon", "sasta", "zyada", "rent", "office", "metro", "dost"}
for k in range(1, 8):
    for who in ("Q", "R"):
        ws = [[w[0], w[1], w[2]] for w in WORDS if S(k) - .01 <= w[1] < E(k) and w[3] == who]
        if not ws: continue
        te = ANS[k] if who == "Q" else E(k)
        cs = captions(ws, KEY, ACC, band="top", out_dir=f"ov/c{k}{who}", size=74 if k < 6 else 70, t_end=te)
        if k >= 6:   # face lines: under the score cards, above the hair
            for p, _, _ in cs: i = Image.open(p); o = blank(); o.paste(i, (0, 180)); o.save(p)
        OV += cs

overlay_all(base, OV, "video.mp4")

# ---------- audio: voice, 96 BPM bed, whoosh on cuts into visuals, tick when the tracker lights ----------
tick, whoosh = sfx("sfx")
wh = [S(k) - 0.12 for k in range(1, 7)] + [S(8) - 0.12]; tk = list(ANS.values()) + [S(6) + .7, S(6) + 1.3]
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
