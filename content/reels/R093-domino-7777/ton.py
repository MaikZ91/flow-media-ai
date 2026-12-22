import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;rng=np.random.default_rng(1);DUR=10.0
D=np.load('kette110.npz');M=D['M'];P=D['P']
up=1-2*(M[:,:,4]**2+M[:,:,5]**2)
hit=np.array([np.argmax(up[:,i]<.93) for i in range(M.shape[1])])/30.
n=int(sr*DUR);L=np.zeros((n+sr,2))
def click(f,dec,ln=.09):
    t=np.arange(int(sr*ln))/sr
    s=sum(a*np.sin(2*np.pi*f*r*t+rng.uniform(0,6))*np.exp(-t*dec*d) for a,r,d in((1,1,1),(.6,2.71,1.7),(.35,5.15,2.6)))
    nz=rng.normal(0,1,len(t))*np.exp(-t*900)*.8
    return (s+nz)*np.minimum(1,t*4000)
bank=[click(f,rng.uniform(55,95)) for f in rng.uniform(900,2100,60)]
def put(s,t,g,pan):
    i=int(t*sr)
    if i<0 or i+len(s)>len(L): return
    L[i:i+len(s),0]+=s*g*np.sqrt((1-pan)/2);L[i:i+len(s),1]+=s*g*np.sqrt((1+pan)/2)
# lead: few loud clicks; fan and field: many, each quieter
for i,t in enumerate(hit): 
    if t<=0: continue
    t+=rng.uniform(-.004,.004); p=i/165
    f0=(1250 if i<7 else 760+620*p**1.5)*(1.0 if i%2 else 1.122)
    k=1 if i<7 else 5
    for q in range(k):
        x=0 if k==1 else (q/4*2-1)*min(1,i/60)
        put(click(f0*rng.uniform(.97,1.03),rng.uniform(60,85),.08),t+.010*abs(x)+rng.uniform(0,.003),(.75 if k==1 else .26)*(1.15 if i%4==0 else .85),x*.8)
    if i>=7: put(sosfilt(butter(2,[1800,5200],'bandpass',fs=sr,output='sos'),rng.normal(0,1,1900))*np.exp(-np.arange(1900)/420),t,.05+.10*p,rng.uniform(-.5,.5))
# steel ball rolling + hit
t=np.arange(int(.70*sr))/sr;r=sosfilt(butter(2,[90,520],'bandpass',fs=sr,output='sos'),rng.normal(0,1,len(t)))*(.6+.4*np.sin(2*np.pi*11*t))*np.minimum(1,.35+t/.6)*.55;put(r,0.0,.8,-.4)
t=np.arange(int(.5*sr))/sr;put(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for a,f,d in((.5,3120,16),(.35,4870,22),(.6,210,30))),.69,.55,-.2)
# rising swell while the picture appears, deep landing when last row lies
T1=hit.max()
t=np.arange(int((T1-2.6)*sr))/sr;u=t/t[-1]
sw=sum(np.sin(2*np.pi*np.cumsum(f*(1+.0*u))/sr) for f in(55.,82.4,110.,164.8))*u**2.2*.10
for p in(-.5,.5): put(sw,2.6,.8,p)
t=np.arange(int(2.6*sr))/sr
imp=np.sin(2*np.pi*(46*t+18*(1-np.exp(-t*14))/14*2))*np.exp(-t*2.6)*.95+sum(np.sin(2*np.pi*f*t)*np.exp(-t*1.5) for f in(220,277.2,329.6,440,554.4))*.055*np.minimum(1,t*30)
put(imp,T1+.05,.85,0)
ir=rng.normal(0,1,(int(sr*1.1),2))*np.exp(-np.arange(int(sr*1.1))/sr*5.5)[:,None];ir=sosfilt(butter(2,[250,6000],'bandpass',fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(L[:,c],ir[:,c])[:len(L)] for c in(0,1)],1)
y=(L+.28*wet)[:n];y[-int(.35*sr):]*=np.linspace(1,0,int(.35*sr))[:,None]
y=np.tanh(y/np.percentile(abs(y),99.9)*.62)*.9
wavfile.write('ton.wav',sr,(y*32767).astype(np.int16));print('letzter Stein',T1)
