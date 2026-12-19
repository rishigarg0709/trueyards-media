import json,subprocess
from PIL import Image
L=json.load(open("lines.json")); ts=[0.0]+[L[k][3]-.35 for k in range(1,9)]+[L[2][2]+3]
im=Image.new("RGB",(5*432,2*768))
for i,t in enumerate(ts):
    subprocess.run(f"ffmpeg -y -loglevel error -ss {t} -i video.mp4 -frames:v 1 chk/{i}.png",shell=True); im.paste(Image.open(f"chk/{i}.png").convert("RGB").resize((432,768)),((i%5)*432,i//5*768))
im.save("chk/sheet.jpg")
