import bpy,math,numpy as np,random
from mathutils import Vector
pi=math.pi;random.seed(3)
FOG=(.045,.075,.16)
def P(x):return [k for k in x.node_tree.nodes if k.type=='BSDF_PRINCIPLED'][0]
def mat(n,c,r=.5,m=0,em=None,es=0,win=None,fog=1,alpha=None,foot=0):
    """win=(cell_w,cell_h,share,colour,strength): lit window grid from UV in metres"""
    x=bpy.data.materials.new(n);x.use_nodes=True;t=x.node_tree;N=t.nodes;L=t.links;b=P(x)
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    def M(op,a,bb=None):
        k=N.new('ShaderNodeMath');k.operation=op
        for i,v in enumerate((a,bb)):
            if v is None: continue
            if isinstance(v,(int,float)): k.inputs[i].default_value=v
            else: L.new(v,k.inputs[i])
        return k.outputs[0]
    E=None
    if em: b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    if win:
        w,h,sh,wc,ws=win;uv=N.new('ShaderNodeUVMap');s=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],s.inputs[0])
        u=M('DIVIDE',s.outputs[0],w);v=M('DIVIDE',s.outputs[1],h);cu=M('FLOOR',u);cv=M('FLOOR',v)
        cb=N.new('ShaderNodeCombineXYZ');L.new(cu,cb.inputs[0]);L.new(cv,cb.inputs[1]);wn=N.new('ShaderNodeTexWhiteNoise');wn.noise_dimensions='2D';L.new(cb.outputs[0],wn.inputs['Vector'])
        lit=M('MULTIPLY',M('LESS_THAN',wn.outputs['Value'],sh),M('ADD',M('MULTIPLY',wn.outputs['Value'],1/sh),.25))
        mk=M('MULTIPLY',M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',M('FRACT',u),.5)),.36),M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',M('FRACT',v),.5)),.30))
        e=M('MULTIPLY',M('MULTIPLY',lit,mk),ws)
        b.inputs['Emission Color'].default_value=(*wc,1);L.new(e,b.inputs['Emission Strength'])
        d=N.new('ShaderNodeMix');d.data_type='RGBA';d.inputs[6].default_value=(*c,1);d.inputs[7].default_value=(*[q*.35 for q in c],1);L.new(mk,d.inputs[0]);L.new(d.outputs[2],b.inputs['Base Color'])
    if foot: # warm floodlight from below, fading with height
        g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);b.inputs['Emission Color'].default_value=(*(em or (1,.55,.2)),1)
        L.new(M('ADD',M('MULTIPLY',M('EXPONENT',M('DIVIDE',s.outputs[2],-foot)),es),es*.12),b.inputs['Emission Strength'])
    out=[k for k in N if k.type=='OUTPUT_MATERIAL'][0];sh=b.outputs[0]
    if alpha is not None:
        tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=alpha;L.new(tr.outputs[0],mx.inputs[1]);L.new(sh,mx.inputs[2]);sh=mx.outputs[0]
    if fog:
        cd=N.new('ShaderNodeCameraData');f=M('SUBTRACT',1,M('EXPONENT',M('DIVIDE',cd.outputs['View Distance'],-9000/fog)))
        em2=N.new('ShaderNodeEmission');em2.inputs[0].default_value=(*FOG,1);mx=N.new('ShaderNodeMixShader');L.new(f,mx.inputs[0]);L.new(sh,mx.inputs[1]);L.new(em2.outputs[0],mx.inputs[2]);sh=mx.outputs[0]
    L.new(sh,out.inputs[0]);return x
