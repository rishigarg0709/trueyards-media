"""DLF ep01 v3: real footage cut every 2 to 3 s, Gemini 3 Pro heroes with smooth sub-pixel moves,
Think School style 2D graphics (gfx.html), chapters over hero images (no black screens), no burned captions."""
import json, os, sys, subprocess
from lib import *

V = "/home/claude/dlf/v3"
FORCE = "--force" in sys.argv
def M(n): return f"{MEDIA}/{n}-4k.jpg" if os.path.exists(f"{MEDIA}/{n}-4k.jpg") else f"{MEDIA}/{n}.png"
def P(n): return f"{SV}/{n}.mp4"
def PH(n): return f"{ST}/{n}.jpg"
ILL = "Illustration"

# shot kinds: ("f", clip, ss)  footage | ("s", image, move, tag) still | ("g", scene, params) graphic | ("c", [clips]) collage
# move: (z0,z1,fx0,fy0,fx1,fy1)
IN, OUT, LEFT, RIGHT, UP = (1.0, 1.09, .5, .5, .5, .5), (1.1, 1.0, .5, .5, .5, .5), (1.06, 1.06, .56, .5, .44, .5), (1.06, 1.06, .44, .5, .56, .5), (1.07, 1.07, .5, .56, .5, .44)
PLAN = {
 "s01": [("This is Gurugram", ("f", "dlf-v-aerial-night", 10), {"lower": ("TODAY", "Gurugram, Haryana")}),
         ("Glass towers", ("f", "dlf-v-timelapse", 5)), ("global companies", ("f", "dlf-px-glass-1", 2)),
         ("and some of", ("c", ["dlf-v-aerial-complex", "dlf-v-night", "dlf-px-metro-1"])), ("India.", ("f", "dlf-px-highway-4", 1)),
         ("Forty years ago", ("s", "dlf-i-farmland", IN, ILL), {"lower": ("ABOUT 1985", "Gurgaon")}), ("farmland.", ("f", "dlf-px-farm-4", 1)),
         ("Small plots", ("f", "dlf-px-farm-5", 1)), ("Dry soil", ("f", "dlf-px-farmer-3", 1)), ("A two-lane", ("f", "dlf-px-village-1", 1)),
         ("The man who turned", ("g", "quote", {"kicker": "KP Singh's memoir, 2011", "title": "Whatever the Odds", "quote": "It was difficult to imagine anyone ever wanting to invest in a house or flats in the midst of a wilderness so far away from the heart of Delhi.", "hl": "in the midst of a wilderness", "src": "KP Singh's memoir, excerpt in Business Standard", "hl_at": 2.6})),
         ("And here is", ("f", "dlf-px-farmer-1", 1)), ("He bought most", ("s", "dlf-i-deeds", IN, ILL)), ("without paying", ("s", "dlf-h-money-loop", RIGHT, ILL)),
         ("Three thousand", ("g", "counter", {"to": 3500, "unit": "ACRES", "sub": "Land DLF gathered in Gurgaon, by its founder's account", "bar": .55, "bar_l": "ON CREDIT", "bar_r": "PAID", "bar_note": "MORE THAN HALF", "bar_at": 2.0, "eyebrow": "The bet", "src": "KP Singh in Business Standard, 22 Mar 2005"})),
         ("This is the story", ("f", "dlf-px-metro-2", 1)), ("company, banned", ("f", "dlf-px-delhi-1", 6)), ("built a new city", ("f", "dlf-px-constr-4", 1)),
         ("And what it", ("f", "dlf-v-aerial-complex", 30)), ("who buys land", ("f", "dlf-px-farm-2", 1))],
 "s02": [("The year is", ("s", "dlf-p-refugee-train", IN, None), {"lower": ("1946 TO 1947", "Partition")}), ("and a year from partition", ("s", "dlf-p-refugee-trains2", LEFT, None)), ("A civil servant", ("f", "dlf-px-dustroad-1", 2)),
         ("lakhs of refugees", ("s", "dlf-p-refugee-train", OUT, None)), ("and they will need", ("s", "dlf-h-colony1949", IN, ILL)),
         ("He starts a company", ("g", "fact", {"year": "1946", "kicker": "Delhi", "text": "Delhi Land and Finance is founded. D L F.", "src": "DLF Ltd, company history"})),
         ("Its first colony", ("s", "dlf-h-colony1949", OUT, ILL)), ("is finished in", ("f", "dlf-px-delhi-4", 1)), ("Then come names", ("g", "map", {"state": "colonies", "title": "DLF'S FIRST COLONIES", "eyebrow": "1949 to about 1957", "src": "DLF company history", "step": .9})),
         ("More than twenty", ("f", "dlf-px-delhi-aerial-1", 1)),
         ("Then, in 1957", ("s", "dlf-h-govfile1957", RIGHT, ILL)), ("The Delhi Development Act", ("g", "map", {"state": "ban", "title": "1957: THE DOOR SHUTS", "eyebrow": "Delhi Development Act", "at": 1.6})),
         ("Private developers", ("f", "dlf-px-delhi-1", 1)), ("Overnight", ("f", "dlf-px-delhi-3", 1)), ("no Delhi left", ("f", "dlf-px-delhi-traffic-3", 1))],
 "s03": [("Enter Kushal", ("s", "dlf-i-beret", IN, ILL)), ("An army officer", ("s", "dlf-i-beret", LEFT, ILL)), ("and Raghvendra", ("s", "dlf-i-beret", UP, ILL)), ("He leaves the army", ("f", "dlf-px-delhi-traffic-4", 1)),
         ("But the business", ("s", "dlf-h-colony1949", OUT, ILL)), ("It is car batteries", ("s", "dlf-h-battery1970", IN, ILL)), ("And it is not", ("s", "dlf-h-battery1970", UP, ILL)),
         ("By his own account", ("s", "dlf-h-unsigned1975", IN, ILL)), ("he came within", ("s", "dlf-h-unsigned1975", (1.12, 1.22, .45, .55, .5, .6), ILL)),
         ("He did not sign", ("g", "quote", {"kicker": "Business Standard / PTI, 15 Nov 2011", "title": "He nearly sold it all", "quote": "It was January 1975. I picked up my pen to sign a share transfer form. I was about to sell all my shares in DLF.", "hl": "about to sell all my shares", "src": "KP Singh's memoir, via Business Standard", "hl_at": 1.6})),
         ("across the border", ("f", "dlf-px-farm-3", 1))],
 "s04": [("On the thirtieth", ("s", "dlf-h-gazette1975", IN, ILL), {"lower": ("30 JANUARY 1975", "Haryana")}), ("Haryana passes", ("g", "fact", {"year": "1975", "kicker": "Haryana", "text": "Haryana passes the Development and Regulation of Urban Areas Act.", "src": "Haryana Act No. 8 of 1975, PRS India", "type": 1.4})),
         ("Its stated aim", ("g", "quote", {"kicker": "Haryana Act No. 8 of 1975", "title": "The Haryana Urban Areas Act", "quote": "An Act to regulate the use of land in order to prevent ill-planned and haphazard urbanization in or around towns in the State of Haryana.", "hl": "prevent ill-planned and haphazard urbanization", "src": "Haryana Act No. 8 of 1975, PRS India", "hl_at": 1.4})),
         ("It lets private", ("g", "map", {"state": "haryana", "title": "1975: A WINDOW OPENS", "eyebrow": "Haryana Urban Areas Act"})),
         ("The window opens", ("s", "dlf-h-village1975", IN, ILL)), ("Villages, small farms", ("f", "dlf-px-village-3", 1)), ("To build a city", ("f", "dlf-px-tractor-1", 1)),
         ("And that land", ("f", "dlf-px-farmer-4", 1)), ("who do not trust", ("f", "dlf-px-village-5", 1)), ("especially after", ("f", "dlf-px-village-4", 1)),
         ("So the cavalry", ("s", "dlf-i-beret", RIGHT, ILL)), ("He goes to the villages", ("s", "dlf-i-charpai", IN, ILL)), ("He sits with", ("f", "dlf-px-village-2", 1)),
         ("And then he does", ("s", "dlf-h-money-loop", IN, ILL)), ("He pays one farmer", ("g", "loop", {})),
         ("In his words", ("g", "quote", {"kicker": "Business Standard, 22 Mar 2005", "title": "Building on a dream", "quote": "We bought 3,500 acres of land in Gurgaon, more than half of it on credit, without one litigation against DLF.", "hl": "more than half of it on credit", "src": "KP Singh in Business Standard", "hl_at": 2.2})),
         ("The farmers became", ("f", "dlf-px-farm-1", 1)), ("Many of them", ("f", "dlf-px-wheat-2", 1)),
         ("But buying", ("s", "dlf-h-gazette1975", RIGHT, ILL)), ("Getting permission", ("f", "dlf-px-highway-3", 8)), ("And it nearly", ("f", "dlf-px-wheat-3", 1))],
 "s05": [("In his memoir", ("s", "dlf-i-jeep", IN, ILL), {"lower": ("EARLY 1980s", "Near Gurgaon")}), ("A jeep breaks", ("s", "dlf-i-jeep", RIGHT, ILL)),
         ("Inside is", ("f", "dlf-px-farm-3", 6)), ("Singh stops", ("s", "dlf-i-jeep", OUT, ILL)),
         ("They talk", ("g", "quote", {"kicker": "KP Singh's memoir, via Business Standard, 2012", "title": "The Gandhi connection", "quote": "I decided to be frank and upfront and told him all about the existing land laws and how the odds were stacked up against private developers.", "hl": "odds were stacked up against private developers", "src": "KP Singh's memoir, excerpt in Business Standard", "hl_at": 2.4})),
         ("Singh credits", ("f", "dlf-px-highway-1", 1)), ("But he also", ("f", "dlf-px-signing-2", 4)), ("that cost the company", ("f", "dlf-px-crane-3", 1)), ("Building a private", ("f", "dlf-v-construction", 5))],
 "s06": [("By the early 1990s", ("s", "dlf-i-farmland", OUT, ILL), {"lower": ("EARLY 1990s", "Gurgaon")}), ("even offering", ("s", "dlf-h-bus1990s", IN, ILL)), ("But a city", ("f", "dlf-px-constr-3", 1)), ("It needs jobs", ("f", "dlf-px-office-4", 1)),
         ("In 1991", ("g", "fact", {"year": "1991", "kicker": "India", "text": "India opens up its economy.", "src": "Government of India, 1991 reforms", "type": .8})),
         ("And American companies", ("s", "dlf-i-office90s", IN, ILL)),
         ("In 1997", ("g", "quote", {"kicker": "Business Today", "title": "The world's back office", "quote": "GE Capital International Services formally started its operations in Gurgaon in 1997.", "hl": "started its operations in Gurgaon in 1997", "src": "Business Today", "hl_at": 1.6})),
         ("K P Singh has", ("s", "dlf-i-office90s", RIGHT, ILL)), ("he persuaded", ("f", "dlf-v-graphs", 2)), ("One big name", ("f", "dlf-v-callcentre", 3)), ("Other multinationals", ("f", "dlf-v-typing", 2)),
         ("D L F builds", ("s", "dlf-p-cybercity", IN, None), {"lower": ("DLF CYBER CITY", "Gurugram")}), ("and keeps many", ("s", "dlf-p-cyberhub", LEFT, None)),
         ("In 2003", ("s", "dlf-p-cybercity-view", IN, None)), ("Gurgaon gets", ("f", "dlf-px-metro-3", 1)),
         ("The city's population", ("f", "dlf-px-delhi-traffic-2", 1)), ("from about one", ("g", "chart", {}))],
 "s07": [("June 2007", ("s", "dlf-p-bse", IN, None), {"lower": ("JUNE 2007", "Mumbai")}), ("Its I P O raises", ("g", "counter", {"pre": "₹", "to": 9187, "unit": "CRORE", "sub": "Raised in DLF's IPO, India's largest at the time", "eyebrow": "June 2007", "src": "Business Standard; FinanceAsia, 16 Jun 2007"})),
         ("the biggest I P O", ("s", "dlf-p-bse", OUT, None)), ("The Singh family", ("f", "dlf-px-stocks-1", 1)), ("Within weeks", ("s", "dlf-h-ipo2007", IN, ILL)),
         ("and K P Singh's", ("g", "counter", {"pre": "₹", "to": 1, "fmt": None, "unit": "LAKH CRORE", "sub": "Value of KP Singh's stake, July 2007", "eyebrow": "One of India's richest", "src": "Business Standard, 23 Jul 2007", "count": .01})),
         ("One of the richest", ("f", "dlf-v-aerial-night", 25)), ("Built on land", ("s", "dlf-i-deeds", OUT, ILL))],
 "s08": [("But a city built", ("f", "dlf-px-highway-3", 1)), ("Gurugram still", ("s", "dlf-h-drain", IN, ILL)),
         ("because its drains", ("f", "dlf-v-flooded", 3)), ("Roads, water", ("f", "dlf-px-monsoon-1", 1)), ("arrived after", ("f", "dlf-v-monsoon", 2)),
         ("And success brought", ("s", "dlf-h-court", IN, ILL)),
         ("In 2014", ("g", "fact", {"year": "2014", "kicker": "Market regulator", "text": "SEBI bars DLF and top officials from markets for 3 years, alleging it hid information in its IPO.", "src": "SEBI order, Oct 2014", "type": 1.6})), ("alleging it hid", ("s", "dlf-h-court", RIGHT, ILL)),
         ("In 2015", ("g", "fact", {"year": "2015", "kicker": "Appeals tribunal", "text": "The tribunal sets the ban aside, 2 to 1. SEBI appeals to the Supreme Court.", "src": "Securities Appellate Tribunal, 13 Mar 2015", "type": 1.4})), ("SEBI appealed", ("s", "dlf-h-court", OUT, ILL))],
 "s09": [("So what does", ("f", "dlf-v-aerial-complex", 45)), ("Land prices are", ("f", "dlf-px-farm-4", 6)), ("They are made by", ("f", "dlf-v-timelapse", 18)),
         ("Delhi's 1957", ("g", "map", {"state": "ban", "title": "1957: DELHI SHUTS THE DOOR", "eyebrow": "Rules", "at": .3})),
         ("Haryana's 1975", ("g", "map", {"state": "haryana", "title": "1975: HARYANA LETS THEM IN", "eyebrow": "Rules"})),
         ("And one company", ("f", "dlf-v-callcentre", 8)), ("turned fields", ("f", "dlf-v-aerial-night", 28)),
         ("If you want", ("s", "dlf-h-nextcity", IN, ILL)), ("do not look", ("f", "dlf-px-signing-2", 1)), ("Look at which state", ("s", "dlf-h-nextcity", RIGHT, ILL)), ("and where the next", ("f", "dlf-px-constr-2", 2)),
         ("Send this", ("f", "dlf-px-metro-4", 1)), ("Follow TrueYards", ("g", "end", {}))],
}
CHAP = {"s02": ("Chapter 1", "THE BAN", "dlf-h-govfile1957"), "s03": ("Chapter 2", "THE SOLDIER", "dlf-i-beret"), "s04": ("Chapter 3", "THE BET", "dlf-i-charpai"),
        "s05": ("Chapter 4", "THE JEEP", "dlf-i-jeep"), "s06": ("Chapter 5", "THE SPARK", "dlf-i-office90s"), "s07": ("Chapter 6", "THE JACKPOT", "dlf-h-ipo2007"),
        "s08": ("Chapter 7", "THE PRICE", "dlf-h-drain")}
