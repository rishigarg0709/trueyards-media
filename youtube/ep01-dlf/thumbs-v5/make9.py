from logo import put_logo, put_logo_bare
exec(open('/home/claude/dlf/thumbs3/make8.py').read().split('a=band(')[0])
NAVY=(10,22,64)
def fade(im,y0):
    g=Image.new('L',(W,H));d=ImageDraw.Draw(g)
    for y in range(y0,H):
        k=min(1,(y-y0)/(H*.16));d.line([(0,y),(W,y)],fill=int(235*k))
    im.paste(NAVY,(0,0),g);return im
def lines(im,ls,y):
    for t,col in ls:
        m=sized(t,SANS,W-240);mh=int(H*.155)
        if m.height>mh: m=m.resize((int(m.width*mh/m.height),mh))
        paste(im,m,(W-m.width)//2,y,col,(0,0,20,.75));y+=m.height-14
a=fade(base('dlf-th-engrave3',1.05),int(H*.50));lines(a,[('FROM SOLDIER',(255,255,255)),('TO BILLIONAIRE',YEL)],int(H*.63));a=put_logo_bare(a);out(a,'tN_soldier_to_billionaire')
b=fade(base('dlf-th-engrave4',1.02),int(H*.50));lines(b,[('HOW FARMLAND BECAME',(255,255,255)),('₹2 LAKH CRORE',YEL)],int(H*.63));b=put_logo_bare(b);out(b,'tO_farmland_2_lakh_crore')
