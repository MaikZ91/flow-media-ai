import numpy as np,subprocess
sr=48000;N=int(14.9*sr);r=np.random.default_rng(3);t=np.arange(N)/sr
def band(lo,hi):
  X=np.fft.rfft(r.standard_normal(N));f=np.fft.rfftfreq(N,1/sr);X*=np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))/np.log(hi/lo)*2)**2);x=np.fft.irfft(X,N);return x/np.std(x)
w,p=band(250,1400),band(1800,7000)
env=np.where(t<1.12,1,np.clip(1-(t-1.12)/.35,0,1))**1.5*np.clip(t/.01,0,1)
o=np.zeros((N,2))
for c,s in((0,0),(1,3.14)):
  o[:,c]+=w*env*(.05+.035*np.sin(2*np.pi*1.5*t+s))
  # Papierflattern: kurze Knister-Impulse
  fl=np.zeros(N)
  for k in np.sort(r.uniform(0,1.35,46)):
    i=int(k*sr);L=int(r.uniform(.012,.045)*sr);fl[i:i+L]+=np.hanning(L)*r.uniform(.3,1)
  o[:,c]+=p*fl*.075*np.clip(env*1.3,0,1)
for i in range(4): # Blaetter landen in den Karten
  a=2.42+i*.27
  g=np.exp(-((t-a-.2)/.085)**2);o+=(w*g*.05+p*g*.03)[:,None]
  j=int((a+.36)*sr);L=int(.05*sr);o[j:j+L]+=(np.exp(-np.arange(L)/(.008*sr))*np.sin(2*np.pi*190*np.arange(L)/sr)*.22+p[j:j+L]*np.exp(-np.arange(L)/(.006*sr))*.05)[:,None]
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - sfx.wav',shell=True,input=o.astype(np.float32).tobytes())
