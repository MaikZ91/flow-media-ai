import numpy as np,subprocess,wave
SR=48000;D=19.2;N=int(D*SR);H=2.92;C1=8.83;C2=12.35
def ld(f,ss=0,t=None,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
out=np.zeros(N)
def put(a,t,g=1):
    i=int(t*SR);a=a[:N-i];out[i:i+len(a)]+=a*g
def fade(s,n=.012):
    n=int(n*SR);s=s.copy();s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);return s
def rms(x): return np.sqrt((x[np.abs(x)>.03]**2).mean())
a=ld('ansage.wav')[:int(3.0*SR)];m=ld('voice.wav');m=np.concatenate([fade(m[:int(C1*SR)]),fade(m[int(C2*SR):])])
a*=.17/rms(a);m*=.17/rms(m);put(fade(a),0);put(m,H)
k=np.arange(int(.9*SR))/SR;put(.04*np.sin(2*np.pi*np.where((k%.5)<.25,880,660)*k),0)
# Musik als ein durchgehendes Stueck, gleiche Lautstaerke, nur am Ende ausgeblendet
mu=ld('m468.mp3',69.18,D);mu*=.126/np.sqrt((mu**2).mean())
T=np.arange(len(mu))/SR;mu*=np.interp(T,[0,.05,18.3,19.18],[0,.26,.26,0]);put(mu,0)
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out/np.abs(out).max()*.9,-1,1)*32767).astype(np.int16).tobytes())
