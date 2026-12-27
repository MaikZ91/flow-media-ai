import cv2,numpy as np,sys,os
from post import load
def lum(x): return (np.clip(x/(x+.35),0,1).mean(-1)*255).astype(np.uint8)
def mid(a,b):
    (ia,ma),(ib,mb)=a,b; ga,gb=lum(ia),lum(ib); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0)
    f=d.calc(ga,gb,None); r=d.calc(gb,ga,None); h,w=ga.shape; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    W=lambda x,q:cv2.remap(x,X-q[...,0]*.5,Y-q[...,1]*.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    A,B=W(ia,f),W(ib,r); return np.maximum((A+B)/2,0),(W(ma,f)+W(mb,r))/2