ORDER = ["s01", "TITLE", "s02", "s03", "s04", "s05", "s06", "s07", "s08", "s09"]
SEGLEN = {s: dur_of(f"{MEDIA}/dlf-{s}.mp3") for s in PLAN}
CH_DUR, TITLE_DUR, END_TAIL = 2.6, 4.2, 5.0


def build_shots():
    shots, gjobs, ovjobs, tl, audio = [], [], [], 0.0, []
    def add(name, kind, dur, spec, extra=None):
        shots.append(dict(name=name, kind=kind, dur=dur, spec=spec, extra=extra or {}))
    for item in ORDER:
        if item == "TITLE":
            add("title", "g", TITLE_DUR, ("g", "chapter", {"img": M("dlf-th-a"), "kicker": "TrueYards presents", "title": "HOW DLF TURNED FARMLAND", "title2": "INTO GURUGRAM", "size": 132, "tag": ILL}))
            tl += TITLE_DUR; continue
        if item in CHAP:
            k, t, img = CHAP[item]
            add(f"ch_{item}", "g", CH_DUR, ("g", "chapter", {"img": M(img), "kicker": k, "title": t, "tag": ILL}))
            tl += CH_DUR
        ws = words(item); L = SEGLEN[item]; plan = PLAN[item]
        starts, after = [], 0.0
        for row in plan:
            t0 = 0.0 if not starts else cue(ws, row[0], after); starts.append(t0); after = t0 + .01
        audio.append((item, tl))
        for i, row in enumerate(plan):
            t0 = starts[i]; t1 = starts[i + 1] if i + 1 < len(plan) else L + (END_TAIL if item == "s09" else 0.35)
            add(f"{item}_{i:02d}", row[1][0], round(t1 - t0, 3), row[1], row[2] if len(row) > 2 else None)
        tl += L + (END_TAIL if item == "s09" else 0.35)
    return shots, audio, tl


