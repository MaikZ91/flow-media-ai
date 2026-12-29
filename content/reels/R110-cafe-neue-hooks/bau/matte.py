import cv2,numpy as np,onnxruntime as o
s=o.InferenceSession('rvm.onnx');r=[np.zeros((1,1,1,1),np.float32)]*4;d=np.array([.25],np.float32)
seq=[1]*6+list(range(1,119))
for k,i in enumerate(seq):
  im=cv2.imread(f'../r107/v/{i:04d}.jpg');x=(im[:,:,::-1].transpose(2,0,1)[None]/255).astype(np.float32)
  f,p,*r=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':d})
  if k>=6: cv2.imwrite(f'm/{i:04d}.png',np.dstack([im,(p[0,0]*255).astype(np.uint8)]))
