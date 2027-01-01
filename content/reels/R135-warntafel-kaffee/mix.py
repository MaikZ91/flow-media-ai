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
k=np.arange(int(.9*SR))/SR;put(.04*np.sin(2*np.pi*np.where((k%.5)<.25,880,660)*k),0)
mu=ld('/home/user/flow-media-ai/content/musik/eigene/mz9_independence-2-1.m4a',36.36,D,'loudnorm=I=-16,aresample=48000')
# Original-Track als ein Stueck, gleiche Lautstaerke von Anfang bis Ende, keine Schlaege an den Bildwechseln
T=np.arange(len(mu))/SR;mu*=np.interp(T,[0,.05,14.2,14.98],[0,.26,.26,0]);put(mu,0);mu.astype(np.float32).tofile("mu.f32")
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out/np.abs(out).max()*.9,-1,1)*32767).astype(np.int16).tobytes())
