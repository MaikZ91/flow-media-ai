import sys,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
from bau import *
import json
a=sys.argv;OUT=a[1];SC=int(a[2]);SPP=int(a[3]);FR=[int(x) for x in a[4].split(',')] if ',' in a[4] or a[4].isdigit() else list(range(*[int(x) for x in a[4].split(':')]))
os.makedirs(OUT,exist_ok=True);s=bpy.context.scene;FPS=24
HT=[157.4,330,368,443,632,678.9,829.8,1008]
X=[0,150,270,395,545,720,910,1130]
obs=[];z0=time.time()
for i,f in enumerate((dom,eiffel,fernseh,empire,shanghai,merdeka,khalifa,jeddah)):
    o=f();o=o if isinstance(o,tuple) else (o,)
    for q in o: q.location.x=X[i]
    obs.append(o)
obs[1][0].rotation_euler.z=.5;obs[0][0].rotation_euler.z=-.45;obs[3][0].rotation_euler.z=.4;obs[5][0].rotation_euler.z=.3
# ground: dark wet surface
me=bpy.data.meshes.new('w');me.from_pydata([(-30000,-30000,0),(30000,-30000,0),(30000,30000,0),(-30000,30000,0)],[],[(0,1,2,3)]);wa=bpy.data.objects.new('w',me);s.collection.objects.link(wa)
m=mat('wasser',(.008,.014,.03),.09,0,fog=1.0);me.materials.append(m);t=m.node_tree;n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.03;n.inputs['Detail'].default_value=3;g=t.nodes.new('ShaderNodeNewGeometry');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35,1.6,1);t.links.new(g.outputs['Position'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector']);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.22;bu.inputs['Distance'].default_value=3;t.links.new(n.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],P(m).inputs['Normal'])
# plinths with light edge
pl=G()
for x,h in zip(X,HT):
    r=[62,72,50,76,66,76,72,84][X.index(x)];pl.cone(x,0,[(0,r),(2.5,r)],0,64);pl.cone(x,0,[(1.2,r+.5),(2.2,r+.5)],1,64)
    for k in range(26):
        q=2*pi*k/26;pl.box(x+(r-4)*math.cos(q),(r-4)*math.sin(q),2.5,.5,.5,7,0);pl.box(x+(r-4)*math.cos(q),(r-4)*math.sin(q),9.5,1.3,1.3,1.3,2)
pl.obj('pl',[mat('pp',(.04,.045,.055),.35),mat('pe',(1,.7,.3),.5,em=(1,.62,.28),es=3),mat('pn',(1,.8,.5),.5,em=(1,.72,.4),es=14)])
# far skyline for scale
c=G()
for i in range(620):
    x=random.uniform(-2600,3800);y=random.uniform(900,2600);h=random.choice((18,25,32,45,60,85))*random.uniform(.8,1.5);c.box(x,y,0,random.uniform(18,50),random.uniform(18,50),h,0)
c.obj('stadt',[mat('ct',(.03,.035,.05),.8,win=(4,4,.28,(1,.60,.28),1.8))])
sun=bpy.data.lights.new('s','SUN');sun.energy=1.1;sun.angle=.12;sun.color=(1,.52,.30);so=bpy.data.objects.new('s',sun);so.rotation_euler=Vector((-.9,.55,-.28)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(so)
s2=bpy.data.lights.new('s2','SUN');s2.energy=.55;s2.angle=.5;s2.color=(.45,.62,1);so=bpy.data.objects.new('s2',s2);so.rotation_euler=Vector((.8,.7,-.5)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(so)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);mpn=nt.nodes.new('ShaderNodeMapping');mpn.inputs['Scale'].default_value=(1.6,1.6,13);nt.links.new(tc.outputs['Generated'],mpn.inputs[0]);no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=6;nt.links.new(mpn.outputs[0],no.inputs['Vector'])
ma=nt.nodes.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';nt.links.new(no.outputs[0],ma.inputs[0]);ma.inputs[1].default_value=-.20;ma.inputs[2].default_value=.10
mb=nt.nodes.new('ShaderNodeMath');mb.operation='ADD';nt.links.new(ma.outputs[0],mb.inputs[0]);nt.links.new(sp.outputs['Z'],mb.inputs[1]);nt.links.new(mb.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1
e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.85,.30,.13,1);e[1].position=1;e[1].color=(.004,.009,.032,1)
for p,q in((.035,(.62,.23,.18)),(.10,(.21,.13,.23)),(.22,(.055,.075,.19)),(.45,(.014,.028,.085))): k=e.new(p);k.color=(*q,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.lens=34;cam.clip_end=60000;cam.clip_start=1
VF=2*math.atan(18/34)
# time line
T0=[0,1.7,2.95,4.15,5.35,6.6,7.85,9.2];STOP=[t+.62 for t in T0];STOP[0]=.0;GROW=10.55;WIDE=12.3;END=15.0
def ease(u): u=min(1,max(0,u));return u*u*u*(u*(6*u-15)+10)
KEY=[]  # t, cx, cy, cz, lx, ly, lz
AZ=[-.42,.30,-.22,.26,-.24,.22,-.20,.16]
for i,h in enumerate(HT):
    hh=h if i<7 else 640;d=(hh*1.62)/(2*math.tan(VF/2));cx=X[i]+d*math.sin(AZ[i])-hh*.05;KEY.append((STOP[i],cx,-d*math.cos(AZ[i]),max(9,hh*.13),X[i]-hh*.05,0,hh*.60))
d=1008*1.52/(2*math.tan(VF/2));KEY.append((GROW+1.0,X[7]+d*.10,-d,120,X[7]-60,0,600))
for tt,D,zl in((WIDE+1.0,3180,600),(END+.3,3290,612)): KEY.append((tt,525-D*.72,-D*.694,90,525,0,zl))
KEY.insert(1,(1.65,KEY[0][1]*.80+8,KEY[0][2]*.93,24,KEY[0][4],0,KEY[0][6]*1.02))
K=np.array(KEY)
def camera(t):
    i=int(np.clip(np.searchsorted(K[:,0],t)-1,0,len(K)-2));a,b=K[i],K[i+1];h=b[0]-a[0];u=np.clip((t-a[0])/h,0,1)
    if i==0 or i==len(K)-2: e=u
    else: e=.86*ease(min(1,u*1.0))+.14*u
    p=a[1:]*(1-e)+b[1:]*e
    return p
s.render.engine='CYCLES';c=s.cycles;c.samples=SPP;c.use_denoising=True;c.max_bounces=5;c.diffuse_bounces=1;c.glossy_bounces=2;c.transparent_max_bounces=6;c.adaptive_threshold=.05;c.sample_clamp_indirect=4;c.caustics_reflective=False;c.caustics_refractive=False
s.render.use_persistent_data=True;s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=SC;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.7
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
print('szene',round(time.time()-z0,1),'polys',sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'),flush=True)
for f in FR:
    fn=f'{OUT}/{f:04d}.jpg'
    if os.path.exists(fn): continue
    t0=time.time();t=(f-1)/FPS
    for i,o in enumerate(obs):
        u=(t-(T0[i]-.12))/.85 if i else 1;u=min(1,max(0,u));e=1-(1-u)**3*(1+0*u);vis=u>0
        o[0].location.z=-(1-e)*(HT[i]+15 if i<7 else 560);o[0].hide_render=not vis
    q=ease((t-GROW)/1.5);h=obs[7][1];h.hide_render=q<=0;h.location.z=-(1-q)*540+0;  # hologram slides out of the shell
    p=camera(t);cam.lens=34+(33)*ease((t-(GROW+1.0))/(WIDE-GROW));co.location=p[:3];co.rotation_euler=(Vector(p[3:])-Vector(p[:3])).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=fn;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t0,1),flush=True)
