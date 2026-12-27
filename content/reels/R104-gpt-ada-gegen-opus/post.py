import OpenEXR,numpy as np,cv2,sys,os
def load(p):
    im=mi=None
    with OpenEXR.File(p) as f:
        for q in f.parts:
            for k,v in q.channels.items():
                n=(q.name() or '')+'.'+k
                if 'Combined' in n and v.pixels.ndim==3: im=v.pixels.copy()
                if 'Mist' in n: mi=v.pixels.copy()
    return im[...,:3].astype(np.float32),(mi if mi.ndim==2 else mi[...,0]).astype(np.float32)
def tone(x):   # filmic curve with soft highlight desaturation
    x=np.maximum(x,0); l=x.max(-1,keepdims=True); d=np.clip((l-1.2)/9,0,1)**.8; x=x*(1-d*.75)+l*d*.75
    a,b,c,dd,e=2.51,.03,2.43,.59,.14; y=np.clip((x*(a*x+b))/(x*(c*x+dd)+e),0,1); return y**(1/2.2)
_r=np.random.default_rng(5); DROPS=[(_r.random(n),_r.random(n),_r.uniform(.8,1.25,n)) for n in (420,170,46)]
def rain(h,w,t,lum,amt=1.0,slant=.06):
    R=np.zeros((h,w),np.float32)
    for (x,y,v),L,th,sp,al in zip(DROPS,(.022,.045,.10),(1,1,2),(2.2,3.4,5.2),(.10,.13,.10)):
        yy=((y+t*sp*v)%1.15)-.1; xx=(x+slant*yy+t*.03)%1.0; lay=np.zeros((h,w),np.float32)
        for a,b,c in zip(xx,yy,v):
            cv2.line(lay,(int(a*w),int(b*h)),(int((a+slant*L*c*h/w)*w),int((b+L*c)*h)),1.0,max(1,round(th*w/1080)),cv2.LINE_AA)
        R+=cv2.GaussianBlur(lay,(0,0),max(.4,th*w/1500))*al
    return R*(.25+2.2*lum)*amt
def B(x,sx,sy=None):   # large blurs on a reduced image, same look, much faster
    sy=sx if sy is None else sy; k=max(1,min(16,int(min(sx,sy)/2.5))); h,w=x.shape[:2]
    if k<2: return cv2.GaussianBlur(x,(0,0),sigmaX=sx,sigmaY=sy)
    y=cv2.GaussianBlur(cv2.resize(x,(max(2,w//k),max(2,h//k)),interpolation=cv2.INTER_AREA),(0,0),sigmaX=sx/k,sigmaY=sy/k); return cv2.resize(y,(w,h),interpolation=cv2.INTER_LINEAR)
def grade(im,mi,t,size=None,exp=1.0,fog=.5,ra=1.0,seed=0):
    if size: im=np.maximum(cv2.resize(im,size,interpolation=cv2.INTER_LANCZOS4),0); mi=cv2.resize(mi,size,interpolation=cv2.INTER_LINEAR)
    h,w=im.shape[:2]; im=np.nan_to_num(im)*exp
    yy=np.linspace(0,1,h,dtype=np.float32)[:,None]
    n=cv2.resize(np.random.default_rng(2).random((7,5)).astype(np.float32),(w*2,h),interpolation=cv2.INTER_CUBIC); s=int(t*w*.03)%w; n=n[:,s:s+w]
    f=np.clip(np.clip(mi,0,1)**.62*fog*1.45*(.72+.5*n),0,.93); blur=B(im,w*.11)
    col=np.array([.030,.045,.064],np.float32)+blur*.55; im=im*(1-f[...,None])+col*f[...,None]
    hi=np.minimum(np.maximum(im-1.0,0),14)
    gl=sum(B(hi,w*k)*a for k,a in((.006,.10),(.022,.085),(.075,.07),(.18,.035)))
    an=cv2.resize(cv2.GaussianBlur(cv2.resize(hi,(w//12,h),interpolation=cv2.INTER_AREA),(0,0),sigmaX=w*.01,sigmaY=w*.0016),(w,h))*.05*np.array([.55,.75,1.2],np.float32)
    im=im+gl+an; lum=B(np.minimum(im.mean(-1),1.5),w*.02)
    im=im+rain(h,w,t,lum,ra)[...,None]*np.array([.8,.9,1],np.float32)
    y=tone(im*1.0); y=np.clip((y-.5)*1.06+.5,0,1)
    X=np.linspace(-1,1,w)[None]; Y=np.linspace(-1,1,h)[:,None]; y*= (1-.28*np.clip(X**2*.7+Y**2*.6,0,1.3))[...,None]
    g=np.random.default_rng(seed).normal(0,1,(h,w)).astype(np.float32); y=y+cv2.GaussianBlur(g,(0,0),.7)[...,None]*.017
    return (np.clip(y,0,1)*255).astype(np.uint8)[...,::-1]
if __name__=='__main__':
    o=[]
    for p in sys.argv[2:]:
        im,mi=load(p); o.append(grade(im,mi,1.0,(540,960)))
    cv2.imwrite(sys.argv[1],np.hstack(o))
