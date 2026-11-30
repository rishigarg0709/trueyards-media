"""Evening reel 30 Nov v2: three layouts (full face, full visual, split: visual top, face bottom) and ONE caption system
(constant spoken captions at the centre seam, key facts shown big). Rishi, 30 Nov 18:49."""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
INK, CYAN, WHITE = (12, 35, 64), (79, 209, 255), (255, 255, 255)
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
for d in ("seg2", "ov2"): os.makedirs(d, exist_ok=True)
VO_END = 48.82
FACE = "face.mp4"
ENC = "-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30"

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(cmd)

def still_png(name, img, crop, w, h):
    im = Image.open(img).convert("RGB"); x, y, cw, ch = crop
    im.crop((x, y, x + cw, y + ch)).resize((w * 2, h * 2), Image.LANCZOS).save(f"seg2/{name}.png")
    return f"seg2/{name}.png"

def kb(png, n, w, h, z0, z1):
    return (f"-framerate {FPS} -i {png}", f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={w}x{h}:fps={FPS}")

def seg_content(name, t0, t1, img, crop, z0=1.0, z1=1.08):
    n = round((t1 - t0) * FPS); inp, f = kb(still_png(name, img, crop, W, H), n, W, H, z0, z1)
    run(f"ffmpeg -y -loglevel error {inp} -vf \"{f},format=yuv420p\" -frames:v {n} {ENC} seg2/{name}.mp4")
    return f"seg2/{name}.mp4"

def seg_face(name, t0, t1, src):
    n = round((t1 - t0) * FPS)
    run(f"ffmpeg -y -loglevel error -ss {src} -i {FACE} -an -vf \"scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,format=yuv420p\" -frames:v {n} {ENC} seg2/{name}.mp4")
    return f"seg2/{name}.mp4"

def seg_split(name, t0, t1, src, img, crop, z0=1.0, z1=1.06, face_y=470):
    """visual on the top half (1080x960), face on the bottom half (face frame rows face_y..face_y+960)."""
    n = round((t1 - t0) * FPS); inp, f = kb(still_png(name, img, crop, W, H // 2), n, W, H // 2, z0, z1)
    run(f"ffmpeg -y -loglevel error {inp} -ss {src} -i {FACE} -filter_complex "
        f"\"[0:v]{f},setsar=1[top];[1:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=1,crop={W}:{H // 2}:0:{face_y},setsar=1[bot];"
        f"[top][bot]vstack=inputs=2,format=yuv420p[v]\" -map [v] -frames:v {n} {ENC} seg2/{name}.mp4")
    return f"seg2/{name}.mp4"

G1, G2, G5 = "2026-11-30-evening-1-4k.jpg", "2026-11-30-evening-2-4k.jpg", "2026-11-30-evening-5-4k.jpg"
GUR, TRK, STN = "d1130e-metro-gurugram.jpg", "d1130e-metro-track.jpg", "d1130e-metro-station.jpg"
segs = [
    seg_content("a", 0, 2.957, GUR, (950, 0, 913, 1623), 1.0, 1.10),                     # hook, full visual
    seg_face("b", 2.957, 4.148, 0.0),                                                     # full face
    seg_split("c", 4.148, 9.037, 1.191, G5, (0, 1000, 3072, 2731)),                       # split
    seg_content("d", 9.037, 11.401, G1, (0, 0, 3072, 5461), 1.0, 1.10),                    # full visual
    seg_face("e", 11.401, 13.111, 6.68),                                                  # full face
    seg_split("f", 13.111, 14.593, 8.39, G2, (0, 2400, 3072, 2731)),                      # split (tunnel)
    seg_content("g", 14.593, 24.148, G2, (0, 0, 3072, 5461), 1.0, 1.05),
    seg_content("h", 24.148, 29.148, TRK, (600, 0, 900, 1600), 1.0, 1.10),
    seg_content("i", 29.148, 32.37, GUR, (420, 0, 913, 1623), 1.04, 1.12),
    seg_content("j", 32.37, 39.476, STN, (1350, 0, 697, 1240), 1.0, 1.10),
    seg_split("k", 39.476, 42.852, 10.471, G5, (0, 600, 3072, 2731)),                     # split
    seg_face("l", 42.852, VO_END, 13.847),                                                # full face outro
]
open("seg2/list.txt", "w").write("".join(f"file '{os.path.basename(s)}'\n" for s in segs))
run("cd seg2 && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy base.mp4")

# ---------- ONE caption system: spoken line (small) + key fact (big), always at the centre seam ----------
LAYOUT = [(2.957, 4.148, "face"), (4.148, 9.037, "split"), (11.401, 13.111, "face"), (13.111, 14.593, "split"),
          (39.476, 42.852, "split"), (42.852, 99, "face")]
def layout_at(t):
    for a, b, m in LAYOUT:
        if a - 0.01 <= t < b: return m
    return "content"
OV = []
def ov(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
def caption(i, t0, t1, small, big="", hi=None):
    im = ov(); dr = ImageDraw.Draw(im)
    fs, fb = font("InterDisplay-ExtraBold.otf", 54), font("InterDisplay-Black.otf", 112)
    lines = []
    if small:
        words, cur = small.split(), ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if dr.textlength(t, font=fs) > 900 and cur: lines.append(("s", cur)); cur = w_
            else: cur = t
        lines.append(("s", cur))
    if big:
        words, cur = big.split(), ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if dr.textlength(t, font=fb) > 960 and cur: lines.append(("b", cur)); cur = w_
            else: cur = t
        lines.append(("b", cur))
    heights = [(72 if k == "s" else 132) for k, _ in lines]
    mode = layout_at(t0)
    if mode == "face": y = 1420 - sum(heights) / 2
    elif mode == "split": y = 930 - sum(heights)
    else: y = 960 - sum(heights) / 2
    for (k, txt), hgt in zip(lines, heights):
        f = fs if k == "s" else fb
        tw = dr.textlength(txt, font=f); x = (W - tw) / 2
        if k == "s":
            bb = dr.textbbox((x, y), txt, font=f)
            dr.rounded_rectangle((bb[0] - 20, bb[1] - 12, bb[2] + 20, bb[3] + 14), 16, fill=(0, 0, 0, 150))
            dr.text((x, y), txt, font=f, fill=WHITE + (255,))
        else:
            # big fact: white with a soft shadow; the highlight word sits on a cyan block
            cx = x
            for w_ in txt.split(" "):
                ww = dr.textlength(w_, font=f)
                if hi and w_.strip(".,") in hi:
                    bb = dr.textbbox((cx, y), w_, font=f)
                    dr.rounded_rectangle((bb[0] - 14, bb[1] - 12, bb[2] + 14, bb[3] + 16), 18, fill=CYAN + (255,))
                    dr.text((cx, y), w_, font=f, fill=INK + (255,))
                else:
                    for ox, oy in ((0, 6), (4, 4), (-4, 4)): dr.text((cx + ox, y + oy), w_, font=f, fill=(0, 0, 0, 170))
                    dr.text((cx, y), w_, font=f, fill=WHITE + (255,), stroke_width=2, stroke_fill=(0, 0, 0, 255))
                cx += ww + dr.textlength(" ", font=f)
        y += hgt
    p = f"ov2/cap{i:02d}.png"; im.save(p); OV.append((p, t0, t1))

CAPS = [
    (0, 2.957, "", "This train runs OVER the road.", ["OVER"]),
    (2.957, 4.148, "Kabhi notice kiya?", ""), (4.148, 6.148, "Almost every metro in India...", ""),
    (6.148, 7.333, "pillars pe khadi hai.", ""), (7.333, 9.037, "Right in the middle of the road.", ""),
    (9.037, 9.926, "One pillar...", ""), (9.926, 11.401, "less than", "2 m wide", ["2", "m"]),
    (11.401, 13.111, "Toh underground kyun nahi?", ""), (13.111, 14.593, "Simple.", "Paisa."),
    (14.593, 15.778, "In 2019,", ""), (15.778, 17.926, "India's urban ministry ne cost nikaali.", ""),
    (17.926, 21.148, "on pillars, about", "₹37 crore / km", ["₹37"]),
    (21.148, 24.148, "underground, about", "₹125 crore / km", ["₹125"]),
    (24.148, 27.333, "So 1 km of tunnel costs about the same as", ""),
    (27.333, 29.148, "", "3.5 km on pillars", ["3.5"]),
    (29.148, 30.111, "And the median?", ""), (30.111, 32.37, "That's space the city already has.", ""),
    (32.37, 33.481, "That's how India went from", ""),
    (33.481, 37.26, "of metro in 2014", "248 km", ["248"]),
    (37.26, 39.556, "to about", "1,155 km today", ["1,155"]),
    (39.556, 41.481, "So next time you're stuck under one...", ""), (41.481, 42.852, "bas,", "look up."),
    (42.852, 43.741, "Achha laga?", ""), (43.741, 45.0, "Follow karo", "TrueYards", ["TrueYards"]),
    (45.0, VO_END, "aur every day, I'll explain one such thing about property.", ""),
]
for i, c in enumerate(CAPS): caption(i, c[0], c[1], c[2], c[3], c[4] if len(c) > 4 else None)

def small(txt, xy, name, t0, t1, size=28, fill=WHITE, bg=(0, 0, 0, 120), center=False):
    im = ov(); dr = ImageDraw.Draw(im); f = font("Inter-SemiBold.otf", size); x, y = xy
    if center: x = (W - dr.textlength(txt, font=f)) / 2
    bb = dr.textbbox((x, y), txt, font=f)
    dr.rounded_rectangle((bb[0] - 16, bb[1] - 10, bb[2] + 16, bb[3] + 10), 14, fill=bg)
    dr.text((x, y), txt, font=f, fill=fill + (255,))
    p = f"ov2/{name}.png"; im.save(p); OV.append((p, t0, t1))
small("AI-assisted voice and avatar", (40, 140), "ai", 0, VO_END)
small("MoHUA cost benchmark, Feb 2019 (civil cost, 2019 prices)", (0, 1720), "src1", 14.6, 24.148, center=True)
small("Photos: Zoshua Colah, Shivansh Singh / Unsplash. AI visuals on generated shots.", (0, 1720), "src3", 24.2, 29.1, size=26, center=True)
small("Source: PIB New India Samachar, Jun 2026", (0, 1720), "src2", 33.481, 39.476, center=True)
small("Follow @trueyards.in", (0, 1640), "follow", 43.741, VO_END, size=48, fill=INK, bg=CYAN + (255,), center=True)

inputs = " ".join(f"-i {p}" for p, _, _ in OV)
chain, last = [], "[0:v]"
for k, (p, a, b) in enumerate(OV, 1):
    lab = f"[v{k}]"; chain.append(f"{last}[{k}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'{lab}"); last = lab
open("ov2/filter.txt", "w").write(";".join(chain))
run(f"ffmpeg -y -loglevel error -i seg2/base.mp4 {inputs} -filter_complex_script ov2/filter.txt -map \"{last}\" {ENC} video2.mp4")
T = VO_END
run(f"ffmpeg -y -loglevel error -i full_vo.mp3 -i music.mp3 -filter_complex "
    f"\"[0:a]apad=whole_dur={T}[vo];[1:a]aloop=loop=1:size=2e9,atrim=0:{T},volume=0.10,afade=t=out:st={T - 2}:d=2[m];"
    f"[vo][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]\" -map [a] -c:a aac -b:a 192k mix2.m4a")
run("ffmpeg -y -loglevel error -i video2.mp4 -i mix2.m4a -map 0:v -map 1:a -c copy -shortest reel2.mp4.tmp.mp4 && mv reel2.mp4.tmp.mp4 reel2.mp4")
print("done", subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 reel2.mp4", shell=True).decode().strip())
