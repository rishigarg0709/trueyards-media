import json,subprocess
from words import words
SP=1.04; SRC="../../library/media/2026-12-03-morning-vo-t1.mp3"
def sh(c): subprocess.run(c,shell=True,check=True)
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}",shell=True))
sh(f"ffmpeg -y -loglevel error -i {SRC} -af atempo={SP},apad=pad_dur=0.6 -ar 44100 -ac 1 -b:a 192k full_vo.mp3")
w=words(SRC.replace('.mp3','.align.json'),SP); json.dump(w,open("words.json","w"))
T=dur("full_vo.mp3")
cuts=[("A","split",0,8),("B","visual",8,21),("C","visual",21,30),("D","face",30,41),("E","visual",41,52),("F","split",52,60),
      ("G","visual",60,69),("H","face",69,77),("H2","split",77,86),("I","visual",86,98),("J","face",98,110),("K","split",110,None)]
segs=[]
for n,k,a,b in cuts:
    s=0.0 if a==0 else round(w[a][1]-0.08,3); e=round(T,3) if b is None else round(w[b][1]-0.08,3); segs.append([n,k,s,e])
json.dump(segs,open("segs.json","w")); print(segs)
plan=[]; off=0.0; groups=[]
for n,k,s_,e in segs:
    if k in("split","face"):
        if groups and abs(groups[-1][-1][2]-s_)<1e-6: groups[-1].append((n,s_,e))
        else: groups.append([(n,s_,e)])
parts=[]
for gi,g in enumerate(groups):
    s0,e1=g[0][1],g[-1][2]
    sh(f"ffmpeg -y -loglevel error -i full_vo.mp3 -ss {s0} -to {e1} -ar 44100 -ac 1 fp_{gi}.wav"); d=dur(f"fp_{gi}.wav")
    for n,s_,e in g: plan.append([n,s_,e,round(off+(s_-s0),3)])
    parts.append(f"fp_{gi}.wav"); off+=d+0.6
sh("ffmpeg -y -loglevel error -f lavfi -t 0.6 -i anullsrc=r=44100:cl=mono sil.wav")
open("fcat.txt","w").write("".join(f"file '{p}'\nfile 'sil.wav'\n" for p in parts))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i fcat.txt -b:a 192k face-audio.mp3")
json.dump(plan,open("face_plan.json","w")); print(plan, "face audio", dur("face-audio.mp3"), "T",T)
