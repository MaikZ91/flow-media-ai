from PIL import Image,ImageOps,ImageFilter
import numpy as np
im=Image.open('/home/user/flow-media-ai/content/posts/P-maik-cover/portrait.jpg').convert('L').crop((20,150,920,1650))
im=ImageOps.autocontrast(im,cutoff=(2,1)).resize((240,400)).filter(ImageFilter.UnsharpMask(6,120,0)).resize((60,100),Image.BOX)
g=(np.asarray(im)/255.)**.8
yy,xx=np.mgrid[0:100,0:60];g[(yy<34)&(xx>47+0*yy)&(xx>46+yy*.27)]*=.35;g[(yy<9)&(xx>28+yy*2.2)]*=.35;g[(yy<3)]*=.5
st=[0,.18,.38,.6,.8,1];c=np.array([(14,38,52),(16,78,88),(196,52,38),(240,128,44),(250,196,110),(255,240,214)])/255.
q=np.stack([np.interp(g,st,c[:,k]) for k in range(3)],-1)
np.save('rgb.npy',q);a=Image.fromarray((q*255).astype('uint8'))
b=Image.fromarray((np.stack([g*.95+.02]*3,-1)*255).clip(0,255).astype('uint8'))
W=Image.new('RGB',(1000,800));W.paste(a.resize((480,800),0),(0,0));W.paste(b.resize((480,800),0),(500,0));W.save('q.png')
