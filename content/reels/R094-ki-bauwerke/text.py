from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,os
F='/home/user/flow-media-ai/content/reels/R028-community-update/fonts/'
f=lambda n,s:ImageFont.truetype(F+n+'.ttf',s);os.makedirs('ov',exist_ok=True)
T0=[0,1.7,2.95,4.15,5.35,6.6,7.85,9.2];GROW=10.55;WIDE=12.3
A=[('ChatGPT','2022','Kölner Dom',157),('GPT-4','2023','Eiffelturm',330),('GPT-4o mini','2024','Fernsehturm Berlin',368),('GPT-4o','2024','Empire State Building',443),('Gemini 2.5 Pro','2025','Shanghai Tower',632),('GPT-5','2025','Merdeka 118',679),('GPT-5.6 Sol','2026','Burj Khalifa',830),('GPT-Ada','2026','Jeddah Tower',1008)]
W=(255,250,240)
def lay(items,al,dy=0):
    im=Image.new('RGBA',(1080,1920));sh=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im);e=ImageDraw.Draw(sh)
    for t,fn,y,c in items: e.text((540,y+dy+3),t,font=fn,fill=(2,8,25,230),anchor='mt');d.text((540,y+dy),t,font=fn,fill=c,anchor='mt')
    s=sh.filter(ImageFilter.GaussianBlur(12));o=Image.alpha_composite(Image.alpha_composite(s,s),im)
    if al<1: o.putalpha(o.getchannel('A').point(lambda v:int(v*al)))
    return o
dz=lambda n:f'{n:,}'.replace(',','.')
O=(255,176,92)
for fr in ([int(x)-1 for x in __import__('sys').argv[1:]] or range(360)):
    t=fr/24;o=Image.new('RGBA',(1080,1920));i=max(k for k in range(8) if t>=T0[k]-.02 or k==0);m,y,b,h=A[i];u=min(1,(t-T0[i])/.16) if i else 1
    if t<WIDE+.35:
        n=min(h,int(round(h*(1-(1-min(1,max(0,(t-T0[i]+.1)/.7)))**3)))) if i else h
        if i==0:
            o=lay([('WENN KI EIN',f('Oswald700',108),165,W),('BAUWERK WÄRE',f('Oswald700',108),290,W),('ChatGPT 2022 = Kölner Dom, 157 m',f('Montserrat600',46),438,O)],1)
        else:
            z='500 m, noch im Bau' if i==7 and t<GROW else (f'geplant {dz(500+int(508*(1-(1-min(1,(t-GROW)/1.4))**3)))} m' if i==7 else f'{dz(n)} m')
            nm=(m if 'mini' in m or '4o' in m else m.upper())
            o=lay([(nm,f('Oswald700',122),165,O),(b.upper(),f('Oswald700',64),318,W),(z if i==7 and t<GROW else z+'  ·  KI-Stand '+y,f('Montserrat600',42),408,W)],u,int((1-u)*26))
    else:
        u=min(1,(t-WIDE-.35)/.3)
        o=lay([('VIER JAHRE.',f('Oswald700',140),165,W),('Vom Kölner Dom zum 1.000-Meter-Turm',f('Montserrat600',42),342,O),('Höhe = Punktzahl im KI-Index von Epoch AI, in Meter umgerechnet',f('Montserrat600',27),420,W)],u,int((1-u)*26))
    o.save(f'ov/{fr+1:04d}.png',compress_level=1)
