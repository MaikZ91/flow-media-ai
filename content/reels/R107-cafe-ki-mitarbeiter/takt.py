import sys,subprocess,numpy as np
f,lo,hi,b0=sys.argv[1],*map(float,sys.argv[2:5])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','11025','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
h=110;n=len(x)//h-10;e=np.array([np.abs(np.fft.rfft(x[i*h:i*h+1024]*np.hanning(len(x[i*h:i*h+1024])))).sum() for i in range(n)]);o=np.maximum(0,np.diff(np.log(e+1e-3)))
o=np.convolve(o,np.ones(3)/3,'same');r=np.array([e[max(0,i-50):i+50].mean() for i in range(n)])
best=(0,)
for b in np.arange(b0*.98,b0*1.02,.0005):
  for s in np.arange(lo,hi,.01):
    g=((s+9.42%b+np.arange(int(14/b))*b)/.009977).astype(int);g=g[g<len(o)];v=o[g].mean()*(r[int(s*100.2):int((s+14.9)*100.2)].mean()/r.max())**.7
    if v>best[0]:best=(v,s,b)
print('%.3f %.4f'%best[1:])
