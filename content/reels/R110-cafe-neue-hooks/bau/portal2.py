import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
R=lambda p,f=1:cv2.imread(p,f).astype(np.float32)
T=[R(f't/h{i:02d}.png',-1) for i in range(14)];TV=R('t/v13.png',-1)
real=R('ende.png');Y,X=np.mgrid[0:1920,0:1080].astype(np.float32)
def lay(im,l):a=l[:,:,3:]/255;return im*(1-a)+l[:,:,:3]*a
H=[f'h/{i+1:03d}.png' for i in range(5,28)] # Karte -> Hologramm, 24 Bilder
C=[f'c/{i+1:03d}.png' for i in list(range(7,36,2))+[37,39,41]] # Flug in den Chip, 18 Bilder
# Chip-Fenster: Breite, Hoehe, Mitte y (geht vom leuchtenden Chip auf Vollbild)
W=[(430,470,965),(570,640,964),(760,880,962),(1000,1240,960),(1290,1750,960),(1750,2600,960)];CF=[43,44,45,46,47,48]
def sd(w,h,cy,r):
  qx=np.abs(X-540)-w/2+r;qy=np.abs(Y-cy)-h/2+r;return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
def one(i):
  if i<len(H)+len(C): f=R((H+C)[i])
  else:
    k=i-len(H)-len(C);w,h,cy=W[k];f=R(f'c/{CF[k]+1:03d}.png');d=sd(w,h,cy,60)
    s=min(1,max(w/1080,.5));u=(s-.5)/.5;ty=(cy-.08*h)*(1-u)+560*u;M=np.float32([[s,0,540-s*570+30*u],[0,s,ty-s*560]])
    ins=cv2.warpAffine(real,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    m=np.clip(.5-d/6,0,1)[:,:,None];glow=(np.exp(-np.abs(d)/16)*1.1+np.exp(-np.abs(d)/70)*.55)[:,:,None]*np.float32([255,215,150])
    wash=[.55,.38,.24,.13,.06,.02][k];ins=ins*(1-wash)+np.float32([255,235,205])*wash
    f=f*(1-m)+ins*m+glow*(1 if k<4 else .5)
  cv2.imwrite(f'q2/{i:03d}.png',np.clip(lay(np.clip(f,0,255),T[min(i,13)] if i<41 else TV*min(1,(i-40)/6)+T[13]*(1-min(1,(i-40)/6))),0,255).astype(np.uint8));return i
n=len(H)+len(C)+6
with TP(4) as p:list(p.map(one,range(n)))
print(n,n/30)
g=[cv2.resize(cv2.imread(f'q2/{i:03d}.png'),(270,480)) for i in (0,7,13,20,27,32,36,40,41,42,43,44,45,46)];cv2.imwrite('q2.jpg',np.vstack([np.hstack(g[:7]),np.hstack(g[7:])]))
