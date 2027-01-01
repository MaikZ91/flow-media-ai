import numpy as np,subprocess,wave
SR=48000;D=11.6;N=int(D*SR);rng=np.random.default_rng(5)
def ld(f,ss=0,t=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy()
def pk(a,p): return a*p/np.abs(a).max()
def on(a,p): i=np.argmax(np.abs(a)>p*np.abs(a).max());return a[i:]
def room(a,wet,T=.4):
    n=int(T*SR);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/T);ir/=np.sqrt((ir**2).sum());L=len(a)+n
    o=np.fft.irfft(np.fft.rfft(a,L)*np.fft.rfft(ir,L),L)*wet;o[:len(a)]+=a;return o
out=np.zeros(N)
def put(a,t): i=int(t*SR);a=a[:max(0,N-i)];out[i:i+len(a)]+=a
put(pk(ld('../kind/m840.mp3',19.057,2.28,'afade=t=out:st=2.22:d=0.06'),.3),0)
l=on(ld('lauf.mp3',0,6),.25)[:int(2.25*SR)];put(room(pk(l,.3),.2),.0)
H=2.3
put(room(pk(on(ld('glas.mp3',.8,1.6),.2),.9),.35),H)
k=np.arange(int(.25*SR))/SR;put(.65*np.sin(2*np.pi*(60*k+18*np.exp(-k*30)/30))*np.exp(-k*15),H)
p=ld('papier.mp3');put(room(pk(p,.42),.3),H+.15);put(room(pk(p,.25),.3),H+.9);put(room(pk(p,.16),.3),H+1.9)
c=pk(on(ld('klick.mp3'),.15),.3)
for t in (3.2,4.1,6.0): put(c,t)
put(pk(ld('../kind/m840.mp3',19.057,3.5,'afade=t=out:st=2.7:d=0.8'),.34),8.1)
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());print(np.abs(out).max())