class G:
    """collects geometry; every face has material index and uv in metres"""
    def __init__(s): s.v=[];s.f=[];s.m=[];s.uv=[]
    def quad(s,ps,m,uv=None):
        i=len(s.v);s.v+=[tuple(p) for p in ps];s.f.append(tuple(range(i,i+len(ps))));s.m.append(m);s.uv.append(uv or [(p[0]+p[1],p[2]) for p in ps])
    def loft(s,secs,m,cap=None,closed=True):
        cap=m if cap is None else cap
        for (a,b) in zip(secs[:-1],secs[1:]):
            n=len(a);u=0
            for k in range(n if closed else n-1):
                p,q,r,t=a[k],a[(k+1)%n],b[(k+1)%n],b[k];l=math.dist(p,q);s.quad((p,q,r,t),m,[(u,p[2]),(u+l,q[2]),(u+l,r[2]),(u,t[2])]);u+=l
        if closed: s.quad(secs[-1],cap,[(0,0)]*len(secs[-1]))
    def box(s,x,y,z,w,d,h,m,cap=None):
        r=lambda zz:[(x-w/2,y-d/2,zz),(x+w/2,y-d/2,zz),(x+w/2,y+d/2,zz),(x-w/2,y+d/2,zz)];s.loft([r(z),r(z+h)],m,cap)
    def ring(s,x,y,z,r,n=24,a0=0): return [(x+r*math.cos(a0+2*pi*k/n),y+r*math.sin(a0+2*pi*k/n),z) for k in range(n)]
    def cone(s,x,y,zr,m,n=24,a0=0,cap=None): s.loft([s.ring(x,y,z,max(r,.01),n,a0) for z,r in zr],m,cap)
    def beam(s,p,q,w,m):
        p,q=Vector(p),Vector(q);d=(q-p).normalized();a=d.cross(Vector((0,0,1)) if abs(d.z)<.95 else Vector((1,0,0))).normalized()*w/2;b=d.cross(a).normalized()*w/2
        A=[p+a+b,p-a+b,p-a-b,p+a-b];B=[k+(q-p) for k in A]
        for k in range(4): s.quad((A[k],A[(k+1)%4],B[(k+1)%4],B[k]),m)
    def obj(s,name,mats,smooth=False):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);u=me.uv_layers.new(name='UVMap')
        u.data.foreach_set('uv',[c for f in s.uv for p in f for c in p]);me.polygons.foreach_set('material_index',s.m)
        for m in mats: me.materials.append(m)
        me.update();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
def interp(z,T): return float(np.interp(z,[t[0] for t in T],[t[1] for t in T]))

def dom():
    g=G();S,D,W,R=0,1,2,3
    g.box(0,72,0,45,110,44,S);  # nave with steep roof
    def roof(x0,x1,y0,y1,z,h,ax):
        if ax=='y': a=[(x0,y0,z),(x1,y0,z),((x0+x1)/2,y0,z+h)];b=[(p[0],y1,p[2]) for p in a]
        else: a=[(x0,y0,z),(x0,y1,z),(x0,(y0+y1)/2,z+h)];b=[(x1,p[1],p[2]) for p in a]
        g.quad(a,S);g.quad(b,S);g.quad((a[0],a[2],b[2],b[0]),R);g.quad((a[1],a[2],b[2],b[1]),R)
    roof(-9,9,15,128,44,18,'y');g.box(0,85,0,86,30,44,S);roof(-43,43,76,94,44,18,'x');g.cone(0,85,[(60,4),(72,3.4),(109,.1)],R,8)
    for i in range(9):
        y=22+i*12
        for x in(-24,24):
            g.box(x,y,0,3,3,40,S);g.cone(x,y,[(40,1.6),(54,.05)],S,4,pi/4);g.beam((x,y,36),(x*.38,y,46),1.5,S)
            g.box(x*.945,y+6,8,.6,5,26,W)
    for x in(-15.5,15.5):
        for z0,z1,w in((0,24,29),(24,50,27),(50,74,24)):
            g.box(x,0,z0,w,w,z1-z0,S);g.box(x,0,z1-1.6,w+2,w+2,1.6,S)
            for sx in(-1,1):
                for sy in(-1,1):
                    g.box(x+sx*w/2,sy*w/2,z0,4.4,4.4,z1-z0+3,S);g.cone(x+sx*w/2,sy*w/2,[(z1+3,2.4),(z1+16,.05)],S,4,pi/4)
            for k in(-1,1):   # tall tracery windows front and sides
                g.box(x+k*w*.2,-w/2-.1,z0+5,w*.24,.8,z1-z0-9,W);g.cone(x+k*w*.2,-w/2-.1,[(z1-4,w*.13),(z1-.4,.05)],W,4)
                for j in(-1,0,1): g.box(x+k*w*.2+j*w*.075,-w/2-.6,z0+5,.55,.7,z1-z0-8,S)
                for sx in(-1,1): g.box(x+sx*w/2,k*w*.2,z0+5,.8,w*.24,z1-z0-9,W)
        g.cone(x,0,[(74,11),(98,10)],S,8,pi/8);
        for k in range(8):
            a=k*pi/4;px,py=x+10.4*math.cos(a+pi/8),10.4*math.sin(a+pi/8);g.beam((px,py,74),(px,py,103),1.6,S);g.cone(px,py,[(103,1.3),(113,.05)],S,4)
            qx,qy=x+9.6*math.cos(a),9.6*math.sin(a);g.box(qx,qy,78,2.6,2.6,17,W)
        g.cone(x,0,[(98,9.2),(150,.9)],D,8,pi/8)       # openwork spire
        for k in range(8):
            a=k*pi/4+pi/8
            g.beam((x+9.8*math.cos(a),9.8*math.sin(a),98),(x+.7*math.cos(a),.7*math.sin(a),151),1.1,S)
            for j in range(9):
                f=j/9;r=9.9*(1-f)+.7*f;z=98+53*f;g.cone(x+r*math.cos(a),r*math.sin(a),[(z,.9),(z+2.4,.05)],S,4)
        for j in range(10):
            f=j/10;r=9.7*(1-f)+.7*f;z=98+53*f;q=g.ring(x,0,z,r,8,pi/8)
            for k in range(8): g.beam(q[k],q[(k+1)%8],.7,S)
        g.cone(x,0,[(150,1.6),(153,2.6),(155,.8),(157.4,.1)],S,8)
    g.box(0,-12,0,9,3,18,S);g.box(0,-13.7,1,5,.6,13,W);g.cone(0,-12.5,[(18,6),(34,.1)],S,4,pi/4);g.cone(0,-13.3,[(40,0.1),(40.2,5),(41,5),(41.2,.1)],W,20)
    stone=mat('dom',(.21,.18,.15),.85,em=(1,.50,.18),es=.42,foot=38);return g.obj('dom',[stone,mat('domd',(.03,.03,.035),.8),mat('domw',(.1,.05,.02),.4,em=(1,.50,.14),es=.8),mat('domr',(.05,.075,.08),.6)])

