# Reel R092: komplett von Claude Opus 5.6 programmiert (Partikel, Kamera, Licht, Schnitt).
import os
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
import numpy as np,cv2,sys
cv2.setNumThreads(1)
from multiprocessing import get_context
W,H,FPS,N=1080,1920,30,210000
BAR=60/123.9*4
T0=[0,1,2,3,5,6.5,8,9]                     # Szenenstart in Takten
DUR=9*BAR; F=int(DUR*FPS)
here=os.path.dirname(os.path.abspath(__file__)); TMP=sys.argv[1]
rng=np.random.default_rng(56)
WEISS=np.array([1,.97,.93]);BLAU=np.array([.20,.38,1.35]);GRAU=np.array([.5,.5,.52])
def punkte(maske,farbe,tiefe=0,licht=None):
    p=np.maximum(maske.astype(np.float64).ravel(),0);p/=p.sum()
    i=rng.choice(p.size,N,p=p);y,x=np.divmod(i,W)
    P=np.stack([x+rng.random(N)-W/2,y+rng.random(N)-H/2,rng.uniform(-.5,.5,N)*tiefe],1)
    C=(farbe.reshape(-1,3)[i] if farbe.ndim==3 else np.tile(farbe,(N,1))).copy()
    return P,C
def text(zeilen,groesse,y,datei,x=None,abstand=1.0):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('L',(W,H));d=ImageDraw.Draw(im);f=ImageFont.truetype(datei,groesse)
    try:f.set_variation_by_axes([700])
    except Exception:pass
    for k,z in enumerate(zeilen):
        d.text(((W-d.textlength(z,f))/2 if x is None else x,y+k*groesse*abstand),z,255,f)
    return np.array(im)/255.
def gesicht():
    a=cv2.imread(here+'/maik.jpg',0)[70:628,470:920]/255.
    a=cv2.resize(a,(860,1066),interpolation=cv2.INTER_CUBIC);a=np.clip(a-.05,0,1)
    m=np.zeros((H,W));m[200:1266,150:1010]=a**1.15
    fade=np.clip((1266-np.arange(H))/220,0,1)[:,None];m=m*fade
    P,C=punkte(m**.8,WEISS)
    v=m[(P[:,1]+H/2).astype(int).clip(0,H-1),(P[:,0]+W/2).astype(int).clip(0,W-1)]
    P[:,2]=(v-.35)*-170; C*=(.35+1.1*v)[:,None]
    return P,C
def teil(cx,cy,s,w,verbunden):
    m=np.zeros((H,W),np.uint8);h=s/2
    cv2.rectangle(m,(int(cx-h),int(cy-h)),(int(cx+h),int(cy+h)),255,-1)
    cv2.circle(m,(int(cx+h+s*.13),int(cy)),int(s*.17),255,-1)
    cv2.circle(m,(int(cx-h+s*.13),int(cy)),int(s*.19),0,-1)
    if w:m=cv2.warpAffine(m,cv2.getRotationMatrix2D((cx,cy),w,1),(W,H))
    kante=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((7,7)))
    return m/255.*.35+kante/255.*1.6
def puzzle():
    oben=sum(teil(x,y,125,w,0) for x,y,w in [(150,560,24),(335,660,-38),(520,545,70),(700,680,-15),(880,570,130)])
    unten=sum(teil(180+k*162,1090,156,0,1) for k in range(5))
    f=np.where((np.arange(H)<900)[:,None,None],GRAU,BLAU*1.25)*np.ones((H,W,1))
    return punkte(np.minimum(oben,1.9)*.8+np.minimum(unten,1.9),f,30)
def balken():
    m=np.zeros((H,W));b=1370
    h1,h2=int(31*12),int(56*12)
    m[b-h1:b,200:440]=.55;m[b-h2:b,620:860]=1
    for (y0,x0,x1) in((b-h1,200,440),(b-h2,620,860)):
        m[y0:b,x0:x0+6]=2;m[y0:b,x1-6:x1]=2;m[y0:y0+8,x0:x1]=3
    f=np.where((np.arange(W)<540)[None,:,None],GRAU,BLAU*1.25)*np.ones((H,W,1))
    return punkte(m,f,150)
OSW=os.environ['OSWALD'];MONO=os.environ['MONO']
def code():
    q=[z.rstrip() for z in open(__file__) if z.strip()][12:44]
    m=text([z[:46] for z in q],34,235,MONO,72,1.28);m[1190:]=0
    return punkte(m,WEISS*.95)
FORM=[gesicht(),code(),punkte(text(['5.6'],760,40,OSW),np.where((np.arange(W)<9999)[None,:,None],WEISS,WEISS)*np.ones((H,W,1)),110),puzzle(),balken(),
      punkte(text(['2×'],820,20,OSW),BLAU*1.25,110)]
