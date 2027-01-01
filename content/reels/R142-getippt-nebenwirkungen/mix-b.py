import numpy as np,subprocess,wave,json
SR=48000;H=6.99
def ld(f,ss=0,t=None):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
R='/home/user/flow-media-ai/content/reels/R107-cafe-ki-mitarbeiter/R107_KI-Mitarbeiter.mp4'
a=ld(R);tr=ld('/home/user/flow-media-ai/content/musik/eigene/mz9_independence-2-1.m4a')
# Stelle und Lautstaerke der Musik im Original bestimmen
x=a[int(13*SR):int(14.2*SR)]; lo=int((36.21+13-.4)*SR); y=tr[lo:lo+int(2*SR)+0]
n=len(x)+len(y);c=np.fft.irfft(np.fft.rfft(y,n)*np.conj(np.fft.rfft(x,n)),n)[:len(y)-len(x)]
k=int(np.argmax(np.abs(c)));seg=y[k:k+len(x)];g=float(x@seg/(seg@seg));r=float(x@seg/np.sqrt((x@x)*(seg@seg)))
start=(lo+k)/SR-13; print('Musikstart',round(start,3),'Gain',round(g,3),'Korrelation',round(r,3))
# Gain am Anfang (erste 0,15 s)
L=int(H*SR);N=L+len(a);out=np.zeros(N)
m=tr[int((start-H)*SR):int((start-H)*SR)+L]
print('Pegel davor',round(float(np.sqrt((m**2).mean())),3),'danach',round(float(np.sqrt((tr[int(start*SR):int(start*SR)+SR*5]**2).mean())),3))
T=np.arange(L)/SR; out[:L]+=m*g*np.interp(T,[0,.05,4,H],[0,.35,.45,1])
f=int(.03*SR);a[:f]*=np.linspace(0,1,f)
out[L:L+len(a)]+=a
ext=tr[int(start*SR):int(start*SR)+f]*g*np.linspace(1,0,f); out[L:L+f]+=ext
rng=np.random.default_rng(3)
for x in json.load(open('../tipp2/tasten.json')):
    k=np.arange(int(.045*SR))/SR;n=rng.standard_normal(len(k));t=(.10+.04*rng.random())*(np.convolve(n,np.ones(5)/5,'same')*np.exp(-k*170)+.35*np.sin(2*np.pi*rng.uniform(260,420)*k)*np.exp(-k*120))
    i=int(x*SR);out[i:i+len(t)]+=t
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes())
