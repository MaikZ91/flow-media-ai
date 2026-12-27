import bpy,math,random,sys,os
from mathutils import Vector,Euler
HERE=os.path.dirname(os.path.abspath(__file__));A=HERE+'/assets/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.context.collection; FPS=24
def mat(n): m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree.nodes['Principled BSDF'],m.node_tree
def simple(n,col,rough=.4,metal=0,em=None,es=0,coat=0):
    m,b,t=mat(n); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.02
    return m
def img(p,data=False):
    i=bpy.data.images.load(p,check_existing=True)
    if data: i.colorspace_settings.name='Non-Color'
    return i
def imgmat(n,p,rough=.35,em=0):
    m,b,t=mat(n); x=t.nodes.new('ShaderNodeTexImage'); x.image=img(p); t.links.new(x.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if em: t.links.new(x.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    return m
def obj(n,me,m=None,loc=(0,0,0),rot=(0,0,0),par=None):
    o=bpy.data.objects.new(n,me); C.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if par: o.parent=par
    return o
def quad(n,w,h,m,**k):   # stands upright, facing -Y
    me=bpy.data.meshes.new(n); w/=2;h/=2
    me.from_pydata([(-w,0,-h),(w,0,-h),(w,0,h),(-w,0,h)],[],[(0,1,2,3)]); uv=me.uv_layers.new()
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=c
    return obj(n,me,m,**k)
def prim(fn,n,m,**k):
    fn(**k); o=bpy.context.object; o.name=n; o.data.materials.append(m)
    return o
# ---------- car
def car(name,col1,col2,plate,x):
    before=set(bpy.data.objects); mb=set(bpy.data.materials)
    bpy.ops.import_scene.gltf(filepath=A+'car.glb')
    new=[o for o in bpy.data.objects if o not in before]; ms=[m for m in bpy.data.materials if m not in mb]
    root=bpy.data.objects.new(name,None); C.objects.link(root)
    for o in new:
        if o.parent is None: o.parent=root
    p1=simple(name+'p1',col1,.28,.75,coat=1); p2=simple(name+'p2',col2,.35,.6,coat=1); intr=simple(name+'int',(.02,.02,.022),.6)
    lens=simple(name+'head',(1,1,1),.2,em=(1,.93,.82),es=1); tail=simple(name+'tail',(.4,0,0),.2,em=(1,.03,.01),es=1); pl=simple(name+'plain',(.01,.01,.01),.5)
    for o in new:
        if o.type!='MESH': continue
        if 'License' in o.name or 'Emblem' in o.name: o.hide_render=True
        for s in o.material_slots:
            n=s.material.name
            if n.startswith('Paint 1'): s.material=p1
            elif n.startswith('Paint 2'): s.material=p2
            elif n.startswith('Interior 3') or n.startswith('Dashboard'): s.material=intr
            elif n.startswith('Headlight'): s.material=lens
            elif n.startswith('Brakelight'): s.material=tail
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    def hit(y0,dy,z):
        for i in range(8):
            r=S.ray_cast(dg,Vector((.0,y0,z)),Vector((0,dy,0)))
            return r[1].y if r[0] else -2.2*dy
    fy=hit(-6,1,.34); ry=hit(6,-1,.42)
    pm=imgmat(name+'plate',HERE+'/'+plate,.3,em=.05)
    quad(name+'pf',.56,.12,pm,loc=(0,fy-.03,.34),par=root)
    quad(name+'pr',.56,.12,pm,loc=(0,ry+.03,.42),rot=(0,0,math.pi),par=root)
    wh=[o for o in new if o.name.split('.')[0] in('WheelFrontL','WheelFrontR','WheelRearL','WheelRearR')]
    for w in wh: w.rotation_mode='XYZ'
    # beams
    beams=[]
    for sx in(-.78,.78):
        l=bpy.data.lights.new(name+'beam','SPOT'); l.energy=0; l.color=(1,.93,.82); l.spot_size=math.radians(62); l.spot_blend=.7; l.shadow_soft_size=.06
        o=bpy.data.objects.new(name+'beam',l); C.objects.link(o); o.parent=root; o.location=(sx,-2.32,.6); o.rotation_euler=(math.radians(83),0,math.pi); beams.append(l)
    tl=bpy.data.lights.new(name+'t','AREA'); tl.shape='RECTANGLE'; tl.size=1.5; tl.size_y=.1; tl.energy=0; tl.color=(1,.03,.01)
    o=bpy.data.objects.new(name+'t',tl); C.objects.link(o); o.parent=root; o.location=(0,2.45,.72); o.rotation_euler=(math.radians(90),0,math.pi)
    root.location.x=x
    return dict(root=root,wheels=wh,lens=lens.node_tree.nodes['Principled BSDF'],tail=tail.node_tree.nodes['Principled BSDF'],beams=beams,tl=tl)
def lights(c,h,t):   # 0..1
    c['lens'].inputs['Emission Strength'].default_value=.03+30*h
    for b in c['beams']: b.energy=210*h
    c['tail'].inputs['Emission Strength'].default_value=.15+22*t; c['tl'].energy=40*t
def place(c,x,y,rz=0):
    c['root'].location=(x,y,0); c['root'].rotation_euler=(0,0,rz)
    for w in c['wheels']: w.rotation_euler.x=-y/.385
# ---------- road
def road():
    m,b,t=mat('road'); N=t.nodes.new; L=t.links.new
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,.35,.35); L(tc.outputs['Object'],mp.inputs[0])
    def T(f,d=False):
        x=N('ShaderNodeTexImage'); x.image=img(A+'asphalt_02_'+f+'.jpg',d); L(mp.outputs[0],x.inputs[0]); return x.outputs[0]
    dif,ro,nm=T('Diffuse'),T('Rough',True),T('nor_gl',True)
    n1=N('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=.42; n1.inputs['Detail'].default_value=5; L(tc.outputs['Object'],n1.inputs['Vector'])
    pud=N('ShaderNodeMapRange'); pud.inputs['From Min'].default_value=.47; pud.inputs['From Max'].default_value=.56; L(n1.outputs[0],pud.inputs[0]); P=pud.outputs[0]
    dark=N('ShaderNodeMix'); dark.data_type='RGBA'; dark.inputs['Factor'].default_value=.62; dark.inputs[7].default_value=(.004,.005,.006,1); L(dif,dark.inputs[6])
    # lane markings: worn white line in the middle and at the edges
    sx=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0])
    def M(op,a,b2=None,c=None):
        q=N('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b2,c)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: L(v,q.inputs[i])
        return q.outputs[0]
    ax=M('ABSOLUTE',sx.outputs[0]); mid=M('MULTIPLY',M('LESS_THAN',ax,.07),M('LESS_THAN',M('PINGPONG',sx.outputs[1],4.5),2.2))
    edge=M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',ax,4.1)),.07); ln=M('MAXIMUM',mid,edge)
    wn=N('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value=9; wn.inputs['Detail'].default_value=6; L(tc.outputs['Object'],wn.inputs['Vector'])
    ln=M('MULTIPLY',ln,M('MULTIPLY_ADD',M('GREATER_THAN',wn.outputs[0],.44),.75,.1))
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(ln,mx.inputs['Factor']); L(dark.outputs[2],mx.inputs[6]); mx.inputs[7].default_value=(.42,.42,.4,1); L(mx.outputs[2],b.inputs['Base Color'])
    rm=N('ShaderNodeMix'); L(P,rm.inputs['Factor']); L(M('MULTIPLY',ro,.42),rm.inputs[2]); rm.inputs[3].default_value=.025; L(rm.outputs[0],b.inputs['Roughness'])
    nn=N('ShaderNodeNormalMap'); L(nm,nn.inputs['Color']); L(M('MULTIPLY',M('SUBTRACT',1.0,P),.9),nn.inputs['Strength'])
    rp=N('ShaderNodeTexNoise'); rp.noise_dimensions='4D'; rp.inputs['Scale'].default_value=7; rp.inputs['Detail'].default_value=2; L(tc.outputs['Object'],rp.inputs['Vector'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.05; bp.inputs['Distance'].default_value=.02; L(rp.outputs[0],bp.inputs['Height']); L(nn.outputs[0],bp.inputs['Normal']); L(bp.outputs[0],b.inputs['Normal'])
    b.inputs['IOR'].default_value=1.4
    me=bpy.data.meshes.new('road'); me.from_pydata([(-5,-70,0),(5,-70,0),(5,140,0),(-5,140,0)],[],[(0,1,2,3)]); obj('road',me,m)
    # forest floor, uneven
    g=simple('soil',(.012,.013,.008),.85); vs=[];fs=[]
    r=random.Random(3)
    for side in(-1,1):
        o0=len(vs); nx,ny=22,150
        for j in range(ny):
            for i in range(nx):
                u=i/(nx-1); x=side*(4.7+u*30); vs.append((x,-70+j*1.4,-.03+ (0 if i==0 else .25*u*4+ r.uniform(-.09,.14))))
        for j in range(ny-1):
            for i in range(nx-1):
                a=o0+j*nx+i; f=(a,a+1,a+nx+1,a+nx); fs.append(f if side>0 else f[::-1])
    me=bpy.data.meshes.new('soil'); me.from_pydata(vs,[],fs); obj('soil',me,g)
    for p in me.polygons: p.use_smooth=True
    return rp
def forest():
    r=random.Random(11)
    with bpy.data.libraries.load(A+'fir_tree_01/fir_tree_01.blend') as (a,b):
        b.objects=[n for n in a.objects if '_trunk_' in n or n.endswith('LOD2')]
    ob={o.name:o for o in bpy.data.objects if o.name.startswith('fir_tree_01')}
    main=[ob[f'fir_tree_01_twig_main_{k}_LOD2'] for k in 'abc']+[ob['fir_tree_01_twig_tip_d_LOD2']]
    import numpy as np
    vari=[]
    for m in bpy.data.materials:
        if m.name.startswith('fir_tree') and m.use_nodes:
            t=m.node_tree
            for b in [n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
                i=b.inputs['Base Color']
                if i.is_linked:
                    h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=.5; h.inputs['Value'].default_value=.27; t.links.new(i.links[0].from_socket,h.inputs['Color']); t.links.new(h.outputs[0],i)
                for k in('Subsurface Weight','Transmission Weight','Coat Weight'): 
                    if not b.inputs[k].is_linked: b.inputs[k].default_value=0
    for k in 'abc':
        t=ob['fir_tree_01_trunk_'+k]; H=t.dimensions.z; cp=[t.copy()]; C.objects.link(cp[0]); cp[0].location=(0,0,0); cp[0].data=t.data.copy()
        V=np.empty(len(t.data.vertices)*3); t.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)
        n=130
        for i in range(n):
            z=H*(.16+.83*(i/n)); s=V[np.abs(V[:,2]-z)<.5]; c=s[:,:2].mean(0) if len(s) else (0,0)
            q=r.choice(main); o=q.copy(); C.objects.link(o); L=1.55*(1-(z/H))**.75+.22
            o.location=(c[0],c[1],z); o.scale=(L*r.uniform(.8,1.15),)*3; o.rotation_mode='XYZ'; o.rotation_euler=(math.radians(-16+r.uniform(-14,12)),0,i*2.399+r.uniform(-.4,.4)); cp.append(o)
        bpy.ops.object.select_all(action='DESELECT')
        for o in cp: o.select_set(True); o.hide_render=False
        bpy.context.view_layer.objects.active=cp[0]; bpy.ops.object.join(); j=bpy.context.object; me=j.data; bpy.data.objects.remove(j); vari.append(me)
    for o in list(ob.values()): bpy.data.objects.remove(o)
    for side in(-1,1):
        for row in range(5):
            y=-46+r.uniform(0,3)
            while y<110:
                x=side*(6.6+row*3.6+r.uniform(-1,1.2)); o=obj('tree',r.choice(vari),loc=(x,y,-.1+.1*row),rot=(r.uniform(-.03,.03),r.uniform(-.03,.03),r.uniform(0,6.3))); s=r.uniform(.75,1.25); o.scale=(s,s,s*r.uniform(.95,1.15)); y+=r.uniform(3.2,6.4)
    with bpy.data.libraries.load(A+'fern_02/fern_02.blend') as (a,b): b.objects=list(a.objects)
    fe=[o.data for o in bpy.data.objects if o.name.startswith('fern_02') and o.type=='MESH']
    for i in range(420):
        side=r.choice((-1,1)); x=side*(5.1+abs(r.gauss(0,2.4))); s=r.uniform(.7,1.7); o=obj('f',r.choice(fe),loc=(x,r.uniform(-30,45),.02+.03*abs(x)-.12),rot=(0,0,r.uniform(0,6.3))); o.scale=(s,)*3
def barrier(x0=-3.95,y=-3.45):
    red=simple('postred',(.5,.02,.015),.35,coat=.6); st=imgmat('stripe',HERE+'/p_stripe.png',.3); dk=simple('dk',(.02,.02,.022),.4,.6)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x0,y,.55)); o=bpy.context.object; o.scale=(.34,.34,1.1); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(red)
    bv=o.modifiers.new('b','BEVEL'); bv.width=.03; bv.segments=3
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x0,y,.03)); o=bpy.context.object; o.scale=(.5,.5,.06); o.data.materials.append(dk)
    L=3.7; me=bpy.data.meshes.new('boom'); h=.055; vs=[(0,-h/2,-h),(L,-h/2,-h),(L,-h/2,h),(0,-h/2,h),(0,h/2,-h),(L,h/2,-h),(L,h/2,h),(0,h/2,h)]
    fs=[(0,1,2,3),(5,4,7,6),(3,2,6,7),(1,0,4,5),(1,5,6,2),(4,0,3,7)]; me.from_pydata(vs,[],fs); uv=me.uv_layers.new()
    for l in me.loops: v=vs[l.vertex_index]; uv.data[l.index].uv=(v[0]/L*1.6,(v[2]+h)/(2*h))
    obj('boom',me,st,loc=(x0,y-.2,.98))
    quad('sign',1.02,.357,imgmat('sg',HERE+'/p_sign.png',.4,em=.35),loc=(-1.62,y-.27,.72))
    lampm=simple('lamp',(.6,.02,.01),.2,em=(1,.04,.02),es=30)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.075,location=(x0,y,1.2),segments=24,ring_count=12); bpy.context.object.data.materials.append(lampm); bpy.ops.object.shade_smooth()
    l=bpy.data.lights.new('red','POINT'); l.energy=35; l.color=(1,.05,.03); l.shadow_soft_size=.08; o=bpy.data.objects.new('red',l); C.objects.link(o); o.location=(x0+.1,y-.25,1.3)
    return l,lampm.node_tree.nodes['Principled BSDF']
