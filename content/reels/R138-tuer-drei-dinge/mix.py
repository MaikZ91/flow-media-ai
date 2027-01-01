import numpy as np,subprocess,wave
SR=48000;D=10.8;N=int(D*SR);H=2.7
def ld(f,ss=0,t=None,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
out=np.zeros(N)
def put(a,t,g=1):
    i=int(t*SR);a=a[:N-i];out[i:i+len(a)]+=a*g
def fade(s,n=.012):
    n=int(n*SR);s=s.copy();s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);return s
def rms(x): return np.sqrt((x[np.abs(x)>.03]**2).mean())
a=ld('/home/user/flow-media-ai/content/reels/R130-scheibe-kamera/R130.mp4',.3,2.76);m=ld('maik.wav');m=np.concatenate([fade(m[int(x*SR):int(y*SR)]) for x,y in [(2.1,4.72),(5.1,6.8),(9.44,11.35),(11.74,12.75)]])
a*=.62/np.abs(a).max();m*=.17/rms(m)
put(fade(a),0);put(m,H)
mu=ld('/home/user/flow-media-ai/content/musik/eigene/mz9_independence-2-1.m4a',36.36,D-H,'loudnorm=I=-16,aresample=48000')
# Original-Track als ein Stueck, gleiche Lautstaerke von Anfang bis Ende, keine Schlaege an den Bildwechseln
T=np.arange(len(mu))/SR;mu*=np.interp(T,[0,.02,7.3,8.08],[0,.26,.26,0]);put(mu,H);mu.astype(np.float32).tofile("mu.f32")
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out/np.abs(out).max()*.9,-1,1)*32767).astype(np.int16).tobytes())
