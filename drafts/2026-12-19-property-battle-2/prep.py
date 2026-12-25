"""Property Battle #2: two voices (Rishi answers, Jessa asks) -> full_vo.mp3, lines.json, words.json, ans.json, face-audio.mp3, face_plan.json.
Usage: python3 prep.py <rishi take> <speed>"""
import json, subprocess, sys
from words import words
TAKE, SP = sys.argv[1], float(sys.argv[2])
M = "../../library/media/2026-12-26-morning-vo-"
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}", shell=True))
# phrase counts follow the job text (tokens, "..." dropped)
R = ["Gurgaon chaubees percent mehenga. Phir bhi Noida jeeta.", "Noida.", "Noida! Ek sau pachees percent.", "Gurgaon. Four point three percent.",
     "Gurgaon. Chhappan percent.", "Noida. Do line, Gurgaon ki ek.", "Score: Noida teen, Gurgaon do.", "Gurgaon waale dost ko bhejo. Aap kiski side ho?",
     "TrueYards ko follow karo, real estate ki aisi aur baatein ke liye."]
Q = ["Sasta kaun?", "2019 se daam kahan zyada badhe?", "Rent yield?", "Office demand?", "Delhi ki direct metro?"]
def cut(name, text, src, al, sp):
    sh(f"ffmpeg -y -loglevel error -i {src} -af atempo={sp} -ar 44100 -ac 1 {name}.wav")
    w = [x for x in words(al, sp) if x[0].strip(".") ]
    toks = [t for l in text for t in l.split()]; assert [x[0] for x in w] == toks, ([x[0] for x in w], toks)
    out, i = [], 0
    for k, l in enumerate(text):
        n = len(l.split()); ws = w[i:i + n]
        a = max(0, ws[0][1] - 0.06) if i == 0 else max(ws[0][1] - 0.06, (w[i - 1][2] + ws[0][1]) / 2)
        b = ws[-1][2] + 0.12 if i + n == len(w) else min(ws[-1][2] + 0.12, (ws[-1][2] + w[i + n][1]) / 2)
        sh(f"ffmpeg -y -loglevel error -i {name}.wav -ss {a} -to {b} -af afade=t=in:d=0.01 -c:a pcm_s16le {name}{k}.wav")
        out.append((f"{name}{k}.wav", [[x[0], x[1] - a, x[2] - a] for x in ws])); i += n
    return out
r = cut("r", R, f"{M}t{TAKE}.mp3", f"{M}t{TAKE}.align.json", SP); q = cut("q", Q, f"{M}q.mp3", f"{M}q.align.json", SP)
def sil(x): f = f"sil{int(x * 1000)}.wav"; sh(f"ffmpeg -y -loglevel error -f lavfi -t {x} -i anullsrc=r=44100:cl=mono {f}"); return f
seqs = [("SPLIT", [(r[0], .12)])] + [("VISUAL", [(q[i], .10), (r[i + 1], .28)]) for i in range(5)] + [("FACE", [(r[6], .15)]), ("FACE", [(r[7], .15)]), ("SPLIT", [(r[8], .7)])]
off, files, lines, W, ans = 0.0, [], [], [], {}
for k, (lay, parts) in enumerate(seqs):
    s = off
    for j, ((f, ws), gap) in enumerate(parts):
        if j == 1: ans[k] = round(off, 3)
        W += [[x[0], round(x[1] + off, 3), round(x[2] + off, 3), "Q" if f[0] == "q" else "R"] for x in ws]
        files += [f, sil(gap)]; off += dur(f) + gap
    lines.append([k, lay, round(s, 3), round(off, 3)])
open("pcat.txt", "w").write("".join(f"file '{f}'\n" for f in files))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i pcat.txt -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
for n, o in (("words", W), ("lines", lines), ("ans", ans)): json.dump(o, open(n + ".json", "w"))
g = [(0, 0), (6, 8)]; fp, parts, o = [], [], 0.0
for gi, (a, b) in enumerate(g):
    s0, e1 = lines[a][2], lines[b][3]; sh(f"ffmpeg -y -loglevel error -i full_vo.mp3 -ss {s0} -to {e1} -ar 44100 -ac 1 fp_{gi}.wav")
    for l in lines[a:b + 1]: fp.append([l[0], l[2], l[3], round(o + l[2] - s0, 3)])
    parts += [f"fp_{gi}.wav", sil(.6)]; o += dur(f"fp_{gi}.wav") + .6
open("fcat.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i fcat.txt -b:a 192k face-audio.mp3"); json.dump(fp, open("face_plan.json", "w"))
for l in lines: print(l)
print("total", dur("full_vo.mp3"), "face", dur("face-audio.mp3"), ans)
