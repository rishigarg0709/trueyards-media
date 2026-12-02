import json,subprocess
from words import words
SP=1.06; SRC="../../library/media/2026-12-02-morning-rishi-2.mp3"
def sh(c): subprocess.run(c,shell=True,check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}",shell=True))
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP},apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
w=words(SRC.replace('.mp3','.align.json'),SP); json.dump(w,open("words.json","w"))
T=dur("full_vo.mp3")
cuts=[("A","split",0,16),("B","visual",16,31),("C","visual",31,43),("D","visual",43,59),("E","face",59,65),("F","visual",65,97),
      ("G","visual",97,119),("H","split",119,140),("I","face",140,150),("J","split",150,None)]
segs=[]
for n,k,a,b in cuts:
    s=0.0 if a==0 else round(w[a][1]-0.08,3); e=round(T,3) if b is None else round(w[b][1]-0.08,3); segs.append([n,k,s,e])
json.dump(segs,open("segs.json","w")); print(segs)
plan=[]; off=0.0; parts=[]
for n,k,s,e in segs:
    if k in("split","face"):
        sh(f"ffmpeg -y -loglevel error -i full_vo.mp3 -ss {s} -to {e} -ar 44100 -ac 1 fp_{n}.wav"); d=dur(f"fp_{n}.wav")
        plan.append([n,s,e,round(off,3)]); parts.append(f"fp_{n}.wav"); off+=d+0.6
sh("ffmpeg -y -loglevel error -f lavfi -t 0.6 -i anullsrc=r=44100:cl=mono sil.wav")
open("fcat.txt","w").write("".join(f"file '{p}'\nfile 'sil.wav'\n" for p in parts))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i fcat.txt -b:a 192k face-audio.mp3")
json.dump(plan,open("face_plan.json","w")); print(plan, "face audio", dur("face-audio.mp3"), "T",T)
