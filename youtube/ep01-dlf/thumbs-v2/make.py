from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
M='/home/claude/tym/library/media';F='/home/claude/tym/scripts/reel/fonts/InterDisplay-Black.otf'
W,H=2560,1440
def base(n,shift=0):
    im=Image.open(f'{M}/{n}-4k.jpg').convert('RGB');r=max(W/im.width,H/im.height);im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=max(0,min(im.width-W,(im.width-W)//2+shift));y=(im.height-H)//2;im=im.crop((x,y,x+W,y+H))
    im=ImageEnhance.Contrast(im).enhance(1.06);im=ImageEnhance.Color(im).enhance(1.1)
    g=Image.new('L',(W,H));gd=ImageDraw.Draw(g)
    for i in range(W):gd.line([(i,0),(i,H)],fill=int(max(0,200*(1-i/(W*.62)))**1))
    dark=Image.new('RGB',(W,H),(6,8,12));im=Image.composite(dark,im,g);return im
def word(txt,size,fill,cond=.86):
    f=ImageFont.truetype(F,size);d=ImageDraw.Draw(Image.new('L',(1,1)));bb=d.textbbox((0,0),txt,font=f)
    w,h=bb[2]-bb[0]+40,bb[3]-bb[1]+40;l=Image.new('L',(w,h));ImageDraw.Draw(l).text((20-bb[0],20-bb[1]),txt,font=f,fill=255)
    l=l.resize((int(w*cond),h),Image.LANCZOS);return l
def put(im,txt,x,y,size,fg=(255,255,255),bg=None,pad=(34,18)):
    m=word(txt,size,255);w,h=m.size
    if bg: ImageDraw.Draw(im).rectangle([x-pad[0]+20,y-pad[1]+20,x+w+pad[0]-20,y+h+pad[1]-20],fill=bg)
    else:
        sh=Image.new('RGB',(W,H),(0,0,0));sm=Image.new('L',(W,H));sm.paste(m,(x+8,y+10));sm=sm.filter(ImageFilter.GaussianBlur(14))
        im.paste(sh,(0,0),sm.point(lambda v:int(v*.75)))
    im.paste(Image.new('RGB',(w,h),fg),(x,y),m);return h
def mark(im):
    d=ImageDraw.Draw(im);d.rectangle([84,H-128,104,H-72],fill=(40,195,157));f=ImageFont.truetype('/home/claude/tym/scripts/reel/fonts/InterDisplay-ExtraBold.otf',54)
    d.text((124,H-136),'TRUEYARDS',font=f,fill=(255,255,255))
Y=(255,210,63);INK=(14,14,16);RED=(214,48,40)
a=base('dlf-th-a',0);h=put(a,'FARMS TO',90,380,250);put(a,'GURUGRAM',110,380+h+40,250,fg=INK,bg=Y);mark(a)
b=base('dlf-th-b',-420);h=put(b,'3,500 ACRES',90,400,230);put(b,'ON CREDIT',110,400+h+40,230,fg=(255,255,255),bg=RED);mark(b)
c=base('dlf-th-c',0);h=put(c,'BANNED',90,360,270);put(c,'IN DELHI',110,360+h+40,250,fg=INK,bg=Y);mark(c)
for n,im in (('A',a),('B',b),('C',c)):
    im.resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2)).save(f'thumb_{n}.jpg',quality=95)
s=Image.new('RGB',(1280+40,3*240+40),(250,250,250))
for i,n in enumerate('ABC'):
    s.paste(Image.open(f'thumb_{n}.jpg').resize((640,360)),(20,20+i*0)) if False else None
# phone-size check sheet: each at 640 and 320 wide
s=Image.new('RGB',(1000,3*370),(255,255,255))
for i,n in enumerate('ABC'):
    t=Image.open(f'thumb_{n}.jpg');s.paste(t.resize((640,360)),(0,i*370));s.paste(t.resize((320,180)),(660,i*370+90))
s.save('check.jpg',quality=90)
