import numpy as np,subprocess,wave,json
SR=48000;H=1.85;C='/home/user/flow-media-ai/content/reels/'
def ld(f,ss=0,t=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
a=ld(C+'R107-cafe-ki-mitarbeiter/R107_KI-Mitarbeiter.mp4');L=int(H*SR);o=np.zeros(L+len(a))
# Maiks Stimme beginnt ueber der Szene und wird bis zum Schnitt (4,25 s) langsam lauter: kein Tonsprung
a*=np.interp(np.arange(len(a))/SR,[0,2.4],[.6,1])
s=ld(C+'R130-scheibe-kamera/R130.mp4',.6,4.4);e=np.array([np.abs(s[int(i*SR/5):int((i+1)*SR/5)]).max() for i in range(20)]);print('Szene Spitzen je 0,2s',e.round(2))
s*=.6/np.abs(s).max();f=int(.5*SR);s[-f:]*=np.linspace(1,0,f);k=int(1.85*SR);s[k:]*=.55;o[:len(s)]+=s
n=int(.03*SR);a[:n]*=np.linspace(0,1,n);o[L:]+=a
r=np.random.default_rng(3)
for x in json.load(open('tasten.json')):
    k=np.arange(int(.045*SR))/SR;q=r.standard_normal(len(k));t=(.13+.05*r.random())*(np.convolve(q,np.ones(5)/5,'same')*np.exp(-k*170)+.35*np.sin(2*np.pi*r.uniform(260,420)*k)*np.exp(-k*120));i=int(x*SR);o[i:i+len(t)]+=t
print('Spitze',np.abs(o).max(),'Laenge',len(o)/SR)
w=wave.open('ton.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o,-.97,.97)*32767).astype(np.int16).tobytes())