FORM.append(FORM[0])
# Reihenfolge mischen, Gesicht am Anfang und Ende identisch (Loop)
d1=rng.random(N);ri=rng.normal(size=(N,3));ph=rng.random((N,3))*6.283
STERN=np.stack([rng.uniform(-900,900,1800),rng.uniform(-1500,1500,1800),rng.uniform(-300,1400,1800)],1)
def weich(x):x=np.clip(x,0,1);return x*x*x*(x*(x*6-15)+10)
def zustand(t):
    b=t/BAR;k=max(i for i in range(7) if T0[i]<=b+1e-9)
    P,C=FORM[k];P=P.copy();C=C.copy();u=0
    ue=.62                                          # Uebergang in Sekunden vor dem Schnitt
    ziel=T0[k+1]*BAR if k<6 else 1e9
    v=(t-(ziel-ue*.55))/ue; 
    if k>0 and t-T0[k]*BAR<ue*.45: k-=1;ziel=T0[k+1]*BAR;v=(t-(ziel-ue*.55))/ue;P,C=[a.copy() for a in FORM[k]]
    if v>0 and k<6:
        Q,G=FORM[k+1];e=weich(v*1.45-d1*.45)[:,None];berg=4*e*(1-e)
        r=np.linalg.norm(ri,axis=1,keepdims=True);w=berg*(210+130*np.sin(ph[:,:1]))
        P=P*(1-e)+Q*e+ri/r*w*[1.1,1.1,2.2]
        a=(berg[:,0]*1.0);x,y=P[:,0].copy(),P[:,1]+200
        P[:,0]=x*np.cos(a)-y*np.sin(a);P[:,1]=x*np.sin(a)+y*np.cos(a)-200
        C=C*(1-e)+G*e;C=C*(1+berg*.5)
    g=max(1-weich((t-1.35)/.5),weich((t-T0[6]*BAR+.1)/.6))
    if g>0:wind(P,C,t,g)
    P+=np.sin(ph+t*2.2*np.array([1,1.3,.8]))*[1.3,1.3,5]
    return P,C
def wind(P,C,t,staerke):                        # Partikel wehen staendig vom Hinterkopf weg
    los=(d1>.80)&(P[:,0]+60*ri[:,0]>20);q=((t/DUR*9+ph[los,0]/6.283)%1)[:,None]*staerke
    P[los]+=q*np.stack([300+260*ri[los,1]**2,-150+150*ri[los,2]+90*np.sin(q[:,0]*6+ph[los,1]),-500*np.abs(ri[los,0])],1)
    C[los]*=(1-q)**.7*1.5
def kamera(P,t):
    b=t/BAR;schlag=np.exp(-((b*4)%1)*5)
    yaw=.17*np.sin(2*np.pi*t/DUR*2+.9);zo=1+.035*schlag*(b>=2)+.05*np.sin(np.pi*np.clip(b,0,1))*(b<1)
    c,s=np.cos(yaw),np.sin(yaw);x=P[:,0]*c+P[:,2]*s;z=-P[:,0]*s+P[:,2]*c
    f=1500/np.maximum(1500+z,150)*zo
    return x*f+W/2,(P[:,1]+200)*f-200+H/2,f
def splat(buf,x,y,C):
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi
    for dx,dy,g in((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
        X,Y=xi+dx,yi+dy;ok=(X>=0)&(X<W)&(Y>=0)&(Y<H);i=(Y[ok]*W+X[ok])
        for c in range(3):buf[:,c]+=np.bincount(i,g[ok]*C[ok,c],W*H)
TXT=None
def bild(n):
    global TXT
    if TXT is None:TXT=[cv2.imread(f'{TMP}/t{i}.png',-1).astype(np.float32)/255 for i in range(7)]
    t=n/FPS;buf=np.zeros((W*H,3))
    for sub in (0,.5):                               # Bewegungsunschaerfe
        P,C=zustand(min(t+sub/FPS,DUR));x,y,f=kamera(P,t+sub/FPS);splat(buf,x,y,C*(f**2)[:,None]*.5)
    x,y,f=kamera(STERN,t);splat(buf,x,y,np.ones((len(x),3))*.8*f[:,None])
    I=(buf.reshape(H,W,3)[...,::-1]).astype(np.float32)
    k=cv2.resize(I,(W//4,H//4),interpolation=cv2.INTER_AREA)
    glow=cv2.resize(cv2.GaussianBlur(k,(0,0),3)*.55+cv2.GaussianBlur(k,(0,0),16)*.5,(W,H))
    b=t/BAR;blitz=sum(np.exp(-max(0,t-T0[i]*BAR)*9)*(t>=T0[i]*BAR) for i in range(2,7))
    I=1-np.exp(-(cv2.GaussianBlur(I,(0,0),.7)*1.25+glow*(1+.9*blitz))*1.15)
    I=I*.965+np.array([.05,.035,.03],np.float32)
    for i in range(7):                               # Texte
        a,e=T0[i]*BAR,T0[i+1]*BAR
        vor=1 if i==0 else np.clip((t-a+.02)/.16,0,1)
        nach=np.clip((e-.06-t)/.16,0,1) if i<6 else 1
        o=vor*nach
        if o<=0:continue
        L=TXT[i];s=1+.10*(1-vor)**2
        if s!=1:L=cv2.warpAffine(L,np.float32([[s,0,W/2*(1-s)],[0,s,1150*(1-s)]]),(W,H))
        al=L[...,3:]*o;unter=cv2.resize(cv2.GaussianBlur(cv2.resize(al,(W//8,H//8)),(0,0),7),(W,H))[...,None]
        I=I*(1-np.clip(unter*1.1,0,.62));I=I*(1-al)+L[...,:3]*al
    I+=np.random.default_rng(n).normal(0,.010,(H,W,1)).astype(np.float32)
    cv2.imwrite(f'{TMP}/f{n:04d}.jpg',np.clip(I*255,0,255).astype(np.uint8),[1,95])
if __name__=='__main__':
    L=[int(float(z)*FPS) for z in sys.argv[2].split(',')] if len(sys.argv)>2 else range(F)
    with get_context('spawn').Pool(os.cpu_count()) as p:list(p.imap_unordered(bild,L,2))
    print(F,'Bilder',round(DUR,2),'s')
