import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000;D=15.0;n=int(sr*D);rng=np.random.default_rng(2);T0=[0,1.7,2.95,4.15,5.35,6.6,7.85,9.2];GROW=10.55
raw=subprocess.run('ffmpeg -v error -i m64.mp3 -f f32le -ac 2 -ar 48000 -'.split(),capture_output=True).stdout;m=np.frombuffer(raw,np.float32).reshape(-1,2)
h=2400;r=np.sqrt((m[:len(m)//h*h].reshape(-1,h,2)**2).mean((1,2)));w=20
j=[ (r[k:k+w].mean()/(r[k-w:k].mean()+1e-4),k) for k in range(440,560)];k=max(j)[1];drop=k*h/sr;print('drop',drop)
s=int((drop-GROW)*sr);y=m[s:s+n].copy()*.9
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bandpass',fs=sr,output='sos'),x)
fx=np.zeros((n+sr*3,2))
def put(x,t,g,p=0): i=int(max(0,t)*sr);fx[i:i+len(x),0]+=x*g*(1-p*.5);fx[i:i+len(x),1]+=x*g*(1+p*.5)
def boom(f,l,d): t=np.arange(int(l*sr))/sr;return np.sin(2*np.pi*(f*t+f*.09*(1-np.exp(-t*18))*1.2))*np.exp(-t*d)+bp(rng.normal(0,1,len(t)),60,900)*np.exp(-t*16)*.5
def whoosh(l,a,b): t=np.arange(int(l*sr))/sr;return bp(rng.normal(0,1,len(t)),a,b)*np.sin(np.pi*t/l)**2*1.1
put(boom(48,1.6,3),0,.7)
for i,t in enumerate(T0[1:],1):
    put(whoosh(.75,250+90*i,2600+500*i),t-.18,.30,(-1)**i*.7);put(boom(62-3.2*i,1.5,3.4-.2*i),t+.30,.55+.05*i)
t=np.arange(int(1.3*sr))/sr;u=t/t[-1];put(bp(rng.normal(0,1,len(t)),500,7000)*u**3,GROW-1.3,.30);put(np.sin(2*np.pi*np.cumsum(180+700*u**2)/sr)*u**2.5,GROW-1.3,.10)
put(boom(34,2.8,1.3),GROW,1.05);t=np.arange(int(1.5*sr))/sr;put(sum(np.sin(2*np.pi*f*t*(1+.25*t))*.12 for f in(440,660,880))*np.sin(np.pi*t/1.5)**1.5,GROW,.35)
y=y/np.sqrt((y**2).mean())*.13+fx[:n]*.55;y[-int(.7*sr):]*=np.linspace(1,0,int(.7*sr))[:,None]
y=np.tanh(y*1.25)*.85;wavfile.write('ton.wav',sr,(y*32767).astype(np.int16))
