import bpy,sys,os,time,math,random,numpy as np
from mathutils import Vector,Matrix
from PIL import Image,ImageDraw,ImageFont
a=sys.argv;OUT=a[1];SC=int(a[2]);SPP=int(a[3]);FR=[int(x) for x in a[4].split(',')] if ',' in a[4] or a[4].isdigit() else list(range(*[int(x) for x in a[4].split(':')]))
os.makedirs(OUT,exist_ok=True);FPS=24;random.seed(11);rng=np.random.default_rng(5)
C,R=45,81;H=3.6;mid=22  # grid
wall=np.ones((R,C),bool)
st=[(1,1)];wall[1,1]=False
while st:
    y,x=st[-1];nb=[(dy,dx) for dy,dx in((2,0),(-2,0),(0,2),(0,-2)) if 0<y+dy<R-1 and 0<x+dx<C-1 and wall[y+dy,x+dx]]
    if not nb: st.pop();continue
    dy,dx=random.choice(nb);wall[y+dy//2,x+dx//2]=False;wall[y+dy,x+dx]=False;st.append((y+dy,x+dx))
OC=23;S0,S1=3,16
for y in range(S0,S1+1): wall[y,OC]=False
wall[S1+1,OC-1:OC+2]=True;wall[S1+2,OC]=True
for y in(5,9,13): wall[y,OC-1]=False;wall[y-1,OC-1]=True
wall[S0:S1+1,OC+1]=True;wall[S1,OC-1]=True
# letters
im=Image.new('L',(C*8,R*8));d=ImageDraw.Draw(im);F='/home/user/flow-media-ai/content/reels/R028-community-update/fonts/Oswald700.ttf'
f1=ImageFont.truetype(F,285);f2=ImageFont.truetype(F,150)
d.text((C*4,R*8*.335),'5',font=f1,fill=255,anchor='mt');d.text((C*4,R*8*.735),'TAGE',font=f2,fill=255,anchor='mt')
L=np.asarray(im.resize((C,R),Image.BOX))[::-1]>120
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
fogs=[]
def mat(n,c,r,m=0,glow=False,coat=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;t=x.node_tree;N=t.nodes;b=[k for k in N if k.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=coat
    if glow:
        o=N.new('ShaderNodeObjectInfo');sp=N.new('ShaderNodeSeparateColor');t.links.new(o.outputs['Color'],sp.inputs[0]);ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=.55;t.links.new(sp.outputs[0],ml.inputs[0]);t.links.new(ml.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(1,.46,.10,1)
    cd=N.new('ShaderNodeCameraData');dv=N.new('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=-20;t.links.new(cd.outputs['View Distance'],dv.inputs[0]);ex=N.new('ShaderNodeMath');ex.operation='EXPONENT';t.links.new(dv.outputs[0],ex.inputs[0])
    e=N.new('ShaderNodeEmission');mx=N.new('ShaderNodeMixShader');t.links.new(ex.outputs[0],mx.inputs[0]);t.links.new(e.outputs[0],mx.inputs[1]);t.links.new(b.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],[k for k in N if k.type=='OUTPUT_MATERIAL'][0].inputs[0]);fogs.append((dv,e));return x
def cube(n,w,h,mats,tops=False):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(w,w,h);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('b','BEVEL');b.width=.035;b.segments=2;bpy.ops.object.modifier_apply(modifier='b')
    me=o.data;[me.materials.append(m) for m in mats]
    bpy.data.objects.remove(o);return me
mw=cube('w',.985,H,[mat('wand',(.17,.21,.30),.48,0,coat=0)]);mg=cube('g',.94,H,[mat('gold',(.9,.42,.09),.28,.7,glow=True)])
bpy.ops.mesh.primitive_plane_add(size=600);fl=bpy.context.object;fl.data.materials.append(mat('boden',(.022,.03,.05),.22,.2))
W=[];G=[]
P=lambda r,c:(c-mid,r-(R-1)/2)
for r in range(R):
    for c in range(C):
        x,y=P(r,c)
        if wall[r,c]:
            o=bpy.data.objects.new('w',mw);s.collection.objects.link(o);o.location=(x,y,H/2);W.append((o,r,c,rng.uniform(0,.12),rng.uniform(-.18,.18)))
        if L[r,c]:
            o=bpy.data.objects.new('g',mg);s.collection.objects.link(o);o.location=(x,y,-H);G.append((o,r,c,rng.uniform(0,.1)))
# maze continues beyond the frame so the world feels endless
for r in range(-14,R+14):
    for c in range(-16,C+16):
        if 0<=r<R and 0<=c<C: continue
        if (r%2 and c%2) or random.random()<.36: continue
        o=bpy.data.objects.new('w',mw);s.collection.objects.link(o);x,y=P(r,c);o.location=(x,y,H/2);W.append((o,r,c,rng.uniform(0,.12),rng.uniform(-.18,.18)))
bpy.ops.mesh.primitive_uv_sphere_add(radius=.24,segments=48,ring_count=24);bpy.ops.object.shade_smooth();orb=bpy.context.object
om=bpy.data.materials.new('orb');om.use_nodes=True;b=[k for k in om.node_tree.nodes if k.type=='BSDF_PRINCIPLED'][0];b.inputs['Emission Color'].default_value=(1,.62,.25,1);b.inputs['Emission Strength'].default_value=14;orb.data.materials.append(om)
pl=bpy.data.lights.new('p','POINT');pl.color=(1,.55,.22);pl.shadow_soft_size=.3;po=bpy.data.objects.new('p',pl);s.collection.objects.link(po)
su=bpy.data.lights.new('s','SUN');su.angle=.15;so=bpy.data.objects.new('s',su);so.rotation_euler=Vector((.85,-.38,-.42)).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(so)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.07,.12,.25,1)
nt=w.node_tree;lp=nt.nodes.new('ShaderNodeLightPath');b2=nt.nodes.new('ShaderNodeBackground');mw_=nt.nodes.new('ShaderNodeMixShader');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');cr=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],cr.inputs[0]);nt.links.new(cr.outputs[0],b2.inputs[0]);nt.links.new(lp.outputs['Is Camera Ray'],mw_.inputs[0]);nt.links.new(bg.outputs[0],mw_.inputs[1]);nt.links.new(b2.outputs[0],mw_.inputs[2]);nt.links.new(mw_.outputs[0],[k for k in nt.nodes if k.type=='OUTPUT_WORLD'][0].inputs[0])
cr.color_ramp.elements[0].position=.0;cr.color_ramp.elements[1].position=.42;cr.color_ramp.elements[1].color=(.006,.012,.04,1)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.clip_end=900
def ease(u): u=min(1,max(0,u));return u*u*u*(u*(6*u-15)+10)
def back(u): u=min(1,max(0,u));k=1.4;return 1+(k+1)*(u-1)**3+k*(u-1)**2
D0=6.0;DS=.8;FIN=10.15;ROW=[16,24,32,40,48,56]
def orbrow(t):
    if t<2.75: return S0+1+(S1-S0-1)*(1-(1-min(1,t/2.6))**1.6) - .5*math.exp(-((t-2.68)/.09)**2)*0
    y=S1
    for i in range(5):
        y+=(ROW[i+1]-ROW[i])*ease((t-(D0+i*DS)-.12)/.55)
    return y
s.render.engine='CYCLES';c=s.cycles;c.samples=SPP;c.use_denoising=True;c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.adaptive_threshold=.05;c.sample_clamp_indirect=3
s.render.use_persistent_data=True;s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=SC;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.6
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
for f in FR:
    fn=f'{OUT}/{f:04d}.jpg'
    if os.path.exists(fn): continue
    t0=time.time();t=(f-1)/FPS;up=ease((t-2.85)/2.9);fi=ease((t-FIN)/1.0)
    for o,r,cc,dl,dz in W:
        q=(r-8)/8-1;i=0 if r<24 else min(4,(r-16)//8);dx=abs(cc-OC)
        u=(t-(D0+i*DS)-dx*.016-dl-(max(0,r-56)*.012))/.42
        o.location.z=H/2+dz-(H+.4)*ease(u);o.hide_render=u>=1
    for o,r,cc,dl in G:
        u=(t-FIN-.05-abs(r-28)*.012-dl)/.6;o.location.z=-H/2-.1+(2.2+.1)*back(u) if u>0 else -H;o.hide_render=u<=0;o.color=(ease(u)*.75,0,0,1)
    y=orbrow(t)-(R-1)/2;x=OC-mid;zo=.26+.05*math.sin(t*9)*(t<2.7)+2.5*fi+1.2*up*(1-fi);sc=1+1.7*up+1.2*fi;orb.location=(x,y,zo);orb.scale=(sc,)*3;po.location=(x,y,zo+.55+2.6*up);n=max(0,min(5,(t-D0)/DS))
    pl.energy=65+1900*up+800*n+6500*fi;su.energy=.12+2.1*up+.10*n-.3*fi;su.color=(.45+.5*fi,.6+.12*fi,1-.42*fi);bg.inputs[1].default_value=.16+.42*up
    # camera: corridor -> high chase view -> overhead
    up2=ease((t-FIN+.75)/1.9);oy=y
    p0=Vector((x,y-2.75,1.55));l0=Vector((x,y+2.2,.55))
    a_=-.30+.42*min(1,max(0,(t-3)/7.5));dist=25+3*(t-5.5)*.5
    p1=Vector((x+dist*math.sin(a_),y-dist*math.cos(a_),19+1.0*(t-5.5)));l1=Vector((x*.6,y+9,0))
    zz=p0.z+(p1.z-p0.z)*up**.8;pp=Vector((p0.x+(p1.x-p0.x)*up,p0.y+(p1.y-p0.y)*up**1.5,zz));ll=l0*(1-up)+l1*up
    p2=Vector((0,-1.5,113-2.2*(t-11)));l2=Vector((0,-1.5,0));pp=pp*(1-up2)+p2*up2;ll=ll*(1-up2)+l2*up2
    b_=up2
    hint=Vector((0,b_,1-b_*.999))
    fw=(ll-pp).normalized();u_=(hint-fw*hint.dot(fw)).normalized();ri=fw.cross(u_)
    kick=sum(math.exp(-(t-(D0+i*DS+.25))*9)*(t>D0+i*DS+.25) for i in range(5))*.35+(math.exp(-(t-2.62)*8)*.05 if t>2.62 else 0);sh=Vector((math.sin(t*71)*kick,math.cos(t*57)*kick,0))
    co.matrix_world=Matrix.LocRotScale(pp+sh,Matrix((ri,u_,-fw)).transposed(),None);cam.lens=24+4*up+22*up2
    fd=9*(1-up)+75*up+700*up2
    dn=n/5;hc=[(1-dn)*q+dn*v for q,v in zip((.045,.075,.17),(.46,.20,.12))];nf=(.010,.018,.045);ho=[nf[k]*(1-up)+hc[k]*up for k in range(3)]
    cr.color_ramp.elements[0].color=(*ho,1);fc=[ho[k]*(1-up2)+nf[k]*up2 for k in range(3)]
    for dv,e in fogs: dv.inputs[1].default_value=-fd;e.inputs[0].default_value=(*fc,1)
    s.render.filepath=fn;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t0,1),flush=True)
