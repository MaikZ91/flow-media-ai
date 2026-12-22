import bpy,sys,os,time,math,numpy as np
from mathutils import Vector,Matrix
a=sys.argv;OUT=a[1];SC=int(a[2]);SPP=int(a[3]);FR=[int(x) for x in a[4].split(',')] if ',' in a[4] or a[4].isdigit() else list(range(*[int(x) for x in a[4].split(':')]))
os.makedirs(OUT,exist_ok=True)
D=np.load('kette110.npz');M=D['M'];P1=D['P'];B=D['B'];rgb=np.load('rgb.npy')
NC,NR,S,W,T,H=60,100,.55,.5,.13,1.0;TREE=59;LEAD=7;rng=np.random.default_rng(4)
X=[];ROW=[];C=[]
for j in range(LEAD): X.append(0);ROW.append(j);C.append((.93,.30,.10))
for j in range(TREE):
    for c in range(j+1): X.append((c-j/2)*S);ROW.append(LEAD+j);k=j/58;C.append((.93-.12*k,.30-.14*k+.22*((c+j)%2),.10))
for r in range(NR):
    for c in range(NC): X.append(-(c-(NC-1)/2)*S);ROW.append(LEAD+TREE+r);C.append(tuple(rgb[r,c]))
X=np.array(X);ROW=np.array(ROW);C=np.array(C);C=np.clip(C.mean(1,keepdims=True)+(C-C.mean(1,keepdims=True))*1.3,0.01,1);C=np.where(C<=.04045,C/12.92,((C+.055)/1.055)**2.4)
kn=np.convolve(rng.normal(0,1,90),np.ones(5)/5,'same');OFF=3.5*(abs(X)/16)**2+.9*np.interp(X,np.linspace(-20,20,90),kn)
JR=rng.normal(0,.008,len(X))
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
def mat(n,c=None,r=.35,m=0,coat=0,noise=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;t=x.node_tree;b=[k for k in t.nodes if k.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    if c is None: o=t.nodes.new('ShaderNodeObjectInfo');t.links.new(o.outputs['Color'],b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value=(*c,1)
    return x
bpy.ops.mesh.primitive_plane_add(size=900);bpy.context.object.data.materials.append(mat('tisch',(.006,.06,.08),.5))
bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(W,T,H);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
b=o.modifiers.new('b','BEVEL');b.width=.022;b.segments=2;bpy.ops.object.modifier_apply(modifier='b')
me=o.data;me.materials.append(mat('weiss',(.86,.82,.74),.32,0,.4));me.materials.append(mat('farbe',None,.4,0,.25))
for p in me.polygons:
    p.material_index=1 if p.normal.y<-.9 else 0
    p.use_smooth=False
bpy.data.objects.remove(o)
col=bpy.data.collections.new('d');s.collection.children.link(col);obs=[]
for i in range(len(X)):
    d=bpy.data.objects.new('d%d'%i,me);d.rotation_mode='QUATERNION';d.color=(*C[i],1);col.objects.link(d);obs.append(d)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.42,segments=96,ring_count=48);bpy.ops.object.shade_smooth();ball=bpy.context.object;ball.data.materials.append(mat('stahl',(.95,.93,.9),.04,1))
def area(loc,to,e,sz,c):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=c;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o);return o
sun=bpy.data.lights.new('s','SUN');sun.energy=5.6;sun.angle=.05;sun.color=(1,.88,.74);so=bpy.data.objects.new('s',sun);so.rotation_euler=(Vector((.95,-.42,-.95))).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(so)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];bg.inputs[1].default_value=.32
tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0])
cr.color_ramp.elements[0].color=(.02,.10,.13,1);cr.color_ramp.elements[1].color=(.75,.85,1,1);cr.color_ramp.elements[1].position=.8
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_end=500
#  frame, cam xyz, look xyz, lens, fstop
K=np.array([[1,3.9,-35.4,1.0, 0,-38.6,.55,34,.45],[22,3.6,-33.2,1.3, 0,-36.2,.6,40,.4],[44,3.4,-19.5,3.0, 0,-28.5,.4,40,.5],[70,5.5,-1,6.5, 0,-14,0,36,1.0],
[105,6,24,11, 0,5,0,34,3],[140,3,44,27, 0,20,0,38,8],[175,0,40,58, 0,26.5,0,46,20],[205,0,27.4,79, 0,27.2,0,50,40],[300,0,27.3,75, 0,27.2,0,50,40]],float)
def path(f):
    t=K[:,0];i=int(np.clip(np.searchsorted(t,f)-1,0,len(t)-2));g=np.gradient(K[:,1:],t,axis=0);g[0]=g[-1]*0;g[-1]=(K[-1,1:]-K[-2,1:])/(t[-1]-t[-2]);g[-2]=g[-1]
    h=t[i+1]-t[i];u=np.clip((f-t[i])/h,0,1);return (2*u**3-3*u**2+1)*K[i,1:]+(u**3-2*u*u+u)*h*g[i]+(3*u*u-2*u**3)*K[i+1,1:]+(u**3-u*u)*h*g[i+1]
s.render.engine='CYCLES';c=s.cycles;c.samples=SPP;c.use_denoising=True;c.max_bounces=4;c.diffuse_bounces=1;c.glossy_bounces=2;c.adaptive_threshold=.04
s.render.use_persistent_data=True;s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=SC;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - High Contrast';s.view_settings.exposure=.3
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
loc=np.zeros((len(X),3));N=M.shape[0]
for f in FR:
    fn=f'{OUT}/{f:04d}.jpg'
    if os.path.exists(fn): continue
    t0=time.time();q=np.clip(f-1-OFF,0,N-1.001);i0=q.astype(int);u=(q-i0)[:,None];m=M[i0,ROW]*(1-u)+M[i0+1,ROW]*u
    m[:,0]=X;m[:,0]+=0;R=m[:,3:]/np.linalg.norm(m[:,3:],axis=1)[:,None]
    fall=np.clip(1-2*(R[:,1]**2),0,1);R[:,3]+=JR*(1-fall);R/=np.linalg.norm(R,axis=1)[:,None]
    loc=m[:,:3]
    for d,l,r in zip(obs,loc,R): d.location=l;d.rotation_quaternion=r
    by=B[min(f,N)-1];ball.location=(0,by[0],.42);ball.rotation_euler=(by[1],0,0)
    k=path(f);p=Vector(k[:3]);l=Vector(k[3:6]);fw=(l-p).normalized();b=np.clip((f-40)/80,0,1);hint=Vector((0,-b,1-.0*b));up=(hint-fw*hint.dot(fw)).normalized();ri=fw.cross(up)
    co.matrix_world=Matrix.LocRotScale(p,Matrix((ri,up,-fw)).transposed(),None);cam.lens=k[6];cam.dof.focus_distance=(l-p).length;cam.dof.aperture_fstop=k[7]
    s.render.filepath=fn;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t0,1),flush=True)
