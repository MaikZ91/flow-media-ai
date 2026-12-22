import bpy,time,numpy as np,sys
NC,NR,S,W=60,100,.55,.5; T,H=.13,1.0
SEC=float(sys.argv[1]);FPS=30
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.render.fps=FPS
pos=[]
TREE=NC-1;LEAD=7
for j in range(LEAD): pos.append((0,-(TREE+LEAD-j)*S,-1))        # lead line
for j in range(TREE):                                            # fan 1..59
    n=j+1
    pos.append((0,-(TREE-j)*S,-2))
for r in range(NR):
    pos.append((0,r*S,r))
P=np.array(pos);N=len(P);print('steine',N)
bpy.ops.mesh.primitive_plane_add(size=400);bpy.ops.rigidbody.world_add();bpy.ops.rigidbody.object_add(type='PASSIVE')
g=bpy.context.object;g.rigid_body.friction=.9;g.rigid_body.collision_shape='BOX';g.scale=(1,1,1)
rw=s.rigidbody_world;rw.substeps_per_frame=60;rw.solver_iterations=12;rw.point_cache.frame_end=int(SEC*FPS)+5;s.frame_end=rw.point_cache.frame_end
s.gravity=(0,0,-float(sys.argv[2]))
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,50));o=bpy.context.object;o.scale=(W,T,H);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
bpy.ops.rigidbody.object_add();b=o.rigid_body;b.mass=.3;b.friction=.35;b.restitution=.02;b.collision_shape='BOX';b.use_margin=True;b.collision_margin=0.002;b.linear_damping=.04;b.angular_damping=.08
b.use_deactivation=True;b.use_start_deactivated=True
obs=[]
col=rw.collection
for i,(x,y,k) in enumerate(P):
    d=o.copy();d.location=(x,y,H/2+.002);s.collection.objects.link(d)
    if d.name not in col.objects: col.objects.link(d)
    obs.append(d)
bpy.data.objects.remove(o)
# ball, kinematic
R=.42;y0=P[0,1]-T/2-R
bpy.ops.mesh.primitive_uv_sphere_add(radius=R);q=bpy.context.object;bpy.ops.rigidbody.object_add();q.rigid_body.kinematic=True;q.rigid_body.collision_shape='SPHERE'
HIT=21
for f in range(1,HIT+9):
    y=y0+min(f-HIT,5)*.17 if f<=HIT+5 else y0+5*.17
    q.location=(0,y,R);q.rotation_euler=((-(y-y0)/R),0,0);q.keyframe_insert('location',frame=f);q.keyframe_insert('rotation_euler',frame=f)
for w in range(0): pass
F=int(SEC*FPS);M=np.zeros((F,N,7),np.float32);B=np.zeros((F,2),np.float32)
t=time.time()
for f in range(1,F+1):
    s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
    for i,d in enumerate(obs):
        m=d.matrix_world;l=m.translation;r=m.to_quaternion();M[f-1,i]=(l.x,l.y,l.z,r.w,r.x,r.y,r.z)
    B[f-1]=(q.matrix_world.translation.y,q.matrix_world.to_euler().x)
    if f%20==0:
        up=1-2*(M[f-1,:,4]**2+M[f-1,:,5]**2);print(f,round(time.time()-t),'gefallen',int((up<.8).sum()),'front y',round(float(P[up<.8,1].max(initial=-99)),1),flush=True)
np.savez('kette%s.npz'%sys.argv[2],M=M,P=P,B=B)
