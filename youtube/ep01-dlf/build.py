"""Build the DLF long-form video (1920x1080, 30 fps).
Timeline: voice segments with cue-timed shots, chapter cards between them, burned captions, music bed."""
import json, os, subprocess, sys, math
FPS = 30; W, H = 1920, 1080
M = "/home/claude/tym/library/media"; ST = "/home/claude/tym/library/stock"; SV = "/home/claude/tym/library/stockvideo"; G = "/home/claude/dlf/g"
OUT = "/home/claude/dlf/shots"; os.makedirs(OUT, exist_ok=True)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS)]

def img(n): return f"{M}/dlf-i-{n}-4k.jpg"
def ph(n): return f"{ST}/dlf-p-{n}.jpg"
def vid(n): return f"{SV}/dlf-v-{n}.mp4"
def g(n): return f"{G}/{n}.png"

# (cue text where the shot starts, kind, source, overlays, extra)
PLAN = {
 "s01": [("This is Gurugram", "video", vid("aerial-night"), [("lt_gurugram", 4)], {}),
         ("Forty years ago", "image", img("farmland"), [("lt_1980s", 4), ("lbl_illus", 0)], {}),
         ("The man who turned", "card", g("ev_wild"), [], {}),
         ("Three thousand", "card", g("k_3500"), [], {}),
         ("This is the story", "video", vid("timelapse"), [], {})],
 "s02": [("The year is 1946", "image", ph("refugee-trains2"), [("lt_1947", 4)], {"bw": 1}),
         ("lakhs of refugees", "image", ph("refugee-train"), [], {"bw": 1}),
         ("He starts a company", "card", g("k_1946"), [], {}),
         ("Its first colony", "seq", f"{G}/map_colonies", [], {}),
         ("Then, in 1957", "card", g("k_1957"), [], {}),
         ("The Delhi Development Act", "card", g("ev_1957"), [], {}),
         ("Overnight", "video", vid("delhi-traffic"), [("lbl_rep", 0)], {})],
 "s03": [("Enter Kushal", "image", img("beret"), [("lbl_illus", 0)], {}),
         ("But the business", "image", img("deeds"), [("lbl_illus", 0)], {}),
         ("By his own account", "card", g("ev_1975"), [], {}),
         ("And that same month", "seq", f"{G}/map_border", [], {})],
 "s04": [("On the thirtieth", "card", g("ev_act"), [], {}),
         ("It lets private companies", "card", g("k_licence"), [], {}),
         ("Delhi had closed", "card", g("k_door"), [], {}),
         ("The window opens", "video", vid("village"), [("lbl_rep", 0)], {}),
         ("And that land belongs", "image", img("farmland"), [("lbl_illus", 0)], {"zoom_out": 1}),
         ("So the cavalry officer", "image", img("charpai"), [("lbl_illus", 0)], {}),
         ("And then he does", "seq", f"{G}/loan_loop", [], {}),
         ("In his words", "card", g("ev_credit"), [], {}),
         ("The farmers became", "video", vid("tractor"), [("lbl_rep", 0)], {}),
         ("But buying the land", "image", img("deeds"), [("lbl_illus", 0)], {"zoom_out": 1})],
 "s05": [("In his memoir", "image", img("jeep"), [("lt_memoir", 5), ("lbl_illus", 0)], {}),
         ("They talk", "card", g("ev_rajiv"), [], {}),
         ("Singh credits", "video", vid("highway"), [("lbl_rep", 0)], {})],
 "s06": [("By the early 1990s", "video", vid("construction"), [("lbl_rep", 0)], {}),
         ("In 1991", "card", g("k_1991"), [], {}),
         ("In 1997", "card", g("ev_ge"), [], {}),
         ("K P Singh has long said", "image", img("office90s"), [("lbl_illus", 0)], {}),
         ("One big name", "video", vid("callcentre"), [("lbl_rep", 0)], {}),
         ("In 2003", "image", ph("cybercity-view"), [("lt_cyber", 4)], {}),
         ("The city's population", "seq", f"{G}/chart_pop", [], {})],
 "s07": [("June 2007", "image", ph("bse"), [], {}),
         ("Its I P O raises", "card", g("k_ipo"), [], {}),
         ("The Singh family", "video", vid("stocks"), [("lbl_rep", 0)], {}),
         ("Within weeks", "card", g("ev_rich"), [], {}),
         ("One of the richest", "image", ph("night"), [], {})],
 "s08": [("But a city built", "video", vid("monsoon"), [("lt_monsoon", 4), ("lbl_rep", 0)], {}),
         ("Roads, water", "video", vid("flooded"), [("lbl_rep", 0)], {}),
         ("And success brought", "card", g("ev_sebi"), [], {})],
 "s09": [("So what does", "image", ph("rapidmetro"), [], {}),
         ("Land prices are not", "video", vid("aerial-complex"), [], {}),
         ("Delhi's 1957 law", "still", f"{G}/map_border_last.png", [], {}),
         ("If you want to understand", "card", g("k_lesson"), [], {}),
         ("Send this", "image", ph("cyberhub"), [], {}),
         ("Follow TrueYards", "card", g("endcard"), [], {"tail": 6})],
}
ORDER = [("seg", "s01"), ("card", "title", 4.0), ("card", "ch1", 2.5), ("seg", "s02"), ("card", "ch2", 2.5), ("seg", "s03"),
         ("card", "ch3", 2.5), ("seg", "s04"), ("card", "ch4", 2.5), ("seg", "s05"), ("card", "ch5", 2.5), ("seg", "s06"),
         ("card", "ch6", 2.5), ("seg", "s07"), ("card", "ch7", 2.5), ("seg", "s08"), ("seg", "s09")]

