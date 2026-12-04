from PIL import Image, ImageDraw, ImageFont
GREEN=(95,192,159); INK=(12,10,9)
def wordmark(h=120,ink=None):
    """TrueYards wordmark: app icon + 'True' (ink) + 'Yards' (green), height h, transparent background."""
    icon=Image.open('/tmp/ty-icon.png').convert('RGBA').resize((h,h),Image.LANCZOS)
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',int(h*0.86))
    d=ImageDraw.Draw(Image.new('RGBA',(10,10)))
    w1=d.textlength('True',font=f); w2=d.textlength('Yards',font=f)
    gap=int(h*0.22); W=h+gap+int(w1+w2)+4
    im=Image.new('RGBA',(W,h),(0,0,0,0)); im.paste(icon,(0,0),icon)
    dd=ImageDraw.Draw(im); y=int(h*0.5)
    dd.text((h+gap,y),'True',font=f,fill=ink or INK,anchor='lm'); dd.text((h+gap+w1,y),'Yards',font=f,fill=GREEN,anchor='lm')
    return im
def put_logo(im,h=None,margin=None):
    W,H=im.size; h=h or int(H*0.062); m=margin or int(H*0.035)
    wm=wordmark(h); pad=int(h*0.32)
    pill=Image.new('RGBA',(wm.width+2*pad,h+2*pad),(0,0,0,0))
    ImageDraw.Draw(pill).rounded_rectangle([0,0,pill.width-1,pill.height-1],radius=int(h*0.45),fill=(248,250,252,245))
    pill.paste(wm,(pad,pad),wm)
    base=im.convert('RGBA'); base.alpha_composite(pill,(m,m)); return base.convert('RGB')
if __name__=='__main__':
    wordmark(400).save('ty-wordmark-hires.png')

def put_logo_bare(im,h=None,margin=None):
    """Small logo straight on the art (no badge): actual colours, a soft light glow so 'True' stays readable."""
    from PIL import ImageFilter
    W,H=im.size; h=h or int(H*0.05); m=margin or int(H*0.035)
    wm=wordmark(h,ink=(255,255,255))
    a=wm.split()[3]; glow=Image.new('RGBA',wm.size,(0,0,0,0)); glow.putalpha(a.filter(ImageFilter.GaussianBlur(h*0.05)).point(lambda v:int(v*0.6)))
    base=im.convert('RGBA'); base.alpha_composite(glow,(m+max(2,h//28),m+max(2,h//28))); base.alpha_composite(wm,(m,m)); return base.convert('RGB')
