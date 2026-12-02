from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
M='/home/claude/tym/library/media';FD='/home/claude/fonts/'
SER=FD+'NotoSerifDispCondBlack.ttf';SANS='/home/claude/tym/scripts/reel/fonts/InterDisplay-Black.otf';ISB='/home/claude/tym/scripts/reel/fonts/Inter-SemiBold.otf'
W,H=2560,1440;RED=(200,30,32);INK=(18,16,14)
def load(n):
    im=Image.open(f'{M}/{n}-4k.jpg').convert('RGB');r=max(W/im.width,H/im.height);im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-W)//2;y=(im.height-H)//2;return im.crop((x,y,x+W,y+H))
def fit_text(txt,font,maxw,size,squeeze=1.0):
    while True:
        f=ImageFont.truetype(font,size);w=ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f)*squeeze
        if w<=maxw or size<40:return f,size
        size-=4
def text_img(txt,font,size,squeeze=1.0,track=0):
    f=ImageFont.truetype(font,size);d=ImageDraw.Draw(Image.new('L',(1,1)));bb=d.textbbox((0,0),txt,font=f)
    w,h=bb[2]-bb[0]+20,bb[3]-bb[1]+20;m=Image.new('L',(w,h));ImageDraw.Draw(m).text((10-bb[0],10-bb[1]),txt,font=f,fill=255)
    if squeeze!=1:m=m.resize((int(w*squeeze),h),Image.LANCZOS)
    return m
def paste(im,m,x,y,col,shadow=None):
    if shadow:
        s=Image.new('L',im.size);s.paste(m,(x+shadow[0],y+shadow[1]));s=s.filter(ImageFilter.GaussianBlur(shadow[2]));im.paste(Image.new('RGB',im.size,(0,0,0)),(0,0),s.point(lambda v:int(v*shadow[3])))
    im.paste(Image.new('RGB',m.size,col),(x,y),m)
def eyebrow(im,txt,cx,y,col,size=34):
    d=ImageDraw.Draw(im);f=ImageFont.truetype(ISB,size);s=' '.join(txt);w=d.textlength(s,font=f)
    d.text((cx-w/2,y),s,font=f,fill=col);d.line([(cx-w/2-260,y+size*.6),(cx-w/2-40,y+size*.6)],fill=col,width=3);d.line([(cx+w/2+40,y+size*.6),(cx+w/2+260,y+size*.6)],fill=col,width=3)
def mark(im,col=(255,255,255)):
    d=ImageDraw.Draw(im);d.rectangle([70,H-120,88,H-66],fill=(40,195,157));d.text((106,H-128),'TRUEYARDS',font=ImageFont.truetype(SANS,52),fill=col)
def out(im,n):
    im.resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.0,50,2)).save(f'/home/claude/dlf/thumbs3/{n}.jpg',quality=95)
# 1 Think School: centred editorial headline on paper
a=load('dlf-th2-credit');a=ImageEnhance.Contrast(a).enhance(1.05)
eyebrow(a,'TRUEYARDS PRESENTS',W//2,50,(60,55,50))
m=text_img('THE CITY BUILT',SER,180,.92);paste(a,m,(W-m.width)//2,112,INK)
m2=text_img('ON CREDIT',SER,250,.92);paste(a,m2,(W-m2.width)//2,112+m.height+4,RED)
out(a,'tA_city_on_credit')
# 2 Bloomberg: witty red line on white
b=load('dlf-th2-tear')
m=text_img('Nice Try,',SANS,250,.96);paste(b,m,90,330,(226,32,27))
m2=text_img('Delhi.',SANS,250,.96);paste(b,m2,90,330+m.height+20,(226,32,27))
mark(b,(20,20,20));out(b,'tB_nice_try_delhi')
# 3 Think School dark: white serif + red block
c=load('dlf-th2-gamble')
g=Image.new('L',(W,H));gd=ImageDraw.Draw(g)
for x in range(W):gd.line([(x,0),(x,H)],fill=255 if x<1280 else int(255*max(0,1-(x-1280)/360)**1.5))
c=Image.composite(Image.new('RGB',(W,H),(8,6,6)),c,g)
eyebrow(c,'TRUEYARDS PRESENTS',740,130,(225,220,210),30)
m=text_img("DLF'S BIGGEST",SER,205,.92);paste(c,m,740-m.width//2,200,(245,242,236),(6,8,18,.7))
m2=text_img('GAMBLE',SER,280,.92);bx=740-m2.width//2;by=200+m.height+40
ImageDraw.Draw(c).rectangle([bx-50,by-30,bx+m2.width+50,by+m2.height+30],fill=RED);paste(c,m2,bx,by,(255,255,255))
out(c,'tC_biggest_gamble')
s=Image.new('RGB',(1000,3*370),(255,255,255))
for i,n in enumerate(['tA_city_on_credit','tB_nice_try_delhi','tC_biggest_gamble']):
    t=Image.open(f'/home/claude/dlf/thumbs3/{n}.jpg');s.paste(t.resize((640,360)),(0,i*370));s.paste(t.resize((320,180)),(660,i*370+90))
s.save('/home/claude/dlf/thumbs3/check.jpg',quality=90)
