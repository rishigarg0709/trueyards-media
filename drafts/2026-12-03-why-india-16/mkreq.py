import json,re
D="drafts/2026-12-03-why-india-16"; R=f"https://raw.githubusercontent.com/rishigarg0709/trueyards-media/main/{D}"
t=open(f"{D}/captions.md").read()
sec={m.group(1):m.group(2).strip() for m in re.finditer(r"^## (\w+)\n(.*?)(?=^## |\Z)",t,re.S|re.M)}
for k,v in sec.items():
    assert "AI" not in re.sub(r"[a-z]AI|AI[a-z]","",v) or k=="Plan", k
    assert "—" not in v
yt=sec["YouTube"].split("\n",2); li=sec["LinkedIn"].split("\n",1)
P="2026-12-03-evening"
meta={f"meta/requests/{P}-ig.json":{"op":"ig_reel","video_url":f"{R}/reel.mp4","cover_url":f"{R}/cover-ig.jpg","caption":sec["Instagram"],"share_to_feed":True},
      f"meta/requests/{P}-fb.json":{"op":"fb_reel","video_url":f"{R}/reel.mp4","description":sec["Facebook"]}}
soc={f"social/requests/{P}-yt.json":{"op":"yt_short","video_url":f"{R}/reel-yt.mp4","title":yt[0].strip(),"description":yt[2].strip(),"tags":["water tank","water supply","indian homes","why india looks like this","real estate"],"privacy":"public","thumb_url":f"{R}/cover-ig.jpg"},
     f"social/requests/{P}-threads.json":{"op":"threads_post","video_url":f"{R}/reel.mp4","text":sec["Threads"]},
     f"social/requests/{P}-x.json":{"op":"x_post","video_url":f"{R}/reel-x.mp4","text":sec["X"]},
     f"social/requests/{P}-li.json":{"op":"li_post","video_url":f"{R}/reel.mp4","title":li[0].replace("Title:","").strip(),"text":li[1].strip()}}
assert len(sec["Threads"])<500 and len(sec["X"])<270 and len(yt[0])<100, (len(sec["Threads"]),len(sec["X"]),len(yt[0]))
json.dump({**meta,**soc},open(f"{D}/publish_requests.json","w"),indent=1,ensure_ascii=False)
import sys
which=sys.argv[1] if len(sys.argv)>1 else ""
for k,v in ({"meta":meta,"social":soc}.get(which,{})).items(): json.dump(v,open(k,"w"),indent=1,ensure_ascii=False); print("wrote",k)
print(len(sec["Threads"]),len(sec["X"]),len(yt[0]))
