"""Swap in the new hook (Rishi 23:07, missing 30%) and the new voiced outro (23:11). Reads v1_* files.
Writes full_vo.mp3, words.json, segs.json, face_plan.json and new_face_audio.mp3 (hook + 0.6 s + outro, for one HeyGen render)."""
import json, subprocess, sys
SP=1.07; hk, ot = sys.argv[1], sys.argv[2]
B0=5.065; J0=50.355   # v1 times: start of segment B, start of segment J
def dur(f): return float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}",shell=True))
def sh(c): subprocess.run(c,shell=True,check=True)
def prep(src,dst): sh(f"ffmpeg -y -loglevel error -i {src} -af atempo={SP},silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse -ar 44100 -ac 1 {dst}")
prep(f"hook{hk}.mp3","hook_sp.wav"); prep(f"outro{ot}.mp3","outro_sp.wav")
H, O = dur("hook_sp.wav"), dur("outro_sp.wav"); GAP=0.18
sh(f"ffmpeg -y -loglevel error -f lavfi -t {GAP} -i anullsrc=r=44100:cl=mono gap.wav")
sh(f"ffmpeg -y -loglevel error -f lavfi -t 0.6 -i anullsrc=r=44100:cl=mono sil.wav")
sh(f"ffmpeg -y -loglevel error -i v1_full_vo.mp3 -ss {B0} -to {J0-0.05} -ar 44100 -ac 1 mid.wav")
M=dur("mid.wav")
open("cat.txt","w").write("file 'hook_sp.wav'\nfile 'gap.wav'\nfile 'mid.wav'\nfile 'gap.wav'\nfile 'outro_sp.wav'\nfile 'sil.wav'\n")
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i cat.txt -b:a 192k full_vo.mp3")
open("cat2.txt","w").write("file 'hook_sp.wav'\nfile 'sil.wav'\nfile 'outro_sp.wav'\nfile 'sil.wav'\n")
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i cat2.txt -b:a 192k new_face_audio.mp3")
delta = H+GAP-B0; jstart = H+GAP+M+GAP
def words_of(f, off):
    d=json.load(open(f)); out=[]; cur=''
    for c,a,b in zip(d['characters'],d['character_start_times_seconds'],d['character_end_times_seconds']):
        if c.isspace():
            if cur: out.append([cur,round(st/SP+off,3),round(last/SP+off,3)]); cur=''
        else:
            if not cur: st=a
            cur+=c; last=b
    if cur: out.append([cur,round(st/SP+off,3),round(last/SP+off,3)])
    # trim leading silence offset: shift so first word starts at off
    sh0=out[0][1]-off; return [[w,round(a-sh0,3),round(b-sh0,3)] for w,a,b in out]
hw=words_of(f"hook{hk}.align.json",0.0); ow=words_of(f"outro{ot}.align.json",jstart)
mid=[[w[0],round(w[1]+delta,3),round(w[2]+delta,3)] for w in json.load(open("v1_words.json")) if B0-0.02<=w[1]<J0-0.05]
json.dump(hw+mid+ow,open("words.json","w"))
T=dur("full_vo.mp3"); out=[]
for n,k,a,b in json.load(open("v1_segs.json")):
    if n=="A": out.append([n,k,0.0,round(H+GAP,3)])
    elif n=="J": out.append([n,k,round(jstart,3),round(T,3)])
    else: out.append([n,k,round(a+delta,3),round(b+delta,3)])
for o in out:
    if o[0]=="I": o[3]=round(jstart,3)
json.dump(out,open("segs.json","w"))
fp=[p for p in json.load(open("v1_face_plan.json")) if p[0] not in ("A","J")]
plan=[["A",0.0,round(H+GAP,3),0.0,"hook"]]+[[n,round(a+delta,3),round(b+delta,3),o] for n,a,b,o in fp]+[["J",round(jstart,3),round(T,3),0.0,"outro"]]
json.dump(plan,open("face_plan.json","w"))
print("hook",round(H,2),"outro",round(O,2),"total",round(T,2)); print(hw); print(ow); print(out)
