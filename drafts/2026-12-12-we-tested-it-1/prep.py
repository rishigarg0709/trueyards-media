"""We Tested It #1: chosen take, sentence pieces with a small pause, segments, face audio, hit times.
Usage: python3 prep.py <take> <extra_pause> <speed>"""
import json, subprocess, sys
from words import words
TAKE = sys.argv[1]; EXTRA = float(sys.argv[2]); SP = float(sys.argv[3])
SRC = f"../../library/media/2026-12-12-morning-vo-t{TAKE}.mp3"
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}", shell=True))
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP} -ar 44100 -ac 1 src.wav")
w0 = words(SRC.replace('.mp3', '.align.json'), SP)
ends = [i for i, x in enumerate(w0[:-1]) if x[0][-1] in ".?" and not x[0].endswith("...")]
cuts = [round((w0[i][2] + w0[i + 1][1]) / 2, 3) for i in ends]
starts = [0] + [i + 1 for i in ends]
assert len(starts) == 16, f"expected 16 sentences, got {len(starts)}: {[w0[i][0] for i in starts]}"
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
assert len(st) == 16, len(st)
# lines: 1 hook s0-1 (split) | 2 method s2 (visual) | 3 GST s3-5 (visual) | 4 stamp s6-8 (split) | 5 reg s9 (visual)
# 6 total s10 (face) | 7 woman s11-12 (visual) | 8 CC s13 (visual) | 9 send s14 (face) | 10 outro s15 (split)
plan = [("A", "split", st[0], st[2]), ("B", "visual", st[2], st[3]), ("C", "visual", st[3], st[6]), ("G", "split", st[6], st[9]),
        ("E", "visual", st[9], st[10]), ("F", "face", st[10], st[11]), ("H", "visual", st[11], st[13]), ("J", "visual", st[13], st[14]),
        ("I", "face", st[14], st[15]), ("L", "split", st[15], None)]
segs = []
for n, k, a, b in plan:
    s = 0.0 if a == 0 else round(w[a][1] - 0.08, 3); e = round(T, 3) if b is None else round(w[b][1] - 0.08, 3); segs.append([n, k, s, e])
json.dump(segs, open("segs.json", "w")); print(segs)
S = {s[0]: s for s in segs}
def find(word, a, b):
    return next(x[1] for x in w if a <= x[1] < b and x[0].lower().strip(".,?':").startswith(word))
hits = {"e84": round(find("eighty-four", S["A"][2], S["A"][3]) - S["A"][2], 3),
        "gst": round(find("three", S["C"][2], S["C"][3]) - S["C"][2], 3),
        "stamp": round(find("five", S["G"][2], S["G"][3]) - S["G"][2], 3),
        "reg": round(find("forty", S["E"][2], S["E"][3]) - S["E"][2], 3),
        "woman": round(find("one", S["H"][2], S["H"][3]) - S["H"][2], 3),
        "cc": round(find("no", S["J"][2], S["J"][3]) - S["J"][2], 3)}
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
