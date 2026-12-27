import sys,time,os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scene.py')).read().replace('__file__','"'+os.path.abspath(__file__)+'"'))
a=sys.argv[1:]; jobs=a[0].split(','); W=int(a[1]); H=int(a[2]); spp=int(a[3]); out=a[4]; mb=len(a)>5 and a[5]=='mb'
if len(a)>6: S.render.threads_mode='FIXED'; S.render.threads=int(a[6])
setup(W,H,spp,mb); os.makedirs(out,exist_ok=True)
for j in jobs:
    sh,r=j[0],j[1:]; f0,f1,st=([int(x) for x in r.split(':')]+[None,None])[:3] if ':' in r else (int(r),int(r)+1,1)
    for f in range(f0,f1,st or 1):
        p=f'{out}/{sh}{f:04d}.exr'
        if os.path.exists(p): continue
        t0=time.time()
        if mb:   # keyframes around the frame so that wheels, car and camera blur
            for o in (OPUS['root'],CO,*OPUS['wheels']): o.animation_data_clear()
            last={}
            for k in(0,1):
                state(sh,(f+k)/FPS)
                for o in (CO,):   # keep angles continuous, otherwise the blur spins by 360 degrees
                    e=o.rotation_euler.copy()
                    if k: e.make_compatible(last[o.name]); o.rotation_euler=e
                    last[o.name]=e.copy()
                for o in (OPUS['root'],CO,*OPUS['wheels']): o.keyframe_insert('location',frame=10+k); o.keyframe_insert('rotation_euler',frame=10+k)
            state(sh,f/FPS); S.frame_set(10)
        else: state(sh,f/FPS)
        S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FRAME',sh,f,round(time.time()-t0,1),flush=True)
