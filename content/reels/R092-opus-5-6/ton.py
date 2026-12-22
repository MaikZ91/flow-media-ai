# Musik (Mixkit "Deep Urban") + selbst erzeugte Effekte, Drop liegt auf "5.6"
import numpy as np,subprocess,sys
SR=44100;BAR=60/123.9*4;D=9*BAR;n=int(D*SR);T0=[0,1,2,3,5,6.5,8]
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(15.47-2*BAR),'-t',str(D+.1),'-i',sys.argv[1],'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)[:n].astype(float)
m[:int(1.94*2*SR)]*=1.5
r=np.random.default_rng(1);fx=np.zeros(n+SR*4)
def add(t,s,g):
    i=int(t*SR)
    if i<0:s=s[-i:];i=0
    fx[i:i+len(s)]+=s*g
def boom(l=1.6):
    t=np.arange(int(l*SR))/SR;f=38+95*np.exp(-t*16);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.2)+r.normal(size=len(t))*np.exp(-t*30)*.35
def wusch(l,ende):
    k=int(l*SR);x=np.arange(k)/k;R=r.normal(size=k);X=np.fft.rfft(R);F=np.fft.rfftfreq(k,1/SR);o=np.zeros(k)
    for a,c in zip(np.linspace(0,1,9),np.geomspace(300,6000,9)):
        o+=np.fft.irfft(X*np.exp(-(np.log((F+1)/c)/.45)**2),k)*np.exp(-((x*(1/ende)-a)/.16)**2)
    return o/np.abs(o).max()*np.sin(np.pi*np.clip(x,0,1))**.7
add(0,boom(),.75)
for k in range(1,7):
    t=T0[k]*BAR;add(t-.5,wusch(.85,.75),.30)
    if k!=1:add(t,boom(1.2 if k!=2 else 2.2),.45 if k!=2 else .8)
add(2*BAR-1.7,wusch(1.7,1)*np.linspace(0,1,int(1.7*SR))**2,.45)
a=m*.62+fx[:n,None]*.7;a=np.tanh(a*1.15)/1.1
k=int(.05*SR);a[-k:]*=np.linspace(1,0,k)[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',sys.argv[2]],input=a.astype(np.float32).tobytes(),check=True)
