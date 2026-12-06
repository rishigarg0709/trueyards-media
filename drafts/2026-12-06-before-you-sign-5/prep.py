"""Before You Sign #5: take 2 at 1.0x with 0.25 s extra pause after each sentence (take ran 39.9 s), segments and face audio."""
import json, subprocess
from words import words
SRC = "../../library/media/2026-12-06-morning-vo-t2.mp3"; EXTRA = 0.25
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}", shell=True))
w0 = words(SRC.replace('.mp3', '.align.json'))
ends = [i for i, x in enumerate(w0[:-1]) if x[0][-1] in ".?"]
# cut points in the gap after each sentence end
cuts = [round((w0[i][2] + w0[i + 1][1]) / 2, 3) for i in ends]
sh(f"ffmpeg -y -loglevel error -i {SRC} -ar 44100 -ac 1 src.wav")
sh(f"ffmpeg -y -loglevel error -f lavfi -t {EXTRA} -i anullsrc=r=44100:cl=mono gap.wav")
pts = [0.0] + cuts + [None]; files = []
for k in range(len(pts) - 1):
    a, b = pts[k], pts[k + 1]
    sh(f"ffmpeg -y -loglevel error -i src.wav -ss {a} " + (f"-to {b} " if b else "") + f"-c:a pcm_s16le p{k:02d}.wav"); files.append(f"p{k:02d}.wav")
open("pcat.txt", "w").write("".join(f"file '{f}'\n" + ("file 'gap.wav'\n" if i < len(files) - 1 else "") for i, f in enumerate(files)))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i pcat.txt -af apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
w = []
for x in w0:
    sh_ = EXTRA * sum(1 for c in cuts if c < x[1]); w.append([x[0], round(x[1] + sh_, 3), round(x[2] + sh_, 3)])
json.dump(w, open("words.json", "w"))
T = dur("full_vo.mp3")
plan = [("A", "split", 0, 12), ("B", "visual", 12, 16), ("C", "visual", 16, 21), ("D", "face", 21, 33), ("E", "visual", 33, 43),
        ("F", "visual", 43, 53), ("G", "visual", 53, 73), ("L", "visual", 73, 81), ("H", "split", 81, 92), ("I", "face", 92, 101), ("J", "face", 101, 110), ("K", "split", 110, None)]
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
open("fcat.txt", "w").write("".join(f"file '{p}'\nfile 'sil.wav'\n" for p in parts))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i fcat.txt -b:a 192k face-audio.mp3")
json.dump(fp, open("face_plan.json", "w")); print(fp, "face audio", dur("face-audio.mp3"), "T", T)
