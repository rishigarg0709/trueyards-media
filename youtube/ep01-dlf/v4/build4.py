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
         ("Glass towers", ("f", "dlf-v-timelapse", 5)), ("global companies", ("w", "dlf-w-cyber2", IN)),
         ("and some of", ("c", ["dlf-v-aerial-complex", "dlf-v-night", "dlf-v4-gurugram-3"])), ("India.", ("f", "dlf-v4-gurugram-3", 6)),
         ("Forty years ago", ("f", "dlf-px-farm-4", 1), {"kin": {"text": "FORTY YEARS AGO,|THIS WAS *FARMLAND*"}}),
         ("Small plots", ("f", "dlf-px-farm-5", 1)), ("Dry soil", ("f", "dlf-px-farmer-3", 1)), ("A two-lane", ("f", "dlf-v4-narrowroad-3", 2)),
         ("The man who turned", ("g", "quote", {"kicker": "KP Singh's memoir, 2011", "title": "Whatever the Odds", "quote": "It was difficult to imagine anyone ever wanting to invest in a house or flats in the midst of a wilderness so far away from the heart of Delhi.", "hl": "in the midst of a wilderness", "src": "KP Singh's memoir, excerpt in Business Standard", "hl_at": 2.6})),
         ("And here is", ("f", "dlf-px-farmer-1", 1)), ("He bought most", ("s", "dlf-i-deeds", IN, ILL)), ("without paying", ("s", "dlf-h-money-loop", RIGHT, ILL), {"kin": {"text": "BOUGHT NOW.|PAID *LATER*", "tag": ILL}}),
         ("Three thousand", ("g", "counter", {"to": 3500, "unit": "ACRES", "sub": "Land DLF gathered in Gurgaon, by its founder's account", "bar": .55, "bar_l": "ON CREDIT", "bar_r": "PAID", "bar_note": "MORE THAN HALF", "bar_at": 2.0, "eyebrow": "The bet", "src": "KP Singh in Business Standard, 22 Mar 2005"})),
         ("This is the story", ("s", "dlf-p-rapidmetro", IN, None)), ("company, banned", ("g", "map", {"state": "ban", "title": "BANNED FROM BUILDING IN DELHI", "eyebrow": "1957", "at": .2})), ("built a new city", ("f", "dlf-v-aerial-complex", 30)),
         ("And what it", ("f", "dlf-px-farm-2", 1)), ("who buys land", ("f", "dlf-v-timelapse", 18))],
 "s02": [("The year is", ("w", "dlf-w-delhi1945", IN), {"lower": ("1946", "Delhi")}), ("and a year from partition", ("s", "dlf-p-refugee-train", IN, None)),
         ("A civil servant", ("s", "dlf-h-plan1946", IN, ILL)), ("lakhs of refugees", ("s", "dlf-p-refugee-trains2", LEFT, None)), ("and they will need", ("w", "dlf-w-kotla", IN), {"lower": ("1947", "Refugee camp, Delhi")}),
         ("He starts a company", ("g", "fact", {"year": "1946", "kicker": "Delhi", "text": "Delhi Land and Finance is founded. D L F.", "src": "DLF Ltd, company history"})),
         ("Its first colony", ("s", "dlf-h-colony1949", OUT, ILL), {"lower": ("1949", "Krishna Nagar, East Delhi")}), ("is finished in", ("s", "dlf-h-colony1949", (1.12, 1.2, .62, .55, .55, .5), ILL)),
         ("Then come names", ("g", "map", {"state": "colonies", "title": "DLF'S FIRST COLONIES", "eyebrow": "1949 to about 1957", "src": "DLF company history", "step": .9})),
         ("More than twenty", ("f", "dlf-v4-delhiaerial-1", 1), {"lower": ("TODAY", "Delhi")}),
         ("Then, in 1957", ("w", "dlf-w-secretariat1955", IN), {"kin": {"text": "1957:|THE *RULES* CHANGE"}}), ("The Delhi Development Act", ("g", "map", {"state": "ban", "title": "1957: THE DOOR SHUTS", "eyebrow": "Delhi Development Act", "at": 1.6})),
         ("Private developers", ("s", "dlf-h-govfile1957", IN, ILL), {"kin": {"text": "PRIVATE BUILDERS:|*SHUT OUT*", "tag": ILL}}), ("Overnight", ("w", "dlf-w-olddelhi1954", IN), {"lower": ("1954", "Delhi")}), ("no Delhi left", ("w", "dlf-w-olddelhi1954b", RIGHT))],
 "s03": [("Enter Kushal", ("s", "dlf-i-beret", IN, ILL), {"lower": ("THE NEXT GENERATION", "Kushal Pal Singh")}), ("An army officer", ("s", "dlf-i-beret", LEFT, ILL)), ("and Raghvendra", ("s", "dlf-h-plan1946", OUT, ILL)),
         ("He leaves the army", ("s", "dlf-h-uniform1960", IN, ILL), {"lower": ("1960", "Into the family business")}),
         ("But the business", ("s", "dlf-h-battery1970", IN, ILL)), ("It is car batteries", ("s", "dlf-h-battery1970", (1.1, 1.2, .4, .45, .45, .5), ILL)), ("And it is not", ("s", "dlf-h-battery1970", OUT, ILL), {"kin": {"text": "AND IT IS *NOT* GOING WELL", "tag": ILL}}),
         ("By his own account", ("s", "dlf-h-unsigned1975", IN, ILL)), ("he came within", ("s", "dlf-h-unsigned1975", (1.12, 1.22, .45, .55, .5, .6), ILL), {"kin": {"text": "ONE SIGNATURE FROM|*SELLING IT ALL*", "tag": ILL}}),
         ("He did not sign", ("g", "quote", {"kicker": "Business Standard / PTI, 15 Nov 2011", "title": "He nearly sold it all", "quote": "It was January 1975. I picked up my pen to sign a share transfer form. I was about to sell all my shares in DLF.", "hl": "about to sell all my shares", "src": "KP Singh's memoir, via Business Standard", "hl_at": 1.6})),
         ("across the border", ("f", "dlf-px-farm-3", 1))],
 "s04": [("On the thirtieth", ("s", "dlf-h-gazette1975", IN, ILL), {"lower": ("30 JANUARY 1975", "Haryana")}),
         ("Haryana passes", ("g", "fact", {"year": "1975", "kicker": "Haryana", "text": "Haryana passes the Development and Regulation of Urban Areas Act.", "src": "Haryana Act No. 8 of 1975, PRS India", "type": 1.4})),
         ("Its stated aim", ("g", "quote", {"kicker": "Haryana Act No. 8 of 1975", "title": "The Haryana Urban Areas Act", "quote": "An Act to regulate the use of land in order to prevent ill-planned and haphazard urbanization in or around towns in the State of Haryana.", "hl": "prevent ill-planned and haphazard urbanization", "src": "Haryana Act No. 8 of 1975, PRS India", "hl_at": 1.4})),
         ("It lets private", ("g", "map", {"state": "haryana", "title": "1975: A WINDOW OPENS", "eyebrow": "Haryana Urban Areas Act"})),
         ("The window opens", ("s", "dlf-h-village1975", IN, ILL), {"lower": ("1975", "Gurgaon")}), ("Villages, small farms", ("f", "dlf-px-village-1", 1)), ("To build a city", ("f", "dlf-px-tractor-1", 1), {"kin": {"text": "THOUSANDS OF ACRES.|IN *ONE PIECE*"}}),
         ("And that land", ("f", "dlf-px-farmer-4", 1)), ("who do not trust", ("s", "dlf-h-village1975", OUT, ILL)), ("especially after", ("s", "dlf-h-filescorridor", IN, ILL)),
         ("So the cavalry", ("s", "dlf-i-beret", RIGHT, ILL)), ("He goes to the villages", ("s", "dlf-i-charpai", IN, ILL)), ("He sits with", ("s", "dlf-h-elders1975", IN, ILL)),
         ("And then he does", ("s", "dlf-h-money-loop", IN, ILL)), ("He pays one farmer", ("g", "loop", {})),
         ("In his words", ("g", "quote", {"kicker": "Business Standard, 22 Mar 2005", "title": "Building on a dream", "quote": "We bought 3,500 acres of land in Gurgaon, more than half of it on credit, without one litigation against DLF.", "hl": "more than half of it on credit", "src": "KP Singh in Business Standard", "hl_at": 2.2})),
         ("The farmers became", ("f", "dlf-px-farmer-1", 6), {"kin": {"text": "THE FARMERS BECAME|THE *BANK*"}}), ("Many of them", ("f", "dlf-px-wheat-2", 1)),
         ("But buying", ("s", "dlf-h-gazette1975", RIGHT, ILL)), ("Getting permission", ("s", "dlf-h-filescorridor", OUT, ILL), {"kin": {"text": "PERMISSION WOULD|TAKE *YEARS*", "tag": ILL}}), ("And it nearly", ("f", "dlf-px-wheat-3", 1))],
 "s05": [("In his memoir", ("s", "dlf-i-jeep", IN, ILL), {"lower": ("EARLY 1980s", "Near Gurgaon")}), ("A jeep breaks", ("s", "dlf-i-jeep", RIGHT, ILL)),
         ("Inside is", ("s", "dlf-i-jeep", (1.15, 1.25, .62, .5, .66, .48), ILL), {"kin": {"text": "A ROADSIDE MEETING", "kicker": "Early 1980s", "tag": ILL}}), ("Singh stops", ("s", "dlf-i-jeep", OUT, ILL)),
         ("They talk", ("g", "quote", {"kicker": "KP Singh's memoir, via Business Standard, 2012", "title": "The Gandhi connection", "quote": "I decided to be frank and upfront and told him all about the existing land laws and how the odds were stacked up against private developers.", "hl": "odds were stacked up against private developers", "src": "KP Singh's memoir, excerpt in Business Standard", "hl_at": 2.4})),
         ("Singh credits", ("s", "dlf-h-elders1975", OUT, ILL)), ("But he also", ("s", "dlf-h-filescorridor", IN, ILL)), ("that cost the company", ("s", "dlf-h-filescorridor", (1.15, 1.25, .5, .5, .5, .42), ILL), {"kin": {"text": "YEARS OF *DELAYS*", "tag": ILL}}),
         ("Building a private", ("f", "dlf-v-construction", 5))],
 "s06": [("By the early 1990s", ("s", "dlf-i-farmland", OUT, ILL), {"lower": ("EARLY 1990s", "Gurgaon")}), ("even offering", ("s", "dlf-h-bus1990s", IN, ILL)),
         ("But a city", ("f", "dlf-px-constr-3", 1)), ("It needs jobs", ("f", "dlf-v4-gurugram-5", 1), {"kin": {"text": "A CITY NEEDS *JOBS*"}}),
         ("In 1991", ("g", "fact", {"year": "1991", "kicker": "India", "text": "India opens up its economy.", "src": "Government of India, 1991 reforms", "type": .8})),
         ("And American companies", ("s", "dlf-i-office90s", IN, ILL)),
         ("In 1997", ("g", "quote", {"kicker": "Business Today", "title": "The world's back office", "quote": "GE Capital International Services formally started its operations in Gurgaon in 1997.", "hl": "started its operations in Gurgaon in 1997", "src": "Business Today", "hl_at": 1.6})),
         ("K P Singh has", ("s", "dlf-i-office90s", RIGHT, ILL)), ("he persuaded", ("w", "dlf-w-cybergreen2007", IN), {"lower": ("2007", "Gurgaon offices")}),
         ("One big name", ("f", "dlf-v-callcentre", 3), {"kin": {"text": "ONE BIG NAME|CHANGES *EVERYTHING*"}}), ("Other multinationals", ("f", "dlf-v-typing", 2)),
         ("D L F builds", ("s", "dlf-p-cybercity", IN, None), {"lower": ("DLF CYBER CITY", "Gurugram")}), ("and keeps many", ("s", "dlf-p-cyberhub", LEFT, None)),
         ("In 2003", ("s", "dlf-p-cybercity-view", IN, None), {"lower": ("2003", "DLF Cyber City opens")}), ("Gurgaon gets", ("f", "dlf-v-aerial-night", 18), {"kin": {"text": "THE *MILLENNIUM* CITY"}}),
         ("The city's population", ("f", "dlf-v4-gurugram-3", 1)), ("from about one", ("g", "chart", {}))],
 "s07": [("June 2007", ("s", "dlf-p-bse", IN, None), {"lower": ("JUNE 2007", "Mumbai")}), ("Its I P O raises", ("g", "counter", {"pre": "₹", "to": 9187, "unit": "CRORE", "sub": "Raised in DLF's IPO, India's largest at the time", "eyebrow": "June 2007", "src": "Business Standard; FinanceAsia, 16 Jun 2007"})),
         ("the biggest I P O", ("s", "dlf-p-bse", OUT, None)),
         ("The Singh family", ("g", "counter", {"to": 87, "unit": "%", "sub": "Share of DLF held by the Singh family after the IPO", "eyebrow": "June 2007", "src": "DLF IPO, June 2007", "count": 1.0})),
         ("Within weeks", ("s", "dlf-h-ipo2007", IN, ILL)),
         ("and K P Singh's", ("g", "counter", {"pre": "₹", "to": 1, "unit": "LAKH CRORE", "sub": "Value of KP Singh's stake, July 2007", "eyebrow": "One of India's richest", "src": "Business Standard, 23 Jul 2007", "count": .01})),
         ("One of the richest", ("f", "dlf-v-aerial-night", 25)), ("Built on land", ("s", "dlf-i-deeds", OUT, ILL), {"kin": {"text": "BUILT ON LAND BOUGHT|ON *CREDIT*", "tag": ILL}})],
 "s08": [("But a city built", ("f", "dlf-v-timelapse", 10)), ("Gurugram still", ("s", "dlf-h-drain", IN, ILL)),
         ("because its drains", ("f", "dlf-v-flooded", 3)), ("Roads, water", ("f", "dlf-v-monsoon", 6)), ("arrived after", ("f", "dlf-v-timelapse", 22), {"kin": {"text": "THE TOWERS CAME *FIRST*"}}),
         ("And success brought", ("s", "dlf-h-court", IN, ILL)),
         ("In 2014", ("g", "fact", {"year": "2014", "kicker": "Market regulator", "text": "SEBI bars DLF and top officials from markets for 3 years, alleging it hid information in its IPO.", "src": "SEBI order, Oct 2014", "type": 1.6})), ("alleging it hid", ("s", "dlf-h-court", RIGHT, ILL)),
         ("In 2015", ("g", "fact", {"year": "2015", "kicker": "Appeals tribunal", "text": "The tribunal sets the ban aside, 2 to 1. SEBI appeals to the Supreme Court.", "src": "Securities Appellate Tribunal, 13 Mar 2015", "type": 1.4})), ("SEBI appealed", ("s", "dlf-h-court", OUT, ILL))],
 "s09": [("So what does", ("f", "dlf-v-aerial-complex", 45)), ("Land prices are", ("f", "dlf-px-farm-4", 6), {"kin": {"text": "LAND PRICES ARE|NOT MADE BY *LAND*"}}), ("They are made by", ("f", "dlf-px-glass-1", 1)),
         ("Delhi's 1957", ("g", "map", {"state": "ban", "title": "1957: DELHI SHUTS THE DOOR", "eyebrow": "Rules", "at": .3})),
         ("Haryana's 1975", ("g", "map", {"state": "haryana", "title": "1975: HARYANA LETS THEM IN", "eyebrow": "Rules"})),
         ("And one company", ("s", "dlf-p-cybercity", RIGHT, None)), ("turned fields", ("f", "dlf-v-aerial-night", 28)),
         ("If you want", ("s", "dlf-h-nextcity", IN, ILL)), ("do not look", ("s", "dlf-h-brochures", IN, ILL), {"kin": {"text": "IGNORE THE *BROCHURES*", "tag": ILL}}), ("Look at which state", ("s", "dlf-h-nextcity", RIGHT, ILL)),
         ("and where the next", ("f", "dlf-px-constr-2", 2), {"kin": {"text": "WHERE ARE THE NEXT|*JOBS* GOING?"}}),
         ("Send this", ("f", "dlf-v4-gurugram-3", 10)), ("Follow TrueYards", ("g", "end", {}))],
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
            src = M(sp[1]) if sp[1].startswith(("dlf-i", "dlf-h", "dlf-th")) else PH(sp[1])
            mv = sp[2]
            still(out, src, d, *mv)
        elif k == "c":
            collage(out, [P(c) for c in sp[1]], d)
        elif k == "w":
            if not os.path.exists(PH(sp[1])): print("waiting for", sp[1]); continue
            z = sp[2]; still(out, PH(sp[1]), d, 1.0, 1.05, z[2], z[3], z[4], z[5], frame=True)
    if gj: p1.wait(); p2.wait()
    # overlays: Illustration tag and lower thirds
    ov = []
    for s in shots:
        tag = s["spec"][3] if s["kind"] == "s" and len(s["spec"]) > 3 else None
        low = s["extra"].get("lower"); kin = s["extra"].get("kin")
        if kin:
            p = dict(kin); p.setdefault("tag", tag)
            ov.append({"name": "ov_" + s["name"], "out": f"{SEG}/ov_{s['name']}.mov", "scene": "kinetic", "dur": s["dur"], "p": p, "alpha": True})
        elif tag or low:
            p = {"tag": tag} if not low else {"a": low[0], "b": low[1], "tag": tag}
            ov.append({"name": "ov_" + s["name"], "out": f"{SEG}/ov_{s['name']}.mov", "scene": "lower" if low else "tagonly", "dur": s["dur"], "p": p, "alpha": True})
    if any(not os.path.exists(f"{SEG}/{s['name']}.mp4") for s in shots if s["kind"] != "g"):
        if gj: p1.wait(); p2.wait()
        print("missing inputs; rerun later"); sys.exit(2)
    if ov:
        json.dump(ov, open(f"{V}/ovjobs.json", "w")); subprocess.run(["node", f"{V}/gshot.cjs", f"{V}/ovjobs.json"], check=True)
    final = []
    for s in shots:
        base = f"{SEG}/{s['name']}.mp4"; o = f"{SEG}/ov_{s['name']}.mov"
        if os.path.exists(o):
            outp = f"{SEG}/x_{s['name']}.mp4"; overlay(outp, base, o); final.append(outp)
        else: final.append(base)
    return final


STAB = {"dlf-px-wheat-3", "dlf-px-village-2", "dlf-px-village-5", "dlf-px-farm-1", "dlf-px-crane-3", "dlf-v4-gurugram-4", "dlf-v4-gurugram-5"}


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
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{V}/dlf_v4.tmp.mp4"])
    os.replace(f"{V}/dlf_v4.tmp.mp4", f"{V}/dlf_v4.mp4")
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
    open(f"{V}/dlf_v4.srt", "w").write("\n".join(srt))
    print("video", vd, "s")


if __name__ == "__main__":
    shots, audio, total = build_shots()
    print(len(shots), "shots, timeline", round(total, 1), "s; longest", max(s["dur"] for s in shots), "; shortest", min(s["dur"] for s in shots))
    if "--plan" in sys.argv:
        for s in shots: print(f"{s['name']:10s} {s['dur']:6.2f} {s['kind']} {s['spec'][1] if s['kind']!='g' else s['spec'][1]}")
        sys.exit()
    final = render(shots)
    assemble(final, audio, total)
