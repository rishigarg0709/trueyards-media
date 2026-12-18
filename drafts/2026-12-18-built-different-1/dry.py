# placeholder timing so stills and the build can be checked before the voice exists (2.9 words/s)
import json,subprocess
t=0;L=[];W=[];FP=[];fo=0
for k,l in enumerate(open("script.txt").read().strip().split("\n")):
    lay,s=l.split("|");ws=s.split();d=len(ws)/2.9
    for i,w in enumerate(ws):W.append([w,round(t+i/2.9,3),round(t+(i+.9)/2.9,3)])
    e=t+d+(.6 if k==9 else .12);L.append([k,lay,round(t,3),round(e,3)])
    if lay!="VISUAL":FP.append([k,round(t,3),round(e,3),round(fo,3)]);fo+=e-t+.6
    t=e
json.dump(L,open("lines.json","w"));json.dump(W,open("words.json","w"));json.dump(FP,open("face_plan.json","w"))
subprocess.run(f"ffmpeg -y -loglevel error -f lavfi -t {t} -i anullsrc=r=44100:cl=mono full_vo.mp3",shell=True)
print("total",round(t,1),"face",round(fo-.6*len(FP),1))
