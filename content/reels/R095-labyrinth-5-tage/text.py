from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os,sys
F='/home/user/flow-media-ai/content/reels/R028-community-update/fonts/';f=lambda n,s:ImageFont.truetype(F+n+'.ttf',s);os.makedirs('ov',exist_ok=True)
W=(255,250,240);O=(255,186,104)
def lay(items,al=1,dy=0):
    im=Image.new('RGBA',(1080,1920));sh=im.copy();d=ImageDraw.Draw(im);e=ImageDraw.Draw(sh)
    for t,n,s,y,c in items: e.text((540,y+dy+3),t,font=f(n,s),fill=(4,6,16,220),anchor='mt');d.text((540,y+dy),t,font=f(n,s),fill=c,anchor='mt')
    s=sh.filter(ImageFilter.GaussianBlur(13));o=Image.alpha_composite(Image.alpha_composite(s,s),im)
    if al<1:o.putalpha(o.getchannel('A').point(lambda v:int(v*max(0,al))))
    return o
D=['KI startklar machen','Dein Agent kennt dich','Dein erster Skill','Dein Skill arbeitet für dich','Dein Projekt steht']
B='Oswald700';M='Montserrat600'
for fr in ([int(x)-1 for x in sys.argv[1:]] or range(324)):
    t=fr/24;o=Image.new('RGBA',(1080,1920))
    if t<2.95: o=lay([('DEINE IDEE.',B,150,190,W),('Verloren im KI-Dschungel.',M,50,385,O)],min(1,(2.95-t)/.2))
    elif 3.35<t<5.95: o=lay([('TAUSEND TOOLS.',B,124,180,W),('KEIN PLAN.',B,124,324,O)],min(1,(t-3.35)/.2,(5.95-t)/.15))
    elif 6.05<=t<10.2:
        i=min(4,int((t-6.05)/.8));u=min(1,(t-6.05-i*.8)/.12);o=lay([(f'TAG {i+1}',B,170,165,W),(D[i],M,50,385,W)],u*min(1,(10.2-t)/.15),int((1-u)*-30))
    elif t>=11.1: u=min(1,(t-11.1)/.3);o=lay([('KOSTENLOS. 15 MINUTEN AM TAG.',B,66,175,W),('5-Tage Focus-Challenge · Link in der Bio',M,42,275,O)],u,int((1-u)*26))
    o.save(f'ov/{fr+1:04d}.png',compress_level=1)