def eiffel():
    g=G();T=[(0,62.5),(20,53),(40,43.5),(57,36),(80,27.5),(115,19.5),(150,13.6),(190,9.6),(230,7),(276,5.1),(300,2.2)]
    LW=[(0,25),(57,15.5),(115,10),(116,0)]
    def face(c,z0,z1,w0,w1,ww):  # one lattice tube segment
        a=[(c[0][0]+sx*w0/2,c[0][1]+sy*w0/2,z0) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];b=[(c[1][0]+sx*w1/2,c[1][1]+sy*w1/2,z1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
        for k in range(4):
            q=(k+1)%4;g.beam(a[k],b[k],ww*1.7,0);g.beam(a[k],b[q],ww*.8,0);g.beam(a[q],b[k],ww*.8,0);g.beam(b[k],b[q],ww,0)
            m=lambda p,r:tuple((x+y)/2 for x,y in zip(p,r));g.beam(m(a[k],a[q]),m(b[k],b[q]),ww*.6,0)
    zs=[0,9,18,27,36,45,54,64,74,84,94,104,115]
    for sx in(-1,1):
        for sy in(-1,1):
            for z0,z1 in zip(zs[:-1],zs[1:]):
                w0,w1=interp(z0,LW),interp(z1,LW);c0=interp(z0,T)-w0/2;c1=interp(z1,T)-w1/2;face(((sx*c0,sy*c0),(sx*c1,sy*c1)),z0,z1,w0,w1,.95)
            g.box(sx*50,sy*50,0,29,29,5,1)
    z=115
    while z<272:
        h=max(5,interp(z,T)*.85);z1=min(z+h,276);face(((0,0),(0,0)),z,z1,2*interp(z,T),2*interp(z1,T),.85);z=z1
    for z,r,h in((55,37.5,6),(113,21.5,5),(274,8.2,4)):
        for sx in(-1,1): g.box(sx*(r-1.5),0,z,3,2*r,h,0);g.box(0,sx*(r-1.5),z,2*r,3,h,0);g.box(sx*(r-.3),0,z+h*.3,1.2,2*r-3,h*.35,2);g.box(0,sx*(r-.3),z+h*.3,2*r-3,1.2,h*.35,2)
        if z>100: g.box(0,0,z,2*r-4,2*r-4,1,0)
    for s in(-1,1):   # arches
        for off in(0,3.4):
            p=[(-37+74*k/28,15+(37-off)*math.sin(math.acos(min(1,abs(-37+74*k/28)/37.01)))) for k in range(29)]
            for a,b in zip(p[:-1],p[1:]): 
                q=lambda z:s*(interp(z,T)-.8);g.beam((a[0],q(a[1]),a[1]),(b[0],q(b[1]),b[1]),1.1,0);g.beam((q(a[1]),a[0],a[1]),(q(b[1]),b[0],b[1]),1.1,0)
    g.box(0,0,278,9,9,7,0);g.cone(0,0,[(285,4),(292,3),(300,1.6)],0,12);g.cone(0,0,[(300,1.1),(318,.8),(330,.25)],0,6)
    g.cone(0,0,[(296,2.2),(299,2.2)],3,12)
    return g.obj('eiffel',[mat('eis',(.30,.17,.07),.6,.2,em=(1,.42,.07),es=.62),mat('eib',(.25,.2,.15),.8,em=(1,.5,.15),es=.3),mat('eil',(.2,.1,.05),.5,em=(1,.62,.22),es=2.2),mat('eir',(1,1,1),.5,em=(1,.9,.7),es=20)])

def fernseh():
    g=G();g.cone(0,0,[(0,16),(8,12.5),(20,10.5),(50,8.6),(100,7),(150,5.8),(200,4.7),(203,4.6)],0,40)
    for k in range(10):  # folded roof pavilion
        a=k*pi/5;x,y=math.cos(a),math.sin(a);p=lambda r,t,z:(r*math.cos(a+t),r*math.sin(a+t),z)
        g.quad((p(12,-.3,10),p(40,0,19),p(12,.3,10)),0);g.quad((p(12,-.3,10),p(40,0,19),p(36,-.3,3)),0);g.quad((p(12,.3,10),p(40,0,19),p(36,.3,3)),0)
    g.cone(0,0,[(0,30),(5,30)],3,40)
    n,m=48,18;R=16;zc=214.5  # sphere with pyramid facets
    for i in range(m):
        t0,t1=pi*(i/m-.5),pi*((i+1)/m-.5);band=1 if i in(8,9) else (4 if i in (7,) else 2)
        for k in range(n):
            a0,a1=2*pi*k/n,2*pi*(k+1)/n;q=[(R*math.cos(t)*math.cos(a),R*math.cos(t)*math.sin(a),zc+R*math.sin(t)) for t,a in((t0,a0),(t0,a1),(t1,a1),(t1,a0))]
            if band==2 and 1<i<m-2:
                am,tm=(a0+a1)/2,(t0+t1)/2;c=((R+.75)*math.cos(tm)*math.cos(am),(R+.75)*math.cos(tm)*math.sin(am),zc+(R+.75)*math.sin(tm))
                for j in range(4): g.quad((q[j],q[(j+1)%4],c),2)
            else: g.quad(q,band)
    g.cone(0,0,[(230,5),(246,4.2),(250,4.4),(251,3.2)],0,24)
    z=251;zs=[251,262,273,284,295,306,317,328,339,350,360,368];rr=[3,2.9,2.7,2.5,2.2,2,1.7,1.4,1.1,.8,.5,.3]
    for i in range(11): g.cone(0,0,[(zs[i],rr[i]),(zs[i+1],rr[i+1] if i%2 else rr[i]*.97)],5 if i%2==0 else 6,16)
    for z in(251,284,328): g.cone(0,0,[(z,3.6),(z+1.6,3.6)],7,12)
    return g.obj('fst',[mat('fb',(.50,.49,.46),.75,em=(.75,.82,1),es=.32,foot=170),mat('fw',(.1,.08,.05),.3,em=(1,.75,.4),es=6),mat('fs',(.62,.66,.72),.22,.9),mat('fg',(.03,.04,.06),.15,win=(3,2.5,.8,(1,.7,.4),3)),mat('fd',(.05,.05,.06),.3,.5),mat('fr',(.75,.03,.02),.5,em=(1,.05,.02),es=.55),mat('fww',(.8,.8,.8),.5,em=(1,1,1),es=.25),mat('frl',(1,0,0),.5,em=(1,.03,.02),es=14)])

def empire():
    g=G();w=0
    for z,h,a,b in((0,25,129,57),(25,65,105,50),(90,30,88,48),(120,140,62,41),(120,185,56,44),(120,200,50,38),(120,200,40,46)): g.box(0,0,z,a,b,h,w,1)
    for x in(-41,41): g.box(x,0,90,16,40,42,w,1)
    # vertical limestone piers
    for z0,z1,a,b in((25,90,105,50),(120,305,56,44.4),(120,320,40,46.4)):
        n=int(a/5.2)
        for i in range(n+1):
            x=-a/2+a*i/n
            for s in(-1,1): g.box(x,s*b/2,z0,1.5,1.3,z1-z0,1)
        n=int(b/5.2)
        for i in range(n+1):
            for s in(-1,1): g.box(s*a/2,-b/2+b*i/n,z0,1.3,1.5,z1-z0,1)
    g.box(0,0,320,36,32,8,2);g.box(0,0,328,24,22,8,2)
    g.cone(0,0,[(336,8.5),(368,7.2),(370,8),(373,6),(381,2.6)],2,16)
    for k in range(4):
        a=k*pi/2;g.beam((9*math.cos(a),9*math.sin(a),334),(7.4*math.cos(a),7.4*math.sin(a),370),3,3)
    g.cone(0,0,[(381,2.2),(405,1.6),(406,.9),(443,.25)],3,8);g.cone(0,0,[(441,.9),(443,.9)],4,8)
    return g.obj('esb',[mat('ew',(.30,.27,.23),.7,win=(2.6,4.2,.34,(1,.62,.28),1.5)),mat('ep',(.40,.36,.30),.7,em=(1,.6,.3),es=.05),mat('et',(.4,.4,.45),.4,em=(.25,.42,1),es=3.2),mat('em',(.5,.5,.55),.3,.8,em=(.35,.5,1),es=.7),mat('er',(1,0,0),.5,em=(1,.05,.03),es=20)])

def shanghai():
    g=G();n=60;secs=[]
    for i in range(65):
        z=632*i/64;f=i/64;R=46*(1-.45*f**1.05);tw=math.radians(120)*f;q=[]
        for k in range(n):
            a=2*pi*k/n;r=R*(1+.10*math.cos(3*a));d=(a-.25+pi)%(2*pi)-pi   # soft triangle with one notch
            r*=1-.16*math.exp(-(d/.10)**2);zz=z
            if i>60: zz=z-(i-60)*9*(.5+.5*math.cos(a-2.2))
            q.append((r*math.cos(a+tw),r*math.sin(a+tw),zz))
        secs.append(q)
    for a,b in zip(secs[:-1],secs[1:]):
        for k in range(n):
            q=(k+1)%n;w=math.dist(a[0],a[1]);notch=k in(1,2,3);g.quad((a[k],a[q],b[q],b[k]),1 if notch else 0,[(k*4.6,a[k][2]),(k*4.6+4.6,a[q][2]),(k*4.6+4.6,b[q][2]),(k*4.6,b[k][2])])
    for i in range(1,64,7):   # mechanical bands
        s=secs[i];c=[(x*1.006,y*1.006,z) for x,y,z in s];d=[(x*1.006,y*1.006,z+3) for x,y,z in s];g.loft([c,d],2)
    g.cone(0,0,[(0,60),(14,56),(18,40)],3,48);g.cone(0,0,[(560,14),(605,12)],2,20)
    return g.obj('sh',[mat('sg',(.34,.47,.60),.10,.85,win=(2.3,4.5,.20,(1,.80,.55),1.3)),mat('sn',(.3,.4,.6),.3,em=(.35,.6,1),es=1.5),mat('sb',(.3,.4,.5),.3,em=(.6,.8,1),es=1.1),mat('sp',(.1,.12,.16),.2,win=(4,4,.7,(1,.75,.45),3))])

def merdeka():
    g=G()
    def sec(z,s,t):  # rhombus with cut corners, corners flip between levels -> triangular facets
        q=[];b=s
        for k in range(8):
            a=k*pi/4+pi/8*0;r=b*(1.0 if k%2==0 else 1.0)*(1+(.10*t if k%2==0 else -.10*t));q.append((r*math.cos(a)*1.0,r*math.sin(a)*.86,z))
        return q
    L=[(0,46,1),(95,44,-1),(200,41,1),(300,37.5,-1),(395,33,1),(470,28,-1),(518,20,1)];S=[sec(*l) for l in L];sg=0
    for a,b in zip(S[:-1],S[1:]):
        for k in range(8):
            q=(k+1)%8;z0,z1=a[0][2],b[0][2];w=math.dist(a[k],a[q])
            tri=((a[k],a[q],b[q]),(a[k],b[q],b[k])) if (k+sg)%2 else ((a[k],a[q],b[k]),(a[q],b[q],b[k]))
            for j,t in enumerate(tri): g.quad(t,(j+k)%2,[(math.dist(p[:2],a[k][:2])+k*40,p[2]) for p in t])
            g.beam(a[k],b[k],1.1,2);g.beam(tri[0][1] if (k+sg)%2==0 else a[k],tri[0][2],1.1,2)
        sg+=1
    g.loft([[(x*.98,y*.98,z) for x,y,z in S[-1]],[(x*.45,y*.45,545) for x,y,z in S[-1]],[(x*.16,y*.16,600) for x,y,z in S[-1]],[(x*.02,y*.02,678.9) for x,y,z in S[-1]]],3)
    g.box(0,0,0,130,100,16,4)
    return g.obj('mer',[mat('m1',(.50,.60,.72),.08,.9,win=(2.2,4.2,.16,(1,.80,.55),1.3)),mat('m2',(.22,.30,.42),.12,.9,win=(2.2,4.2,.24,(1,.80,.55),1.3)),mat('m3',(.6,.7,.9),.2,.6,em=(.75,.87,1),es=.7),mat('m4',(.5,.55,.65),.25,.8,em=(.7,.82,1),es=.8),mat('m5',(.1,.1,.12),.3,win=(4,4,.7,(1,.75,.45),3))])

def lobe(g,cx,cy,ang,L,w,z0,z1,m,cap=2,L1=None,w1=None,n=7):
    """wing with rounded nose pointing at ang"""
    def s(z,L,w):
        q=[(0,-w/2),(max(L-w/2,.1),-w/2)]+[(max(L-w/2,.1)+w/2*math.cos(t),w/2*math.sin(t)) for t in np.linspace(-pi/2,pi/2,n)[1:-1]]+[(max(L-w/2,.1),w/2),(0,w/2)]
        return [(cx+x*math.cos(ang)-y*math.sin(ang),cy+x*math.sin(ang)+y*math.cos(ang),z) for x,y in q]
    g.loft([s(z0,L,w),s(z1,L1 or L,w1 or w)],m,cap)
def khalifa():
    g=G();A=[-pi/2+.35+k*2*pi/3 for k in range(3)]
    # each wing steps back in a spiral, 27 terraces
    H=[[118,196,268,340,412,478,536,572],[92,172,244,316,388,456,520,560],[142,220,292,364,436,498,550,584]];Ls=[63,55,48,41,34,27,21,16]
    for k in range(3):
        z0=0
        for i,(h,L) in enumerate(zip(H[k],Ls)):
            for j,(dl,dh,w) in enumerate(((0,0,18-i*.7),(-6,14,23-i*1.2))): lobe(g,0,0,A[k],L+dl,w,z0 if j==0 else max(0,z0-14),h+dh,0)
            for t in (-1,1):   # bright fins
                x,y=(L-6)*math.cos(A[k]),(L-6)*math.sin(A[k]);w=(18-i*.7)/2+.3;px,py=x-t*w*math.sin(A[k]),y+t*w*math.cos(A[k]);g.beam((px,py,z0),(px,py,h+2),.9,1)
            g.beam(((L+.4)*math.cos(A[k]),(L+.4)*math.sin(A[k]),z0),((L+.4)*math.cos(A[k]),(L+.4)*math.sin(A[k]),h+4),1,1);z0=h
    g.cone(0,0,[(0,15),(585,13.5)],0,18,cap=2);g.cone(0,0,[(585,11),(625,10)],0,18,cap=2);g.cone(0,0,[(625,8),(660,7.2)],0,14,cap=2);g.cone(0,0,[(660,6),(700,5)],3,14);g.cone(0,0,[(700,3.8),(745,3)],3,12);g.cone(0,0,[(745,2),(790,1.4),(829,.3)],3,8);g.cone(0,0,[(826,1.4),(829.8,1.4)],4,8)
    for k in range(3): lobe(g,0,0,A[k]+pi/3,46,34,0,9,5)
    return g.obj('bk',[mat('kg',(.50,.56,.64),.14,.88,win=(2.2,4.6,.24,(1,.72,.40),1.5)),mat('kf',(.8,.85,.95),.2,.7,em=(.95,.93,.9),es=.55),mat('kt',(.1,.1,.12),.6,em=(1,.8,.5),es=.5),mat('ks',(.7,.75,.85),.2,.9,em=(.9,.94,1),es=.6),mat('kr',(1,0,0),.5,em=(1,.05,.03),es=25),mat('kp',(.1,.1,.12),.3,win=(4,4,.7,(1,.75,.45),3))])
HJ=500
def jeddah():
    A=[-pi/2-.35+k*2*pi/3 for k in range(3)];top=[(780),(860),(930)]
    def wing(g,k,z0,z1,m,cap,step):
        z=z0
        while z<z1-.1:
            n=min(z+step,z1);f=lambda q:(74*(1-q/top[k])**.92+5);w=lambda q:19-9*q/top[k];lobe(g,0,0,A[k],f(z),w(z),z,n,m,cap if n>=z1-.1 else m,f(n),w(n),5);z=n
    g=G()
    for k in range(3): wing(g,k,0,[486,500,474][k],0,1,30)
    g.cone(0,0,[(0,13),(512,11)],1,12)
    for k in range(3):    # climbing formwork, cranes, work lights
        L=74*(1-490/top[k])**.92;x,y=L*.6*math.cos(A[k]),L*.6*math.sin(A[k]);z=[486,500,474][k]
        g.box(x,y,z,16,16,7,2);g.box(x,y,z+7,2,2,34,3);d=A[k]+1.1
        q=(x+46*math.cos(d),y+46*math.sin(d),z+52);b=(x-14*math.cos(d),y-14*math.sin(d),z+36);g.beam((x,y,z+38),q,2,3);g.beam((x,y,z+38),b,2.4,3);g.beam((x,y,z+50),q,.6,3);g.beam((x,y,z+36),(x,y,z+51),1.4,3);g.box(q[0],q[1],q[2],2.6,2.6,2.6,4);g.box(b[0],b[1],b[2]-2,4,4,5,1)
        for j in range(5): g.box(L*j/5*math.cos(A[k]),L*j/5*math.sin(A[k]),z+1,2.4,2.4,2.4,5)
    a=g.obj('jt',[mat('jg',(.40,.41,.43),.32,.55,win=(2.6,4.4,.20,(1,.76,.45),1.4)),mat('jc',(.34,.32,.29),.9,em=(1,.7,.4),es=.10),mat('jf',(.75,.32,.03),.6,em=(1,.42,.05),es=.5),mat('jk',(.85,.62,.05),.5,em=(1,.7,.1),es=.55),mat('jr',(1,0,0),.5,em=(1,.04,.02),es=22),mat('jl',(1,1,1),.5,em=(1,.93,.8),es=16)])
    h=G()                 # planned part as light sculpture, own object, grows upward
    for k in range(3):
        wing(h,k,[486,500,474][k],top[k],0,0,24)
        z=[486,500,474][k]
        while z<top[k]-14:
            f=lambda q:(74*(1-q/top[k])**.92+5);w=(19-9*z/top[k])/2;c,s=math.cos(A[k]),math.sin(A[k]);L=f(z);n=min(z+24,top[k]);L2=f(n);w2=(19-9*n/top[k])/2
            for t in(-1,1):
                p=((L-w)*c-t*w*s,(L-w)*s+t*w*c,z);q=((L2-w2)*c-t*w2*s,(L2-w2)*s+t*w2*c,n);h.beam(p,q,1.3,1);h.beam((-t*w*s,t*w*c,z),p,.9,1)
            h.beam((L*c,L*s,z),(L2*c,L2*s,n),1.5,1);h.beam(((L-w)*c-w*s,(L-w)*s+w*c,z),(L*c,L*s,z),.9,1);h.beam(((L-w)*c+w*s,(L-w)*s-w*c,z),(L*c,L*s,z),.9,1);z=n
    h.cone(0,0,[(512,10),(930,4.5),(1008,.3)],0,9)
    for k in range(9):
        a_=k*2*pi/9;h.beam((10*math.cos(a_),10*math.sin(a_),512),(4.5*math.cos(a_),4.5*math.sin(a_),930),.9,1);h.beam((4.5*math.cos(a_),4.5*math.sin(a_),930),(0,0,1008),.8,1)
    h.cone(18,-18,[(628,13),(632,16),(635,15)],1,20)
    b=h.obj('jh',[mat('hh',(0,.1,.3),.5,em=(.08,.42,1),es=.55,alpha=.32),mat('hl',(0,0,0),.5,em=(.25,.65,1),es=5.5)]);return a,b
