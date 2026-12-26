// nine little robots, one per marketing role; every pose is a pure function of time
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const M=(c,r=.35,m=0,e)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...(e?{emissive:e,emissiveIntensity:1}:{})});
const W=M('#f6f6f3',.28),K=M('#141416',.3,.1),B=M('#2F5BFF',.35),G=M('#c9c9c6',.3,.6),EY=M('#2F5BFF',.4,0,'#5f83ff'),SK=M('#f6f6f3',.3),GL=M('#ffffff',.3,0,'#ffffff');
const mesh=(g,m,x=0,y=0,z=0,p)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p&&p.add(o);return o};
const box=(w,h,d,r=.08)=>new RoundedBoxGeometry(w,h,d,4,r),cyl=(a,b,h,s=32)=>new T.CylinderGeometry(a,b,h,s),sph=r=>new T.SphereGeometry(r,32,20);
const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);p&&p.add(g);return g};
function label(txt,w,h,bg,fg,size){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,w,h);x.fillStyle=fg;x.font=`700 ${size}px Oswald`;x.textAlign='center';x.textBaseline='middle';x.fillText(txt,w/2,h/2+size*.05);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return new T.MeshStandardMaterial({map:t,roughness:.5})}
export function robot(i){const dark=i%2==1,A=dark?K:W,g=grp(),r={g};
 const b=r.body=grp(g,0,.92,0);mesh(box(1.02,.95,.72,.24),A,0,0,0,b);mesh(box(.4,.2,.06,.03),label(String(i+1),128,64,'#2F5BFF','#fff',56),0,.04,.36,b);
 for(const s of[-1,1]){mesh(cyl(.12,.12,.34),G,s*.25,.36,0,g);mesh(box(.36,.2,.5,.09),dark?W:K,s*.25,.1,.05,g)}
 const h=r.head=grp(b,0,.62,0);mesh(cyl(.13,.13,.2),G,0,-.08,0,h);mesh(box(1.2,.86,.86,.27),A,0,.42,0,h);mesh(box(.98,.6,.1,.05),K,0,.42,.41,h);if(dark)mesh(box(1.04,.66,.06,.03),W,0,.42,.4,h);
 r.eyes=[-1,1].map(s=>mesh(new T.CapsuleGeometry(.075,.1,6,16),EY,s*.22,.47,.47,h));r.eyes.forEach(e=>e.castShadow=false);
 const mo=mesh(new T.TorusGeometry(.11,.022,10,24,Math.PI),GL,0,.32,.47,h);mo.rotation.z=Math.PI;
 for(const s of[-1,1])mesh(cyl(.14,.14,.1),B,s*.63,.42,0,h).rotation.z=Math.PI/2;
 if(![0,7,8].includes(i)){mesh(cyl(.025,.025,.24),G,0,.96,0,h);mesh(sph(.08),B,0,1.1,0,h)}
 r.arms=[-1,1].map(s=>{const a=grp(b,s*.56,.26,0);mesh(sph(.14),G,0,0,0,a);mesh(new T.CapsuleGeometry(.095,.36,6,16),A,0,-.3,0,a);const hand=grp(a,0,-.6,0);mesh(sph(.14),dark?W:K,0,0,0,hand);a.hand=hand;return a});
 const [L,Rr]=r.arms;r.prop=()=>{};
 const P=[
 ()=>{const c=mesh(sph(.52),B,.1,.92,0,h);c.scale.set(1.05,.3,1);c.rotation.z=-.22;mesh(cyl(.03,.03,.14),B,.14,1.1,0,h); // director: beret + clapper
  const k=grp(Rr.hand,.05,-.02,.22);mesh(box(.86,.6,.07,.02),K,0,.2,0,k);mesh(new T.PlaneGeometry(.78,.36),label('ACTION',256,118,'#141416','#fff',78),0,.13,.045,k);const top=grp(k,-.42,.52,0);for(let j=0;j<6;j++)mesh(box(.143,.13,.07,.01),j%2?K:W,.07+j*.143,.06,0,top);
  r.prop=t=>{top.rotation.z=.55*Math.abs(Math.sin(t*5.2))};r.pose=[.25,-1.15]},
 ()=>{const ring=grp(g,0,1.66,-.75);mesh(new T.TorusGeometry(1.02,.085,14,64),B,0,0,0,ring);mesh(cyl(.04,.04,.6),G,0,-1.35,0,ring); // creator: ring light + phone
  const p=grp(Rr.hand,0,.05,.18);mesh(box(.44,.8,.07,.05),G,0,.25,0,p);const s=mesh(new T.PlaneGeometry(.38,.72),label('REEL',190,360,'#2F5BFF','#fff',78),0,.25,.04,p);p.rotation.y=-.15;r.pose=[.4,-1.5]},
 ()=>{const s=grp(Rr.hand,.05,.05,.2);r.bl=[-1,1].map(k=>{const q=grp(s);const b=mesh(box(.13,1.15,.05,.02),G,0,.6,k*.03,q);mesh(new T.TorusGeometry(.17,.05,12,30),B,k*.12,-.2,k*.03,q);return q});mesh(cyl(.05,.05,.16),K,0,.06,0,s).rotation.x=Math.PI/2; // cutter: scissors + film strip
  const f=grp(g,-1.02,.72,.3);for(let j=0;j<5;j++){const c=grp(f,0,j*.34-.4,0);mesh(box(.48,.31,.04,.01),K,0,0,0,c);mesh(box(.32,.22,.05,.01),j==2?B:W,0,0,.005,c)}r.film=f;
  r.prop=t=>{const a=.14+.26*Math.abs(Math.sin(t*5.2));r.bl[0].rotation.z=a;r.bl[1].rotation.z=-a};r.pose=[.75,-1.25]},
 ()=>{r.h=[0,1,2,3].map(j=>{const sh=new T.Shape();sh.moveTo(0,-.2);sh.bezierCurveTo(-.36,.04,-.2,.3,0,.12);sh.bezierCurveTo(.2,.3,.36,.04,0,-.2);const m=mesh(new T.ExtrudeGeometry(sh,{depth:.06,bevelEnabled:true,bevelSize:.025,bevelThickness:.025,bevelSegments:3}),j%2?W:B,0,0,0,g);return m}); // social: hearts
  const p=grp(Rr.hand,0,.05,.18);mesh(box(.46,.8,.07,.05),G,0,.25,0,p);mesh(new T.PlaneGeometry(.4,.72),label('+1',190,340,'#fff','#2F5BFF',130),0,.25,.04,p);
  r.prop=t=>r.h.forEach((m,j)=>{const u=(t*.55+j*.25)%1;m.position.set((j%2?1:-1)*(1.02+.12*Math.sin(u*6+j)),1.1+u*1.7,.1);m.scale.setScalar(1.25*Math.sin(Math.PI*Math.min(1,u*1.05)))});r.pose=[.5,-1.4]},
 ()=>{const m=grp(Rr.hand,0,.02,.2);const a=mesh(new T.TorusGeometry(.3,.12,16,36,Math.PI),B,0,.2,0,m);a.rotation.z=Math.PI;for(const s of[-1,1]){mesh(cyl(.12,.12,.24),B,s*.3,.31,0,m);mesh(cyl(.122,.122,.16),W,s*.3,.5,0,m)} // leads: magnet pulls people
  r.pp=[0,1,2,3,4].map(j=>{const q=grp(g);mesh(sph(.12),j%2?W:K,0,.36,0,q);mesh(new T.ConeGeometry(.17,.36,24),j%2?W:K,0,.14,0,q);return q});
  r.prop=t=>r.pp.forEach((q,j)=>{const u=(t*.5+j*.2)%1,e=u*u;q.position.set(1.9*(1-e)+.72*e,(1-e)*(.1+j%3*.5)+2.35*e,.5+.35*(1-e)*(j%2?1:-1)+.1);q.scale.setScalar(1.15*Math.min(1,u*6,(1-u)*5));q.rotation.z=-u*.7});r.pose=[.3,-2.3]},
 ()=>{const m=grp(Rr.hand,0,.08,.15);m.rotation.set(0,.5,Math.PI/2);const c=mesh(new T.CylinderGeometry(.42,.12,.75,40,1,true),new T.MeshStandardMaterial({color:'#2F5BFF',roughness:.35,side:T.DoubleSide}),0,-.45,0,m);mesh(cyl(.13,.13,.18),W,0,0,0,m); // ads: megaphone
  r.wv=[0,1,2].map(()=>{const w=mesh(new T.TorusGeometry(.4,.025,10,40),B,0,0,0,m);w.rotation.x=Math.PI/2;return w});r.prop=t=>r.wv.forEach((w,j)=>{const u=(t*1.1+j/3)%1;w.position.y=-.9-u*.75;w.scale.setScalar((.8+u*.8)*(u<.92?1:.001))});r.pose=[.4,-1.75]},
 ()=>{for(const s of[-1,1])mesh(new T.TorusGeometry(.19,.03,10,36),W,s*.22,.47,.5,h);mesh(box(.1,.03,.03,.01),W,0,.49,.5,h); // analyst: glasses + growing bars
  r.b=[.45,.75,1.05,1.5].map((q,j)=>{const m=mesh(box(.3,1,.3,.05),j==3?B:j%2?K:W,(j<2?-1.45+j*.36:.72+j*.0+(j-2)*.36+.25),0,.25,g);m.H=q;return m});
  r.prop=(t,u)=>r.b.forEach((m,j)=>{const e=1-Math.pow(1-Math.min(1,Math.max(0,(u-.15-j*.12)/.5)),3),H=m.H*Math.max(.03,e)*(1+.03*Math.sin(t*5+j));m.scale.y=H;m.position.y=H/2});r.pose=[.2,-.9]},
 ()=>{const c=mesh(new T.SphereGeometry(.56,32,16,0,7,0,Math.PI/2),B,0,.72,0,h);c.scale.set(1.08,.75,.95);mesh(cyl(.72,.72,.05),B,0,.74,.08,h);mesh(box(.14,.1,1,.04),W,0,1.1,0,h); // web: hard hat + browser window
  const w=grp(g,.0,.55,1);r.w=w;mesh(box(1.7,1.02,.08,.05),W,0,0,0,w);mesh(box(1.7,.17,.1,.04),K,0,.43,0,w);[0,1,2].forEach(j=>mesh(sph(.035),j?W:B,-.74+j*.11,.43,.05,w));
  r.bk=[[-.42,.12,.66,.34,K],[.4,.2,.74,.12,G],[.4,.03,.74,.12,G],[-.4,-.28,.7,.2,B],[.4,-.28,.74,.2,G]].map(q=>mesh(box(q[2],q[3],.08,.03),q[4],q[0],q[1],.06,w));
  r.prop=(t,u)=>r.bk.forEach((m,j)=>{const e=1-Math.pow(1-Math.min(1,Math.max(0,(u-.25-j*.13)/.35)),3);m.position.z=.06+(1-e)*1.2;m.scale.setScalar(Math.max(.001,e))});r.pose=[1.15,-1.15]},
 ()=>{const f=mesh(cyl(.43,.5,.34),W,0,.98,0,h);mesh(cyl(.505,.51,.09),B,0,.87,0,h);mesh(cyl(.78,.78,.05),W,0,.83,0,h); // news: hat + microphone
  const m=grp(Rr.hand,0,.1,.12);mesh(cyl(.06,.05,.5),K,0,.1,0,m);mesh(sph(.17),G,0,.44,0,m);mesh(box(.26,.2,.26,.03),label('NEWS',128,98,'#2F5BFF','#fff',50),0,.2,0,m);
  const n=grp(L.hand,0,.05,.15);mesh(box(.6,.76,.04,.01),W,0,.05,0,n);mesh(new T.PlaneGeometry(.52,.66),label('KI-NEWS',200,254,'#fff','#141416',56),0,.05,.025,n);r.pose=[-.95,-1.55]}];
 const n0=g.children.length;P[i]();const ex=g.children.slice(n0);r.big=v=>ex.forEach(o=>o.visible=v);r.set=(t,u=9)=>{b.position.y=.92+.035*Math.sin(t*5.2*2+i);b.scale.set(1-.012*Math.sin(t*10.4+i),1+.015*Math.sin(t*10.4+i),1);h.rotation.set(.03*Math.sin(t*5.2+i),.16*Math.sin(t*2.6+i*1.3),.07*Math.sin(t*5.2+i));
  L.rotation.set(r.pose[0]<0?r.pose[0]:-.15,0,-(r.pose[0]<0?.2:r.pose[0])+.12*Math.sin(t*5.2));Rr.rotation.set(r.pose[1]+.08*Math.sin(t*5.2),0,.28);[L,Rr].forEach((a,k)=>{a.hand.rotation.x=-(k?r.pose[1]:a.rotation.x);});
  const bl=((t+i*.37)%1.9)<.09?.12:1;r.eyes.forEach(e=>e.scale.y=bl);r.prop(t,u)};return r}
export function stage(canvas,w,h){const R=new T.WebGLRenderer({canvas,alpha:true,antialias:true,preserveDrawingBuffer:true});R.setSize(w,h,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.02;R.setClearColor(0,0);
 const S=new T.Scene();S.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.55;
 const l=new T.DirectionalLight('#fff',2.6);l.position.set(4,8,6);l.castShadow=true;l.shadow.mapSize.set(1024,1024);Object.assign(l.shadow.camera,{left:-6,right:6,top:6,bottom:-6});l.shadow.radius=6;l.shadow.bias=-.0006;l.shadow.normalBias=.03;S.add(l,l.target);
 const f=new T.Mesh(new T.PlaneGeometry(80,40),new T.ShadowMaterial({opacity:.22}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;S.add(f);
 const C=new T.PerspectiveCamera(28,w/h,.1,100);return{R,S,C,l,f}}
