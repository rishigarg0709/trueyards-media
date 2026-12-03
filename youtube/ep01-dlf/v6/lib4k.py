import json, os, subprocess, math, re
from PIL import Image
W, H, FPS = 3840, 2160, 30
MEDIA = "/home/claude/tym/library/media"
SV = "/home/claude/tym/library/stockvideo"
ST = "/home/claude/tym/library/stock"
SEG = "/home/claude/dlf/v3/seg4"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
GRADE = "eq=contrast=1.05:saturation=1.06,colorbalance=rs=.02:bs=-.02"


def words(seg):
    a = json.load(open(f"{MEDIA}/dlf-{seg}.align.json"))
    ch, st = a["characters"], a["character_start_times_seconds"]
    out, w, t0 = [], "", None
    for c, s in zip(ch, st):
        if c.isspace():
            if w: out.append((t0, w))
            w, t0 = "", None
        else:
            if t0 is None: t0 = s
            w += c
    if w: out.append((t0, w))
    return out


def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())


def cue(ws, phrase, after=0.0):
    """time of the first word of phrase at or after `after` seconds"""
    p = [norm(x) for x in phrase.split()]
    for i in range(len(ws)):
        if ws[i][0] + 1e-6 < after: continue
        if all(i + k < len(ws) and norm(ws[i + k][1]).startswith(p[k]) for k in range(len(p))):
            return ws[i][0]
    raise ValueError(f"cue not found: {phrase!r} after {after}")


def run(cmd): subprocess.run(cmd, check=True)


def done(out): return os.path.exists(out) and os.path.getsize(out) > 1000


def footage(out, src, ss, dur, stab=False, grade=True):
    """real clip as shot: no added zoom (zoompan made the shake). Cover-crop to 1080p, optional 2-pass vid.stab."""
    if done(out): return
    k4 = os.path.join(os.path.dirname(src), "4k", os.path.basename(src))
    if os.path.exists(k4): src, ss = k4, 0  # 4K cut-down holds exactly the seconds the edit uses
    vf = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS}"
    if grade: vf += "," + GRADE
    tmp = out.replace(".mp4", ".tmp.mp4")
    if stab:
        trf = out + ".trf"
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur + .5), "-i", src, "-vf", f"vidstabdetect=shakiness=6:accuracy=12:result={trf}", "-f", "null", "-"])
        vf = f"vidstabtransform=input={trf}:smoothing=40:zoom=4:interpol=bicubic," + vf
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", src, "-vf", vf, "-frames:v", str(round(dur * FPS)), "-an", *ENC, tmp])
    os.replace(tmp, out)


def framed(src):
    """archive photo inside a rounded frame on dark grey (Bloomberg / Wendover), returned as a 3840x2160 image"""
    from PIL import ImageDraw, ImageFilter, ImageOps
    im = Image.open(src).convert("RGB")
    cw, chh = 3200, 1800
    im = ImageOps.fit(im, (cw, chh), Image.LANCZOS)
    bg = Image.new("RGB", (3840, 2160), (28, 28, 30))
    sh = Image.new("L", (3840, 2160), 0); ImageDraw.Draw(sh).rounded_rectangle([320, 200, 320 + cw, 200 + chh], 60, fill=150)
    bg.paste(Image.new("RGB", bg.size, (0, 0, 0)), (0, 30), sh.filter(ImageFilter.GaussianBlur(40)))
    m = Image.new("L", (cw, chh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, chh - 1], 56, fill=255)
    bg.paste(im, (320, 180), m)
    return bg


def still(out, src, dur, z0=1.0, z1=1.08, fx0=.5, fy0=.5, fx1=.5, fy1=.5, frame=False):
    """sub-pixel smooth camera move on an image (PIL affine + bicubic, never integer zoompan)."""
    if done(out): return
    im = framed(src) if frame else Image.open(src).convert("RGB")
    r = max(W / im.width, H / im.height) * 1.0
    if im.width * r < W * 1.25:  # upsample once so the crop never goes below output size
        im = im.resize((round(im.width * r * 1.3), round(im.height * r * 1.3)), Image.LANCZOS)
    iw, ih = im.size
    base = min(iw / W, ih / H)
    tmp = out.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ENC, tmp], stdin=subprocess.PIPE)
    n = round(dur * FPS)
    for i in range(n):
        u = i / max(1, n - 1); e = u * u * (3 - 2 * u)
        z = z0 + (z1 - z0) * e
        cw, chh = W * base / z, H * base / z
        cx = (fx0 + (fx1 - fx0) * e) * iw; cy = (fy0 + (fy1 - fy0) * e) * ih
        cx = min(max(cx, cw / 2), iw - cw / 2); cy = min(max(cy, chh / 2), ih - chh / 2)
        sx = cw / W
        fr = im.transform((W, H), Image.AFFINE, (sx, 0, cx - cw / 2, 0, sx, cy - chh / 2), resample=Image.BICUBIC)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    os.replace(tmp, out)


def overlay(out, base, ov, t0=0):
    """alpha overlay (qtrle mov from gshot) on a base clip"""
    if done(out): return
    tmp = out.replace(".mp4", ".tmp.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", base, "-itsoffset", str(t0), "-i", ov, "-filter_complex", "[0:v][1:v]overlay=0:0:eof_action=pass,format=yuv420p", "-an", *ENC, tmp])
    os.replace(tmp, out)


def dur_of(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode().strip())
