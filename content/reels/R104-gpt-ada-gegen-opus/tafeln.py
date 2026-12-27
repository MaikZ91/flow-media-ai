from PIL import Image,ImageDraw,ImageFont
def F(s,w=700):
    f=ImageFont.truetype('Oswald.ttf',s)
    try:f.set_variation_by_axes([w])
    except Exception:pass
    return f
def plate(t,fn):
    im=Image.new('RGB',(1040,220),(236,236,232));d=ImageDraw.Draw(im)
    d.rounded_rectangle((6,6,1033,213),26,outline=(12,12,12),width=9)
    d.text((520,106),t,font=F(150),fill=(10,10,12),anchor='mm');im.save(fn)
plate('GPT-ADA','p_ada.png');plate('OPUS 5.6','p_opus.png')
im=Image.new('RGB',(1200,420),(238,238,234));d=ImageDraw.Draw(im)
d.rectangle((14,14,1185,405),outline=(190,20,16),width=20)
d.text((600,140),'ZUTRITT',font=F(130),fill=(190,20,16),anchor='mm')
d.text((600,290),'NUR MIT EINLADUNG',font=F(122),fill=(12,12,12),anchor='mm');im.save('p_sign.png')
im=Image.new('RGB',(1024,64),(235,235,230));d=ImageDraw.Draw(im)
for i in range(0,8,2):
    x=i*128;d.polygon([(x+30,0),(x+158,0),(x+128,64),(x,64)],fill=(196,16,14))
im.save('p_stripe.png')