def render(shots):
    gj = []
    for s in shots:
        out = f"{SEG}/{s['name']}.mp4"
        if FORCE and os.path.exists(out): os.remove(out)
        k, sp, d = s["kind"], s["spec"], s["dur"]
        if k == "g":
            p = dict(sp[2]); p["dur"] = d
            gj.append({"name": s["name"], "out": out, "scene": sp[1], "dur": d, "p": p})
    if gj:
        json.dump(gj, open(f"{V}/gjobs.json", "w"))
        half = (len(gj) + 1) // 2
        json.dump(gj[:half], open(f"{V}/gj1.json", "w")); json.dump(gj[half:], open(f"{V}/gj2.json", "w"))
        p1 = subprocess.Popen(["node", f"{V}/gshot.cjs", f"{V}/gj1.json"]); p2 = subprocess.Popen(["node", f"{V}/gshot.cjs", f"{V}/gj2.json"])
    for s in shots:
        out = f"{SEG}/{s['name']}.mp4"; k, sp, d = s["kind"], s["spec"], s["dur"]
        if k == "f":
            src = P(sp[1]); ln = dur_of(src); ss = min(sp[2], max(0, ln - d - .1))
            if ln < d + .05: ss = 0
            footage(out, src, ss, d, stab=sp[1] in STAB)
        elif k == "s":
            src = M(sp[1]) if sp[1].startswith("dlf-i") or sp[1].startswith("dlf-h") or sp[1].startswith("dlf-th") else PH(sp[1])
            mv = sp[2]
            still(out, src, d, *mv)
        elif k == "c":
            collage(out, [P(c) for c in sp[1]], d)
    if gj: p1.wait(); p2.wait()
    # overlays: Illustration tag and lower thirds
    ov = []
    for s in shots:
        tag = s["spec"][3] if s["kind"] == "s" and len(s["spec"]) > 3 else None
        low = s["extra"].get("lower")
        if tag or low:
            p = {"tag": tag} if not low else {"a": low[0], "b": low[1], "tag": tag}
            ov.append({"name": "ov_" + s["name"], "out": f"{SEG}/ov_{s['name']}.mov", "scene": "lower" if low else "tagonly", "dur": s["dur"], "p": p, "alpha": True})
    if ov:
        json.dump(ov, open(f"{V}/ovjobs.json", "w")); subprocess.run(["node", f"{V}/gshot.cjs", f"{V}/ovjobs.json"], check=True)
    final = []
    for s in shots:
        base = f"{SEG}/{s['name']}.mp4"; o = f"{SEG}/ov_{s['name']}.mov"
        if os.path.exists(o):
            outp = f"{SEG}/x_{s['name']}.mp4"; overlay(outp, base, o); final.append(outp)
        else: final.append(base)
    return final


