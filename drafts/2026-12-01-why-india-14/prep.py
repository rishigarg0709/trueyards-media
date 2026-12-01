"""Segment the evening voice take by script line. Usage: python3 prep.py <take> <speed>"""
import json, subprocess, sys
take, SP = sys.argv[1], float(sys.argv[2])
d=json.load(open(f"vo{take}.align.json"))
W=[];cur=''
for c,a,b in zip(d['characters'],d['character_start_times_seconds'],d['character_end_times_seconds']):
    if c.isspace():
        if cur: W.append([cur,st/SP,la/SP]); cur=''
    else:
        if not cur: st=a
        cur+=c; la=b
if cur: W.append([cur,st/SP,la/SP])
# script lines: first word marker and layout
LINES=[("A","split","Your"),("B","visual","Every"),("C","visual","But"),("D","face","The"),("E","visual","Not"),
       ("F","split","And"),("G","visual","It"),("H","split","So"),("I","face","Ten"),("J","face","Send"),("K","split","Follow")]
idx=[]; i=0
for n,k,first in LINES:
    while W[i][0]!=first and not W[i][0].startswith(first): i+=1
    idx.append(i); i+=1
subprocess.run(f"ffmpeg -y -loglevel error -i vo{take}.mp3 -af atempo={SP} -ar 44100 -b:a 192k full_vo.mp3",shell=True,check=True)
T=float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 full_vo.mp3",shell=True))
segs=[]
for j,(n,k,_) in enumerate(LINES):
    a=0.0 if j==0 else round((W[idx[j]-1][2]+W[idx[j]][1])/2,3)
    b=round(T,3) if j==len(LINES)-1 else round((W[idx[j+1]-1][2]+W[idx[j+1]][1])/2,3)
    segs.append([n,k,a,b])
json.dump(segs,open("segs.json","w")); json.dump([[w,round(a,3),round(b,3)] for w,a,b in W],open("words.json","w"))
# face audio: face and split lines joined by 0.6 s silence
parts=[s for s in segs if s[1] in ("face","split")]; off=0; plan=[]
subprocess.run("ffmpeg -y -loglevel error -f lavfi -t 0.6 -i anullsrc=r=44100:cl=mono sil.wav",shell=True,check=True)
lst=""
for q,(n,k,a,b) in enumerate(parts):
    subprocess.run(f"ffmpeg -y -loglevel error -i full_vo.mp3 -ss {a} -to {b} -ar 44100 -ac 1 fp{q}.wav",shell=True,check=True)
    dd=float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 fp{q}.wav",shell=True))
    plan.append([n,a,b,round(off,3)]); off+=dd+0.6; lst+=f"file 'fp{q}.wav'\nfile 'sil.wav'\n"
open("fa.txt","w").write(lst)
subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i fa.txt -b:a 192k face-audio.mp3",shell=True,check=True)
json.dump(plan,open("face_plan.json","w"))
print("total",round(T,2),"face",round(off,2)); print(segs)
