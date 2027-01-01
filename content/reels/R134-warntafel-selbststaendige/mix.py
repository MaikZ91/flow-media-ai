import numpy as np,subprocess,wave
SR=48000;D=13.6;N=int(D*SR)
def ld(f,ss=0,t=None,af='anull'):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy()
v=ld('voice.wav');v*=.8/np.abs(v).max()
def q(t,w=.09): # leiseste Stelle nahe t
    a=int((t-w)*SR);b=int((t+w)*SR);e=np.convolve(v[a:b]**2,np.ones(480)/480,'same');return (a+e.argmin())/SR
def seg(a,b):
    a,b=q(a),q(b);s=v[int(a*SR):int(b*SR)].copy();n=int(.012*SR);s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);print('Schnitt',round(a,3),round(b,3));return s
out=np.zeros(N)
def put(a,t,g=1):
    i=int(t*SR);a=a[:N-i];out[i:i+len(a)]+=a*g
put(seg(.06,3.03) if 0 else v[:int(q(3.03)*SR)],0)
B=seg(3.05,6.67);put(B,3.0);put(seg(9.16,9.53),3.0+len(B)/SR-.01)
put(seg(9.56,11.88),7.05);put(seg(13.98,16.25),9.5)
k=np.arange(int(.9*SR))/SR;put(.07*np.sin(2*np.pi*np.where((k%.5)<.25,880,660)*k),0)
k=np.arange(int(.22*SR))/SR;th=np.sin(2*np.pi*(55*k+22*np.exp(-k*28)/28*6))*np.exp(-k*17)
for t,g in((3.0,.5),(4.15,.5),(5.3,.6),(11.12,.45)): put(th,t,g)
m=ld('../sk/m4.mp3',91.889,10.6,'loudnorm=I=-16,aresample=48000,afade=t=in:d=0.1,afade=t=out:st=9.8:d=0.8');put(m,3.0,.24)
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out*.7,-1,1)*32767).astype(np.int16).tobytes());print(np.abs(out).max())
