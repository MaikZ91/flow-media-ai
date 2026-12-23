import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=13.5;n=int(sr*D);rng=np.random.default_rng(3);fx=np.zeros((n+4*sr,2))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bandpass',fs=sr,output='sos'),x)
def put(x,t,g,p=0): i=int(max(0,t)*sr);x=x[:len(fx)-i];fx[i:i+len(x),0]+=x*g*(1-p*.6);fx[i:i+len(x),1]+=x*g*(1+p*.6)
T=lambda l:np.arange(int(l*sr))/sr
def boom(f,l,d): t=T(l);return np.sin(2*np.pi*(f*t+2.2*(1-np.exp(-t*16))))*np.exp(-t*d)+bp(rng.normal(0,1,len(t)),50,700)*np.exp(-t*11)*.6
def stone(l): t=T(l);x=bp(rng.normal(0,1,len(t)),70,1100)*(1+.8*np.sign(np.sin(2*np.pi*23*t+4*np.sin(9*t))));return x*np.sin(np.pi*np.minimum(1,t/l))**.6
def ch(fs,l,a,r):
    t=T(l);e=np.minimum(1,t/a)*np.minimum(1,(l-t)/r);return sum(np.sin(2*np.pi*f*k*t+rng.uniform(0,6)+.3*np.sin(2*np.pi*.2*t*k))/k**1.6 for f in fs for k in(.997,1.003,2,3,4))*e/len(fs)
# dark drone, heartbeat of the light, impact at the dead end
put(ch([55,82.4,110],6.4,.05,1.5),0,.28)
for t in(0.0,.62,1.24,1.86): put(boom(50,.5,9),t,.55);put(boom(46,.45,11),t+.19,.32)
put(boom(38,2.4,2.0),2.62,1.0)
t=T(2.6);put(bp(rng.normal(0,1,len(t)),200,1800)*np.sin(np.pi*t/2.6)**2,3.0,.42);t=T(.9);put(bp(rng.normal(0,1,len(t)),800,8000)*(t/.9)**3,5.2,.3)
# five days: five stone hits, chord climbs every time
C=[[110,164.8,220,261.6],[130.8,196,261.6,329.6],[146.8,220,293.7,349.2],[164.8,246.9,329.6,392],[174.6,261.6,349.2,440]]
for i in range(5):
    a=6.0+i*.8;put(boom(44+2*i,1.4,3.4),a+.1,.95);put(stone(.62),a+.08,.36);put(ch(C[i],.95,.04,.25),a+.08,.26+.05*i)
    for j,f in enumerate(C[i][1:]): t=T(.9);put(np.sin(2*np.pi*f*4*t)*np.exp(-t*7),a+.1+j*.09,.07,(-1)**j)
t=T(.6);put(bp(rng.normal(0,1,len(t)),600,9000)*(t/.6)**3,9.6,.34)
F=10.2;put(boom(33,3.2,1.1),F,1.15);put(ch([65.4,130.8,196,261.6,329.6,392,523.2],3.3,.12,1.6),F,.75)
for j in range(26): t=T(.5);put(np.sin(2*np.pi*rng.choice([1046.5,1318.5,1568,2093])*t)*np.exp(-t*12),F+.05+j*.035,.035,rng.uniform(-1,1))
ir=rng.normal(0,1,(int(sr*2.2),2))*np.exp(-np.arange(int(sr*2.2))/sr*2.8)[:,None];ir=bp(ir.T,180,5000).T;ir/=np.sqrt((ir**2).sum(0))
y=(fx+.38*np.stack([fftconvolve(fx[:,c],ir[:,c])[:len(fx)] for c in(0,1)],1))[:n];y[-int(.8*sr):]*=np.linspace(1,0,int(.8*sr))[:,None]
y=np.tanh(y/np.percentile(abs(y),99.8)*1.15)*.84;wavfile.write('ton.wav',sr,(y*32767).astype(np.int16))
