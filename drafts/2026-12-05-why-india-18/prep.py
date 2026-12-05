"""Why India Looks Like This #18: chosen take, optional tempo and extra sentence pauses, segments and face audio."""
import json, subprocess, os, sys
from words import words
TAKE = os.environ.get("TAKE", "1"); SP = float(os.environ.get("SP", "1.0")); EXTRA = float(os.environ.get("EXTRA", "0"))
SRC = f"../../library/media/2026-12-05-evening-vo-t{TAKE}.mp3"
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}", shell=True))
w0 = words(SRC.replace('.mp3', '.align.json'), SP)
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP} -ar 44100 -ac 1 src.wav")
ends = [i for i, x in enumerate(w0[:-1]) if x[0][-1] in ".?"] if EXTRA > 0 else []
cuts = [round((w0[i][2] + w0[i + 1][1]) / 2, 3) for i in ends]
sh(f"ffmpeg -y -loglevel error -f lavfi -t {max(EXTRA,0.01)} -i anullsrc=r=44100:cl=mono gap.wav")
pts = [0.0] + cuts + [None]; files = []
for k in range(len(pts) - 1):
    a, b = pts[k], pts[k + 1]
    sh(f"ffmpeg -y -loglevel error -i src.wav -ss {a} " + (f"-to {b} " if b else "") + f"-c:a pcm_s16le p{k:02d}.wav"); files.append(f"p{k:02d}.wav")
open("pcat.txt", "w").write("".join(f"file '{f}'\n" + ("file 'gap.wav'\n" if i < len(files) - 1 else "") for i, f in enumerate(files)))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i pcat.txt -af apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
w = []
for x in w0:
    s_ = EXTRA * sum(1 for c in cuts if c < x[1]); w.append([x[0], round(x[1] + s_, 3), round(x[2] + s_, 3)])
assert len(w) == 100, len(w)
json.dump(w, open("words.json", "w"))
T = dur("full_vo.mp3")
plan = [("A", "split", 0, 9), ("B", "visual", 9, 16), ("C", "visual", 16, 20), ("D", "face", 20, 24), ("E", "visual", 24, 32),
        ("F", "visual", 32, 41), ("G", "visual", 41, 49), ("H", "visual", 49, 54), ("I", "visual", 54, 59), ("J", "split", 59, 70),
        ("K", "face", 70, 79), ("L", "face", 79, 91), ("M", "split", 91, None)]
segs = []
for n, k, a, b in plan:
    s = 0.0 if a == 0 else round(w[a][1] - 0.08, 3); e = round(T, 3) if b is None else round(w[b][1] - 0.08, 3); segs.append([n, k, s, e])
json.dump(segs, open("segs.json", "w")); print(segs)
groups = []
for n, k, s_, e in segs:
    if k in ("split", "face"):
        if groups and abs(groups[-1][-1][2] - s_) < 1e-6: groups[-1].append((n, s_, e))
        else: groups.append([(n, s_, e)])
fp = []; off = 0.0; parts = []
for gi, g in enumerate(groups):
    s0, e1 = g[0][1], g[-1][2]
    sh(f"ffmpeg -y -loglevel error -i full_vo.mp3 -ss {s0} -to {e1} -ar 44100 -ac 1 fp_{gi}.wav"); d = dur(f"fp_{gi}.wav")
    for n, s_, e in g: fp.append([n, s_, e, round(off + (s_ - s0), 3)])
    parts.append(f"fp_{gi}.wav"); off += d + 0.6
sh("ffmpeg -y -loglevel error -f lavfi -t 0.6 -i anullsrc=r=44100:cl=mono sil.wav")
open("fcat.txt", "w").write("".join(f"file '{p}'\n" + ("file 'sil.wav'\n" if i < len(parts) - 1 else "") for i, p in enumerate(parts)))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i fcat.txt -b:a 192k face-audio.mp3")
json.dump(fp, open("face_plan.json", "w")); print(fp, "face audio", dur("face-audio.mp3"), "T", T)