def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())

def align(seg):
    a = json.load(open(f"{M}/dlf-{seg}.align.json")); return "".join(a["characters"]), a["character_start_times_seconds"], a["character_end_times_seconds"]

def cue_time(seg, cue):
    txt, st, _ = align(seg); i = txt.find(cue)
    if i < 0: raise SystemExit(f"cue not found {seg}: {cue}")
    return st[i]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(" ".join(cmd)[:400]); print(r.stderr[-1500:]); raise SystemExit(1)

def render(name, kind, src, frames, overlays, extra):
    out = f"{OUT}/{name}.mp4"
    if os.path.exists(out) and "--force" not in sys.argv: return out
    d = frames / FPS
    ins, chain = [], ""
    if kind in ("image", "card", "still"):
        zoom = 0.08 if kind == "image" else (0.03 if kind == "card" else 0.0)
        bw = ",hue=s=0" if extra.get("bw") else ""
        z = f"1+{zoom}*on/{frames}" if not extra.get("zoom_out") else f"1+{zoom}-{zoom}*on/{frames}"
        ins = ["-i", src]
        chain = (f"[0:v]scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160{bw},"
                 f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},setsar=1[base]")
    elif kind == "seq":
        ins = ["-i", f"{src}.mp4"]
        chain = f"[0:v]fps={FPS},scale={W}:{H},tpad=stop_mode=clone:stop_duration={d + 1},trim=duration={d},setsar=1[base]"
    elif kind == "video":
        cd = dur(src); ss = 1.0 if cd > d + 2 else 0
        ins = ["-stream_loop", "-1", "-ss", str(ss), "-i", src]
        chain = (f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                 f"eq=saturation=0.92:contrast=1.03,trim=duration={d},setpts=PTS-STARTPTS,setsar=1[base]")
    last = "base"
    for k, (ov, until) in enumerate(overlays):
        ins += ["-i", g(ov)]; en = f":enable='lt(t,{until})'" if until else ""
        chain += f";[{last}][{k + 1}:v]overlay=0:0{en}[o{k}]"; last = f"o{k}"
    chain += f";[{last}]trim=end_frame={frames},format=yuv420p[v]"
    run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", chain, "-map", "[v]", "-frames:v", str(frames), *ENC, "-an", out])
    return out

