"""Property Battle #1: chosen take, sentence pieces with a small pause, segments, face audio, hit times.
Usage: python3 prep.py <take> <extra_pause> <speed>"""
import json, subprocess, sys
from words import words
TAKE = sys.argv[1]; EXTRA = float(sys.argv[2]); SP = float(sys.argv[3])
SRC = f"../../library/media/2026-12-15-morning-vo-t{TAKE}.mp3"
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}", shell=True))
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP} -ar 44100 -ac 1 src.wav")
w0 = words(SRC.replace('.mp3', '.align.json'), SP)
ends = [i for i, x in enumerate(w0[:-1]) if x[0][-1] in ".?" and not x[0].endswith("...")]
cuts = [round((w0[i][2] + w0[i + 1][1]) / 2, 3) for i in ends]
starts = [0] + [i + 1 for i in ends]
assert len(starts) == 23, f"expected 23 sentences, got {len(starts)}: {[w0[i][0] for i in starts]}"
sh(f"ffmpeg -y -loglevel error -f lavfi -t {EXTRA} -i anullsrc=r=44100:cl=mono gap.wav")
pts = [0.0] + cuts + [dur("src.wav")]
files, off, w = [], 0.0, []
for k in range(len(pts) - 1):
    a, b = pts[k], pts[k + 1]
    sh(f"ffmpeg -y -loglevel error -i src.wav -ss {a} -to {b} -c:a pcm_s16le p{k:02d}.wav"); files.append(f"p{k:02d}.wav")
    lo = starts[k]; hi = starts[k + 1] if k + 1 < len(starts) else len(w0)
    for x in w0[lo:hi]: w.append([x[0], round(x[1] - a + off, 3), round(x[2] - a + off, 3)])
    off += dur(f"p{k:02d}.wav") + (EXTRA if k < len(pts) - 2 else 0)
open("pcat.txt", "w").write("".join(f"file '{f}'\n" + ("file 'gap.wav'\n" if i < len(files) - 1 else "") for i, f in enumerate(files)))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i pcat.txt -af apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
json.dump(w, open("words.json", "w"))
T = dur("full_vo.mp3")
st = [i for i, x in enumerate(w) if i == 0 or (w[i - 1][0][-1] in ".?" and not w[i - 1][0].endswith("..."))]
assert len(st) == 23, len(st)
plan = [("A", "split", st[0], st[2]), ("B", "face", st[2], st[3]), ("C", "visual", st[3], st[7]), ("D", "visual", st[7], st[10]),
        ("E", "visual", st[10], st[13]), ("F", "split", st[13], st[16]), ("G", "visual", st[16], st[19]), ("H", "face", st[19], st[21]),
        ("I", "face", st[21], st[22]), ("J", "split", st[22], None)]
segs = []
for n, k, a, b in plan:
    s = 0.0 if a == 0 else round(w[a][1] - 0.08, 3); e = round(T, 3) if b is None else round(w[b][1] - 0.08, 3); segs.append([n, k, s, e])
json.dump(segs, open("segs.json", "w")); print(segs)
S = {s[0]: s for s in segs}
def find(word, a, b):
    return next(x[1] for x in w if a <= x[1] < b and x[0].lower().strip(".,?':").startswith(word))
def findn(word, a, b, n=0):
    return [x[1] for x in w if a <= x[1] < b and x[0].lower().strip(".,?':").startswith(word)][n]
def h(word, seg, n=0): return round(findn(word, S[seg][2], S[seg][3], n) - S[seg][2], 3)
def hl(word, seg): return round([x[1] for x in w if S[seg][2] <= x[1] < S[seg][3] and x[0].lower().strip(".,?':").startswith(word)][-1] - S[seg][2], 3)
hits = {"fifty": h("fifty", "C"), "flats": h("flats", "C"), "plot1": hl("plot", "C"), "nothing": h("nothing", "D"), "flat2": hl("flat", "D"),
        "ninety": h("ninety", "E"), "seventy": h("seventy", "E"), "flat3": hl("flat", "E"), "no": h("no", "F"), "flat4": hl("flat", "F"),
        "build": h("build", "G"), "plot5": hl("plot", "G"), "three": h("three", "H")}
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