STAB = {"dlf-px-wheat-3", "dlf-px-village-2", "dlf-px-village-5", "dlf-px-farm-1", "dlf-px-crane-3"}


def collage(out, clips, d):
    if done(out): return
    import PIL.Image as I, PIL.ImageDraw as D
    for w, n in [(540, "mt"), (740, "mw")]:
        mp = f"{SEG}/{n}.png"
        if not os.path.exists(mp):
            m = I.new("L", (w, 780), 0); D.Draw(m).rounded_rectangle([0, 0, w - 1, 779], radius=26, fill=255); m.save(mp)
    tmp = out.replace(".mp4", ".tmp.mp4")
    fc = (f"color=c=0x1c1c1e:s=1920x1080:r=30:d={d}[bg];[0:v]scale=-2:780,crop=540:780,{GRADE}[a0];[a0][3:v]alphamerge[a];[1:v]scale=-2:780,crop=740:780,{GRADE}[b0];[b0][4:v]alphamerge[b];"
          f"[2:v]scale=-2:780,crop=540:780,{GRADE}[c0];[c0][3:v]alphamerge[c];[bg][a]overlay=x=-560+590*min(1\\,t/0.45)^0.4:y=150:shortest=1[o1];[o1][b]overlay=x=590:y=1080-930*min(1\\,t/0.4)^0.4:shortest=1[o2];"
          f"[o2][c]overlay=x=1960-610*min(1\\,max(0\\,t-0.15)/0.45)^0.4:y=150:shortest=1,format=yuv420p[v]")
    run(["ffmpeg", "-v", "error", "-y", "-ss", "12", "-t", str(d), "-i", clips[0], "-ss", "3", "-t", str(d), "-i", clips[1], "-ss", "2", "-t", str(d), "-i", clips[2], "-i", f"{SEG}/mt.png", "-i", f"{SEG}/mw.png",
         "-filter_complex", fc, "-map", "[v]", "-frames:v", str(round(d * FPS)), "-an", *ENC, tmp])
    os.replace(tmp, out)