def ass_time(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def captions(seg, offset, lines):
    txt, st, en = align(seg)
    words, cur, start = [], "", None
    for i, ch in enumerate(txt):
        if ch in " \n":
            if cur: words.append((cur, start, en[i - 1])); cur = ""
            continue
        if not cur: start = st[i]
        cur += ch
    if cur: words.append((cur, start, en[len(txt) - 1]))
    group = []
    for w in words:
        group.append(w)
        end_punct = w[0][-1] in ".,?:;!"
        if len(group) >= 7 or (end_punct and len(group) >= 3) or w[0][-1] in ".?!":
            lines.append((offset + group[0][1], offset + group[-1][2] + 0.05, " ".join(x[0] for x in group))); group = []
    if group: lines.append((offset + group[0][1], offset + group[-1][2] + 0.05, " ".join(x[0] for x in group)))

def main():
    t = 0.0; frame_cursor = 0; shots = []; audio = []; caps = []
    for item in ORDER:
        if item[0] == "card":
            name, d = item[1], item[2]; f = round((t + d) * FPS) - frame_cursor
            shots.append(render(f"blk_{name}", "card", g(name), f, [], {})); frame_cursor += f; t += d
        elif item[0] == "gap":
            t += item[1]
            # extend: handled by next segment's first shot starting at segment start; fill gap with previous card? use black
            f = round(t * FPS) - frame_cursor
            if f > 0: shots.append(render(f"gap_{frame_cursor}", "still", f"{G}/endcard.png", f, [], {}) if False else render(f"gap_{frame_cursor}", "card", g("k_lesson"), f, [], {})); frame_cursor += f
        else:
            seg = item[1]; a = f"{M}/dlf-{seg}.mp3"; ad = dur(a)
            audio.append((a, t)); captions(seg, t, caps)
            plan = PLAN[seg]; starts = [cue_time(seg, c[0]) for c in plan]; starts[0] = 0.0
            tail = plan[-1][4].get("tail", 0.35)
            for k, (cue, kind, src, ovs, ex) in enumerate(plan):
                end = starts[k + 1] if k + 1 < len(plan) else ad + tail
                f = round((t + end) * FPS) - frame_cursor
                shots.append(render(f"{seg}_{k}", kind, src, f, ovs, ex)); frame_cursor += f
            t += ad + tail
    total = frame_cursor / FPS
    open(f"{OUT}/list.txt", "w").write("".join(f"file '{s}'\n" for s in shots))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", f"{OUT}/video_only.mp4"])
    # ASS captions
    hdr = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\n"
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
           "Style: Cap,Inter SemiBold,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H99000000,0,0,0,0,100,100,0,0,3,14,0,2,200,200,36,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ev = "".join(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Cap,,0,0,0,,{x.replace('D L F', 'DLF').replace('I P O', 'IPO').replace('K P Singh', 'KP Singh').replace('G E', 'GE')}\n" for a, b, x in caps)
    open(f"{OUT}/caps.ass", "w").write(hdr + ev)
    srt = "".join(f"{i+1}\n{ass_time(a).replace('.', ',')}0 --> {ass_time(b).replace('.', ',')}0\n{x.replace('D L F', 'DLF').replace('I P O', 'IPO').replace('K P Singh', 'KP Singh').replace('G E', 'GE')}\n\n" for i, (a, b, x) in enumerate(caps))
    open("/home/claude/dlf/captions.srt", "w").write(srt)
    # audio mix: narration + looped music bed under it
    ins, flt = [], []
    for k, (a, off) in enumerate(audio):
        ins += ["-i", a]; flt.append(f"[{k}:a]adelay={int(off * 1000)}|{int(off * 1000)},apad[n{k}]")
    music = [m for m in [f"{M}/dlf-music-a.mp3", f"{M}/dlf-music-b.mp3"] if os.path.exists(m)]
    mix_in = "".join(f"[n{k}]" for k in range(len(audio)))
    flt.append(f"{mix_in}amix=inputs={len(audio)}:normalize=0,atrim=duration={total}[nar]")
    if music:
        base = len(audio); ml = []
        for j, m in enumerate(music): ins += ["-i", m]; ml.append(f"[{base + j}:a]")
        flt.append(f"{''.join(ml)}concat=n={len(music)}:v=0:a=1,aloop=loop=-1:size=2e9,atrim=duration={total},volume=0.10,afade=t=in:d=2,afade=t=out:st={total - 4}:d=4[mus]")
        flt.append("[nar][mus]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]")
    else:
        flt.append("[nar]anull[aout]")
    run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", ";".join(flt), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", f"{OUT}/audio.m4a"])
    fontsdir = "/home/claude/tym/scripts/reel/fonts"
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{OUT}/video_only.mp4", "-i", f"{OUT}/audio.m4a",
         "-vf", f"ass={OUT}/caps.ass:fontsdir={fontsdir}", *ENC, "-c:a", "copy", "-shortest", "-movflags", "+faststart", "/home/claude/dlf/dlf_v2.mp4.tmp.mp4"])
    os.replace("/home/claude/dlf/dlf_v2.mp4.tmp.mp4", "/home/claude/dlf/dlf_v2.mp4")
    print("total", round(total, 1), "s, shots", len(shots))

if __name__ == "__main__":
    main()
