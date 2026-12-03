import json,sys
def words(f,sp=1.0):
    d=json.load(open(f)); out=[]; cur=''
    for c,a,b in zip(d['characters'],d['character_start_times_seconds'],d['character_end_times_seconds']):
        if c.isspace():
            if cur: out.append([cur,round(st/sp,3),round(last/sp,3)]); cur=''
        else:
            if not cur: st=a
            cur+=c; last=b
    if cur: out.append([cur,round(st/sp,3),round(last/sp,3)])
    return out
if __name__=="__main__":
    for k in (1,2):
        w=words(f"../../library/media/2026-12-02-morning-rishi-{k}.align.json")
        gaps=[round(w[i+1][1]-w[i][2],2) for i in range(len(w)-1)]
        print(k,len(w),w[-1][2],"gaps>0.25:",sum(g>0.25 for g in gaps),"max",max(gaps), "long:",[ (w[i][0],g) for i,g in enumerate(gaps) if g>0.8])
