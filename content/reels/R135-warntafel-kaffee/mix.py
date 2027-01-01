import numpy as np,subprocess,wave
SR=48000;D=15.0;N=int(D*SR);H=2.92;C1=6.8;C2=9.44
def ld(f,ss=0,t=None,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
out=np.zeros(N)
def put(a,t,g=1):
    i=int(t*SR);a=a[:N-i];out[i:i+len(a)]+=a*g
def fade(s,n=.012):
    n=int(n*SR);s=s.copy();s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);return s
def rms(x): return np.sqrt((x[np.abs(x)>.03]**2).mean())
a=ld('ansage.wav')[:int(3.0*SR)];m=ld('maik.wav');m=np.concatenate([fade(m[int(.2*SR):int(C1*SR)]),fade(m[int(C2*SR):])])
a*=.17/rms(a);m*=.17/rms(m)
put(fade(a),0);put(m,H)
k=np.arange(int(.9*SR))/SR;put(.06*np.sin(2*np.pi*np.where((k%.5)<.25,880,660)*k),0)
k=np.arange(int(.22*SR))/SR;th=np.sin(2*np.pi*(55*k+22*np.exp(-k*28)/28*6))*np.exp(-k*17)
for t,g in((H-.08,.5),(H+4.3,.3),(H+C1-.2,.35),(H+C1-.2+13.04-C2,.35)): put(th,t,g)
mu=ld('/home/user/flow-media-ai/content/musik/eigene/mz9_independence-2-1.m4a',36.41-H,D,'loudnorm=I=-16,aresample=48000')
# ein durchgehendes Stueck, nur die Lautstaerke aendert sich: leise unter der Ansage, weich auf, am Ende etwas lauter, dann aus
T=np.arange(len(mu))/SR;mu*=np.interp(T,[0,.25,2.3,3.3,12.6,13.3,14.0,14.98],[0,.10,.10,.26,.26,.42,.42,0]);put(mu,0)
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out/np.abs(out).max()*.9,-1,1)*32767).astype(np.int16).tobytes())
