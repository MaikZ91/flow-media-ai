import numpy as np,subprocess,wave
SR=48000;D=13.4;N=int(D*SR);H=3.4
def ld(f,ss=0,t=None,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
out=np.zeros(N)
def put(a,t,g=1):
    i=int(t*SR);a=a[:N-i];out[i:i+len(a)]+=a*g
def fade(s,n=.012):
    n=int(n*SR);s=s.copy();s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);return s
def rms(x): return np.sqrt((x[np.abs(x)>.03]**2).mean())
m=ld('maik.wav');m=np.concatenate([fade(m[int(x*SR):int(y*SR)]) for x,y in [(.2,4.72),(5.1,6.8),(9.44,11.35),(11.74,12.75)]])
m*=.17/rms(m)
rng=np.random.default_rng(3)
def stempel(g=1,tief=1):
    k=np.arange(int(.22*SR))/SR
    return g*(.75*np.sin(2*np.pi*(95*tief)*k*(1-.9*k))*np.exp(-k*26)+.5*np.convolve(rng.standard_normal(len(k)),np.ones(9)/9,'same')*np.exp(-k*85))
def taste(g,f):
    k=np.arange(int(.045*SR))/SR;n=rng.standard_normal(len(k));return g*(np.convolve(n,np.ones(5)/5,'same')*np.exp(-k*170)+.35*np.sin(2*np.pi*f*k)*np.exp(-k*120))
for i in range(8,34): put(taste(.2+.08*rng.random(),rng.uniform(260,420)),max(0,(i-8)/22+rng.uniform(0,.012)))
for i in range(27): put(taste(.2+.08*rng.random(),rng.uniform(260,420)),1.62+i/26+rng.uniform(0,.012))
put(m,H)
mu=ld('/home/user/flow-media-ai/content/musik/eigene/mz9_independence-2-1.m4a',36.36,D-H,'loudnorm=I=-16,aresample=48000')
# Original-Track als ein Stueck, gleiche Lautstaerke von Anfang bis Ende, keine Schlaege an den Bildwechseln
T=np.arange(len(mu))/SR;mu*=np.interp(T,[0,.02,9.0,9.95],[0,.26,.26,0]);put(mu,H);mu.astype(np.float32).tofile("mu.f32")
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out/np.abs(out).max()*.9,-1,1)*32767).astype(np.int16).tobytes())
