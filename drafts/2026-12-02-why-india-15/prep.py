import json,subprocess,sys
from words import words
SP=float(sys.argv[2]) if len(sys.argv)>2 else 1.05; TAKE=sys.argv[1] if len(sys.argv)>1 else "1"
SRC=f"../../library/media/2026-12-02-evening-rishi-{TAKE}.mp3"
def sh(c): subprocess.run(c,shell=True,check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}",shell=True))
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP},apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
w=words(SRC.replace('.mp3','.align.json'),SP); json.dump(w,open("words.json","w"))
T=dur("full_vo.mp3")
low=[x[0].lower().strip(".,?!") for x in w]
def find(seq,start=0):
    s=seq.lower().split()
    for i in range(start,len(low)):
        if low[i:i+len(s)]==s: return i
    raise SystemExit(f"not found: {seq}")
marks=[("A","split","almost every"),("B","visual","look closely"),("C","visual","the reason is"),("E","visual","build one floor"),
       ("F","face","so builders stop"),("G","visual","this year"),("H","split","and after fires"),("I","face","send this to"),("J","split","follow trueyards")]
idx=[]; p=0
for n,k,s in marks: p=find(s,p); idx.append((n,k,p))
segs=[]
for j,(n,k,a) in enumerate(idx):
    s=0.0 if a==0 else round(w[a][1]-0.08,3)
    e=round(T,3) if j+1==len(idx) else round(w[idx[j+1][2]][1]-0.08,3)
    segs.append([n,k,s,e])
json.dump(segs,open("segs.json","w")); print(segs)
# key times for graphics
S={x[0]:x for x in segs}
meta={"C":[S["C"][3]-S["C"][2], w[find("seventeen",idx[2][2])][1]-S["C"][2], w[find("without a fire",idx[2][2])][1]-S["C"][2]],
      "G":[S["G"][3]-S["G"][2]]}
json.dump(meta,open("gmeta.json","w")); print(meta)
plan=[]; off=0.0; parts=[]
for n,k,s,e in segs:
    if k in("split","face"):
        sh(f"ffmpeg -y -loglevel error -i full_vo.mp3 -ss {s} -to {e} -ar 44100 -ac 1 fp_{n}.wav"); d=dur(f"fp_{n}.wav")
        plan.append([n,s,e,round(off,3)]); parts.append(f"fp_{n}.wav"); off+=d+0.6
sh("ffmpeg -y -loglevel error -f lavfi -t 0.6 -i anullsrc=r=44100:cl=mono sil.wav")
open("fcat.txt","w").write("".join(f"file '{p}'\nfile 'sil.wav'\n" for p in parts))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i fcat.txt -b:a 192k face-audio.mp3")
json.dump(plan,open("face_plan.json","w")); print(plan, "face audio", dur("face-audio.mp3"), "T",T)
