# Gemini returned the hook and blast images as a landscape band inside a 9:16 frame (blurred bars above and below).
# Keep only the band (y 1208 to 4296 of 5504) and cut a 9:16 window from it, so nothing is stretched.
from PIL import Image, ImageEnhance
R = 'reels/2026-12-26-music-airport-hill/img'
for n, cx in [('hook', 0.60), ('blast', 0.62)]:
    im = Image.open(f'library/media/mr1226-{n}-4k.jpg').convert('RGB')
    y0, y1 = 1214, 4290; h = y1 - y0; w = round(h * 9 / 16)
    x0 = max(0, min(im.width - w, round(cx * im.width - w / 2)))
    out = im.crop((x0, y0, x0 + w, y1)).resize((2160, 3840), Image.LANCZOS)
    if n == 'hook': out = ImageEnhance.Brightness(out).enhance(1.15)  # D1: first 2 s must average YAVG 90+
    out.save(f'{R}/{n}.jpg', quality=93)
