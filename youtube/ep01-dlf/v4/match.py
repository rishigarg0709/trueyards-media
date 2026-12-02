from build4 import *
from PIL import Image, ImageDraw, ImageFont
import subprocess
shots, audio, tl = build_shots()
# narration text per shot window
segstart = dict(audio); W_ = {s: words(s) for s in PLAN}
t = 0; rows = []
for s in shots:
    seg = s['name'].split('_')[0]; txt = ''
    if seg in segstart:
        a = t - segstart[seg]; b = a + s['dur']
        txt = ' '.join(w for (wt, w) in W_[seg] if a - .05 <= wt < b - .05)
    rows.append((s['name'], t, s['dur'], txt)); t += s['dur']
F = ImageFont.truetype('/home/claude/dlf/v3/Inter-SemiBold.otf', 15)
per = 33
for page in range(0, len(rows), per):
    sub = rows[page:page + per]
    c = Image.new('RGB', (3 * 640, 11 * 190), (255, 255, 255)); d = ImageDraw.Draw(c)
    for i, (n, t0, du, txt) in enumerate(sub):
        x, y = (i % 3) * 640, (i // 3) * 190
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0 + du * .6), '-i', 'dlf_v4.mp4', '-frames:v', '1', '-vf', 'scale=256:-2', '/tmp/mf.jpg'])
        c.paste(Image.open('/tmp/mf.jpg'), (x + 4, y + 4))
        d.text((x + 266, y + 6), f"{n}  {int(t0//60)}:{int(t0%60):02d}", font=F, fill=(200, 30, 30))
        line, yy = '', y + 28
        for w in txt.split():
            if d.textlength(line + ' ' + w, font=F) > 360: d.text((x + 266, yy), line, font=F, fill=(0, 0, 0)); yy += 19; line = w
            else: line = (line + ' ' + w).strip()
        d.text((x + 266, yy), line, font=F, fill=(0, 0, 0))
    c.save(f'match{page // per}.jpg', quality=80)
print(len(rows))
