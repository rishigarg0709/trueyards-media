i=0; for t in "$@"; do ffmpeg -y -loglevel error -ss $t -i reel.mp4 -frames:v 1 chk/f$i.png; i=$((i+1)); done
python3 -c "
from PIL import Image;import glob,sys
fs=sorted(glob.glob('chk/f*.png'),key=lambda f:int(f[5:-4]));n=len(fs);cols=5;rows=(n+cols-1)//cols
c=Image.new('RGB',(cols*432,rows*768),'white')
for i,f in enumerate(fs): c.paste(Image.open(f).resize((432,768)),((i%cols)*432,(i//cols)*768))
c.save('chk/sheet.jpg',quality=85)"
