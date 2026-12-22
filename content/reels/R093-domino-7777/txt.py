from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/home/user/flow-media-ai/content/reels/R028-community-update/fonts/'
O=lambda s:ImageFont.truetype(F+'Oswald700.ttf',s);M=lambda s:ImageFont.truetype(F+'Montserrat600.ttf',s)
def mk(n,lines,y,small=None,ys=0):
    im=Image.new('RGBA',(1080,1920));sh=Image.new('RGBA',im.size);
    for d in(ImageDraw.Draw(sh),ImageDraw.Draw(im)):
        c=(0,20,26,200) if d._image is sh else (255,250,240,255); yy=y
        for t,s in lines: d.text((540,yy),t,font=O(s),fill=c,anchor='mt');yy+=int(s*1.16)
        if small: d.text((540,ys),small,font=M(34),fill=c,anchor='mt')
    a=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)),im);a.save(n+'.png')
mk('x1',[('KEINER DIESER',112),('STEINE IST ECHT.',112)],250)
mk('x2',[('WARTE, BIS',84),('ALLE LIEGEN.',84)],240)
im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im)
d.rounded_rectangle((110,1370,970,1590),28,fill=(4,30,38,232))
d.text((540,1398),'7.777 STEINE. NULL ECHT.',font=O(80),fill=(255,250,240,255),anchor='mt');d.text((540,1518),'Gebaut von Claude Opus 5.6 in Blender',font=M(33),fill=(255,250,240,255),anchor='mt');im.save('x3.png')