def area(n,loc,look,sx,sy,e,col):
    l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=col; o=bpy.data.objects.new(n,l); C.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def world(f='rogland_moonlit_night',s=.5,rz=0):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=img(A+f+'.hdr'); bg=t.nodes['Background']; bg.inputs[1].default_value=s
    m=t.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,rz); tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Generated'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],bg.inputs[0])
    # the camera sees plain overcast sky, light and reflections still come from the HDRI
    b2=t.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(.040,.060,.088,1); b2.inputs[1].default_value=1; lp=t.nodes.new('ShaderNodeLightPath'); mx=t.nodes.new('ShaderNodeMixShader')
    t.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); t.links.new(bg.outputs[0],mx.inputs[1]); t.links.new(b2.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],t.nodes['World Output'].inputs[0])
ripple=road(); forest(); world()
ADA=car('ADA',(.045,.047,.052),(.012,.012,.013),'p_ada.png',-1.5)
OPUS=car('OPUS',(.012,.10,.68),(.01,.011,.014),'p_opus.png',1.5)
RED,LAMP=barrier()
back=area('back',(0,24,8),(0,0,.5),7,3,3000,(.62,.76,1)); back.visible_glossy=False
moon=area('moon',(1.2,60,15),(0,0,.5),3.5,3.5,2600,(.7,.82,1)); moon.data.shape='DISK'
strip=area('strip',(4.8,-4.5,3.2),(1.6,0,.7),.35,5,120,(.85,.92,1))
strip2=area('strip2',(-5.2,-4.0,3.0),(-1.6,0,.7),.35,5,110,(.85,.92,1))
key=area('key',(-7,-7,6.5),(-1,-1,.6),4,2.5,330,(.72,.82,1)); fill=area('fill',(7.5,-5,4.5),(1.5,0,.6),3,3,260,(.8,.87,1))
cam=bpy.data.cameras.new('cam'); CO=bpy.data.objects.new('cam',cam); C.objects.link(CO); S.camera=CO; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.clip_end=400
cam.dof.use_dof=True
def look(loc,at,lens,f=None,ap=2.8,roll=0):
    CO.location=loc; q=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y'); e=q.to_euler(); CO.rotation_euler=e; CO.rotation_euler.rotate_axis('Z',roll); cam.lens=lens; cam.dof.focus_distance=f or (Vector(at)-Vector(loc)).length; cam.dof.aperture_fstop=ap
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def drift(t,s=1): return Vector((math.sin(t*1.7)*.012+math.sin(t*4.1)*.004,0,math.sin(t*2.3+1)*.008))*s
# launch: metres driven after t seconds
def dist(t): return 0 if t<0 else 1.9*t**2.1
def state(shot,t):
    ripple.inputs['W'].default_value=t*3
    dy=-dist(t+.35) if shot=='C' else 0
    strip.location.y=-4.5+dy; strip2.location.y=-4+dy; key.location.y=-7+dy; fill.location.y=-5+dy
    bl=.45+.55*(math.sin(t*2*math.pi*1.1)>0); RED.energy=60*bl; LAMP.inputs['Emission Strength'].default_value=10+45*bl
    place(ADA,-1.5,0); lights(ADA,.0,.05)
    if shot=='A':   # both cars, low, slow push in, headlights flash on
        on=1 if t>.08 else .25
        lights(OPUS,on*(.5 if .22<t<.3 else 1),.4); lights(ADA,.10,.05); place(OPUS,1.5,0)
        k=ease(t/3.0); look(Vector((.5-.5*k,-15.4+2.0*k,.60+.05*k))+drift(t),(-.05,0,1.75),41,f=13.4-2.0*k,ap=4)
    if shot=='B':   # locked in: slide along the barrier
        place(OPUS,1.5,0); lights(OPUS,.35,.2); lights(ADA,.10,.05); k=ease(t/2.4)
        look(Vector((-3.0+.9*k,-9.3+.5*k,.72))+drift(t),(-1.72+.1*k,-2.5,1.25),46,f=5.6-.5*k,ap=3.2)
    if shot=='C':   # launch, camera runs ahead
        d=dist(t+.35); place(OPUS,1.5,-d); lights(OPUS,1,.3); y=-d; k=ease(t/3)
        look(Vector((-1.5+.6*k,y-8.0+1.3*k,.40+.1*k))+drift(t*3,2.2),(1.15,y-.4,1.2),35,f=6.6-1.2*k,ap=4,roll=math.radians(-3+3*k))
    if shot=='D':   # gone: seen from behind, past the locked one
        d=1.0+13*t**1.35; place(OPUS,1.5,-d); lights(OPUS,1,1)
        look(Vector((1.55,5.6-1.2*ease(t/2),.95))+drift(t),(1.1,-6-d*.2,1.5),40,f=5.5+d,ap=4)
def setup(w,h,spp,mb):
    S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.06; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'
    c.max_bounces=5; c.diffuse_bounces=1; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=5; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_light_tree=True
    S.render.resolution_x=w; S.render.resolution_y=h; S.render.fps=FPS; S.render.use_motion_blur=mb; S.render.motion_blur_shutter=.5; S.render.use_persistent_data=True
    S.world.mist_settings.start=6; S.world.mist_settings.depth=75; S.world.mist_settings.falloff='LINEAR'; S.view_layers[0].use_pass_mist=True
    im=S.render.image_settings
    try: im.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='DWAA'
