"""Before You Sign #6: chosen take, small extra pause after each sentence, segments by sentence, face audio, hit times.
Usage: python3 prep.py <take> <extra_pause> <speed>"""
import json, subprocess, sys
from words import words
TAKE = sys.argv[1]; EXTRA = float(sys.argv[2]); SP = float(sys.argv[3])
SRC = f"../../library/media/2026-12-07-morning-vo-t{TAKE}.mp3"
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}", shell=True))
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP} -ar 44100 -ac 1 src.wav")
w0 = words(SRC.replace('.mp3', '.align.json'), SP)
ends = [i for i, x in enumerate(w0[:-1]) if x[0][-1] in ".?"]
cuts = [round((w0[i][2] + w0[i + 1][1]) / 2, 3) for i in ends]
sh(f"ffmpeg -y -loglevel error -f lavfi -t {EXTRA} -i anullsrc=r=44100:cl=mono gap.wav")
pts = [0.0] + cuts + [None]; files = []
for k in range(len(pts) - 1):
    a, b = pts[k], pts[k + 1]
    sh(f"ffmpeg -y -loglevel error -i src.wav -ss {a} " + (f"-to {b} " if b else "") + f"-c:a pcm_s16le p{k:02d}.wav"); files.append(f"p{k:02d}.wav")
open("pcat.txt", "w").write("".join(f"file '{f}'\n" + ("file 'gap.wav'\n" if i < len(files) - 1 else "") for i, f in enumerate(files)))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i pcat.txt -af apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
w = []
for x in w0:
    s_ = EXTRA * sum(1 for c in cuts if c < x[1]); w.append([x[0], round(x[1] + s_, 3), round(x[2] + s_, 3)])
json.dump(w, open("words.json", "w"))
T = dur("full_vo.mp3")
# sentence starts
st = [0] + [i + 1 for i in ends]
print(len(st), "sentences:", [w[i][0] for i in st])
assert len(st) == 12, "expected 12 sentences"
i_and = next(i for i in range(st[1], st[2]) if w[i][0].lower() == "and")
plan = [("A", "split", st[0], st[1]), ("B", "visual", st[1], i_and), ("C", "visual", i_and, st[2]), ("D", "face", st[2], st[3]),
        ("E", "visual", st[3], st[5]), ("G", "split", st[5], st[6]), ("H", "visual", st[6], st[7]), ("J", "visual", st[7], st[8]),
        ("I", "face", st[8], st[10]), ("K", "face", st[10], st[11]), ("L", "split", st[11], None)]
segs = []
for n, k, a, b in plan:
    s = 0.0 if a == 0 else round(w[a][1] - 0.08, 3); e = round(T, 3) if b is None else round(w[b][1] - 0.08, 3); segs.append([n, k, s, e])
json.dump(segs, open("segs.json", "w")); print(segs)
S = {s[0]: s for s in segs}
def find(word, a, b):
    return next(x[1] for x in w if a <= x[1] < b and x[0].lower().strip(".,?") == word)
hits = {"seven": 0.3, "eleven": round(find("eleven", S["E"][2], S["E"][3]) - S["E"][2], 3),
        "twentyfive": round(find("twenty-five", S["E"][2], S["E"][3]) - S["E"][2], 3),
        "item2": round(find("whether", S["I"][2], S["I"][3]), 3)}
json.dump(hits, open("hits.json", "w")); print("hits", hits)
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