def assemble(final, audio, total):
    # frame-accurate: each file has round(d*30) frames; concat with copy
    open(f"{V}/list.txt", "w").write("".join(f"file '{f}'\n" for f in final))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{V}/list.txt", "-c", "copy", f"{V}/video.mp4"])
    vd = dur_of(f"{V}/video.mp4")
    ins, flt, labs = ["-i", f"{V}/video.mp4"], [], []
    for i, (s, t0) in enumerate(audio, 1):
        ins += ["-i", f"{MEDIA}/dlf-{s}.mp3"]; ms = int(t0 * 1000); flt.append(f"[{i}:a]adelay={ms}|{ms}[v{i}]"); labs.append(f"[v{i}]")
    n = len(audio); ins += ["-i", f"{MEDIA}/dlf-music-a.mp3", "-i", f"{MEDIA}/dlf-music-b.mp3"]
    flt.append(f"{''.join(labs)}amix=inputs={n}:normalize=0:duration=longest[vo]")
    flt.append(f"[{n+1}:a][{n+2}:a]concat=n=2:v=0:a=1,aloop=loop=-1:size=2e9,atrim=duration={vd},volume=0.13,afade=t=in:d=1.5,afade=t=out:st={vd-4}:d=4[mu]")
    flt.append(f"[vo]asplit[vo1][vo2];[mu][vo1]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=400[duck];[vo2][duck]amix=inputs=2:normalize=0:duration=first,atrim=duration={vd},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{V}/dlf_v3.tmp.mp4"])
    os.replace(f"{V}/dlf_v3.tmp.mp4", f"{V}/dlf_v3.mp4")
    # captions file for YouTube (not burned)
    srt, k = [], 1
    for s, t0 in audio:
        ws = words(s); line, ls = [], None
        for i, (t, w) in enumerate(ws):
            if ls is None: ls = t
            line.append(w)
            end = ws[i + 1][0] if i + 1 < len(ws) else SEGLEN[s]
            if len(" ".join(line)) > 38 or w.endswith((".", "?", "!")) or i + 1 == len(ws):
                f = lambda x: f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}"
                srt.append(f"{k}\n{f(t0+ls)} --> {f(t0+min(end, t+1.2))}\n{' '.join(line)}\n"); k += 1; line, ls = [], None
    open(f"{V}/dlf_v3.srt", "w").write("\n".join(srt))
    print("video", vd, "s")


if __name__ == "__main__":
    shots, audio, total = build_shots()
    print(len(shots), "shots, timeline", round(total, 1), "s; longest", max(s["dur"] for s in shots), "; shortest", min(s["dur"] for s in shots))
    if "--plan" in sys.argv:
        for s in shots: print(f"{s['name']:10s} {s['dur']:6.2f} {s['kind']} {s['spec'][1] if s['kind']!='g' else s['spec'][1]}")
        sys.exit()
    final = render(shots)
    assemble(final, audio, total)
