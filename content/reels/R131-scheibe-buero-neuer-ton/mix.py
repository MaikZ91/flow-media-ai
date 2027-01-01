import numpy as np,subprocess,wave
SR=48000;D=14.8;N=int(D*SR);rng=np.random.default_rng(3)
def ld(f,ss=0,t=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy()
def rms(a,db): r=np.sqrt(np.mean(a[np.abs(a)>.01]**2)+1e-9);return a*10**(db/20)/r
def peak(a,p): return a*p/np.abs(a).max()
def room(a,wet,T=.35,lp=5200):
    n=int(T*SR);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/T);F=np.fft.rfft(ir);f=np.fft.rfftfreq(n,1/SR);ir=np.fft.irfft(F/(1+(f/2500)**2)*(f>180),n);ir/=np.sqrt((ir**2).sum());ir[:int(.006*SR)]=0
    L=len(a)+n;w=np.fft.irfft(np.fft.rfft(a,L)*np.fft.rfft(ir,L),L);o=w*wet;o[:len(a)]+=a;return o
out=np.zeros(N)
def put(a,t):
    i=int(t*SR);a=a[:max(0,N-i)];out[i:i+len(a)]+=a
V='atempo=1.2,highpass=f=130,lowpass=f=8500,afade=t=in:d=0.01'
S='ton/st/0.mp3'
for ss,t,at in [(0,.62,.02),(.92,1.56,.72),(2.48,.74,2.14),(3.48,1.45,2.9)]: put(room(rms(ld(S,ss,t,V),-24),.32),at)
put(room(rms(ld('ton/st/4.mp3',0,1.7,'highpass=f=150,lowpass=f=6500'),-25),.6,.45),9.55)
r=ld('ton/raum.mp3',5,11.2);r[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR));put(peak(r,.02),0)
put(room(peak(ld('ton/schritt.mp3',.15,4.45),.11),.3),0)
H=4.82
g=ld('ton/glas.mp3',.95,1.5);ip=int(np.argmax(np.abs(g)));print('glas',ip/SR);put(room(peak(g,.85),.3),H-ip/SR)
k=np.arange(int(.22*SR))/SR;put(.6*np.sin(2*np.pi*(62*k+18*np.exp(-k*30)/30))*np.exp(-k*17),H)
p=ld('ton/papier.mp3',0,1.2);put(room(peak(p,.4),.3),H+.12);put(room(peak(p,.22),.3),H+.75);put(room(peak(p,.1),.3),H+1.35)
q=ld('ton/quietsch.mp3',0,2.3,'afade=t=in:d=0.2,afade=t=out:st=2:d=0.3');put(room(peak(q,.11),.3),6.6)
m=ld('kind/m824.mp3',54.005,3.7,'afade=t=out:st=2.9:d=0.8');put(peak(m,.26),11.1)
w=wave.open('ton/neu.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-.98,.98)*32767).astype(np.int16).tobytes());print(np.abs(out).max())
