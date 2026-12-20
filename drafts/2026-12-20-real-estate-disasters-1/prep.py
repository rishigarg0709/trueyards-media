"""Real Estate Disasters #1: take -> per-line pieces with a small gap, lines.json, words.json, face audio + face_plan.json.
Usage: python3 prep.py <take> <gap> <speed>"""
import json, subprocess, sys
from words import words
TAKE, GAP, SP = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
SRC = f"../../library/media/2026-12-20-evening-vo-t{TAKE}.mp3"
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}", shell=True))
L = [l.split("|", 1) for l in open("script.txt").read().strip().split("\n")]
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP} -ar 44100 -ac 1 src.wav")
w0 = words(SRC.replace(".mp3", ".align.json"), SP)
import re
toks = []  # (line, kept)
for li, (_, t) in enumerate(L):
    drop = False
    for tok in t.split():
        if tok.startswith("{{"): drop = True
        toks.append((li, not drop, tok.replace("{{", "").replace("}}", "")))
        if tok.endswith("}}"): drop = False
assert len(toks) == len(w0), (len(toks), len(w0))
keep_lines = [li for li in range(len(L)) if L[li][0] != "DROP"]
rng = {}
for li in keep_lines:
    idx = [i for i, (l, k, _) in enumerate(toks) if l == li and k]
    a, b = idx[0], idx[-1]
    s = w0[a][1] - 0.06 if a == 0 else max(w0[a][1] - 0.06, (w0[a - 1][2] + w0[a][1]) / 2)
    e = w0[b][2] + 0.1 if b == len(w0) - 1 else min(w0[b][2] + 0.1, (w0[b][2] + w0[b + 1][1]) / 2)
    rng[li] = (max(0, round(s, 3)), round(e, 3), idx)
L = [L[li] for li in keep_lines]
sh(f"ffmpeg -y -loglevel error -f lavfi -t {GAP} -i anullsrc=r=44100:cl=mono gap.wav")
files, off, w, lines = [], 0.0, [], []
for k, li in enumerate(keep_lines):
    a, b, idx = rng[li]
    sh(f"ffmpeg -y -loglevel error -i src.wav -ss {a} -to {b} -c:a pcm_s16le p{k:02d}.wav"); files.append(f"p{k:02d}.wav")
    for x in [w0[i] for i in idx]: w.append([x[0], round(x[1] - a + off, 3), round(x[2] - a + off, 3)])
    d = dur(f"p{k:02d}.wav"); lines.append([k, L[k][0], round(off, 3), round(off + d + (GAP if k < len(L) - 1 else 0.6), 3)])
    off += d + (GAP if k < len(L) - 1 else 0)
open("pcat.txt", "w").write("".join(f"file '{f}'\n" + ("file 'gap.wav'\n" if i < len(files) - 1 else "") for i, f in enumerate(files)))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i pcat.txt -af apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
json.dump(w, open("words.json", "w")); json.dump(lines, open("lines.json", "w"))
# face audio: SPLIT and FACE lines, joined runs of consecutive face lines, 0.6 s silence between groups
groups = []
for k, lay, s, e in lines:
    if lay in ("SPLIT", "FACE"):
        if groups and groups[-1][-1][0] == k - 1: groups[-1].append((k, s, e))
        else: groups.append([(k, s, e)])
fp, parts, off = [], [], 0.0
for gi, g in enumerate(groups):
    s0, e1 = g[0][1], g[-1][2]
    sh(f"ffmpeg -y -loglevel error -i full_vo.mp3 -ss {s0} -to {e1} -ar 44100 -ac 1 fp_{gi}.wav"); d = dur(f"fp_{gi}.wav")
    for k, s, e in g: fp.append([k, s, e, round(off + s - s0, 3)])
    parts.append(f"fp_{gi}.wav"); off += d + 0.6
sh("ffmpeg -y -loglevel error -f lavfi -t 0.6 -i anullsrc=r=44100:cl=mono sil.wav")
open("fcat.txt", "w").write("".join(f"file '{p}'\nfile 'sil.wav'\n" for p in parts))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i fcat.txt -b:a 192k face-audio.mp3")
json.dump(fp, open("face_plan.json", "w"))
for l in lines: print(l)
print("total", dur("full_vo.mp3"), "face audio", dur("face-audio.mp3"))
