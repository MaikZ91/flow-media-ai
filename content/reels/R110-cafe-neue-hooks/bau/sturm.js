// Zettelsturm: laeuft ueber reel.html (t < 3.5 s); Maik selbst bleibt unveraendert
(()=>{const R=THREE,W=1080,H=1920,CZ=2400,FREEZE=1.42,GO=2.4;
const mk=(id,z,css)=>{const e=document.createElement('canvas');e.width=W;e.height=H;e.id=id;e.style.cssText=`position:absolute;left:0;top:0;z-index:${z};${css||''}`;document.body.appendChild(e);return e};
const back=mk('cb',1),per=document.createElement('img');per.id='mm';per.style.cssText='position:absolute;inset:0;width:1080px;height:1920px;transform-origin:50% 34%;z-index:2';document.body.appendChild(per);
const front=mk('cf',3,'filter:drop-shadow(0 26px 22px #0007)'),near=mk('cn',4,'filter:blur(9px)');document.querySelector('#sh').style.zIndex=5;
const gl=new R.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});gl.setSize(W,H);gl.outputEncoding=R.sRGBEncoding;
const cam=new R.PerspectiveCamera(2*Math.atan(H/2/CZ)*180/Math.PI,W/H,10,6000);cam.position.z=CZ;
const sc=new R.Scene();sc.add(new R.HemisphereLight(0xffe9cf,0x5a4636,.72));const dl=new R.DirectionalLight(0xffdcb0,.62);dl.position.set(300,900,900);sc.add(dl);
let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647,u=(a,b)=>a+(b-a)*rnd();
const LB=[['Kunden finden','Angebot','E-Mails','Anfragen','Rechnung'],['Posting','Reel schneiden','Ideen','Newsletter','Caption'],['Website','Texte','Impressum','Bilder','Preise'],['Termine','App-Idee','To-dos','Buchung','Notizen']];
const COL={a4:'#fbf7ee',gelb:'#ffe27a',blau:'#2F5BFF',rosa:'#ffd2b0'};
function tex(t,k){const c=document.createElement('canvas'),a=k=='a4';c.width=512;c.height=a?700:512;const g=c.getContext('2d');g.fillStyle=COL[k];g.fillRect(0,0,c.width,c.height);const ink=k=='blau'?'#fff':'#16130f';g.fillStyle=ink;
 let f=a?104:118;g.font=`700 ${f}px Oswald`;const ws=t.split(/ /),w=Math.max(...ws.map(x=>g.measureText(x.toUpperCase()).width));if(w>430)f*=430/w;g.font=`700 ${f}px Oswald`;
 if(a){ws.forEach((x,i)=>g.fillText(x.toUpperCase(),40,130+i*f*1.12));const y0=130+(ws.length-1)*f*1.12+60;g.fillStyle='#2F5BFF';g.fillRect(40,y0,120,9);g.fillStyle='#0003';for(let y=y0+62;y<650;y+=46)g.fillRect(40,y,300+130*((y*7)%10)/10,11)}
 else{g.textAlign='center';ws.forEach((x,i)=>g.fillText(x.toUpperCase(),256,256+f*.36+(i-(ws.length-1)/2)*f*1.12));g.fillStyle='#0000000d';g.fillRect(0,0,512,70)}
 const x=new R.CanvasTexture(c);x.encoding=R.sRGBEncoding;x.anisotropy=8;return x}
const P=[];function add(fam,i,k,t){const a=k=='a4',w=a?u(205,245):u(165,195),h=a?w*1.37:w,g=new R.PlaneGeometry(w,h,14,14),p=g.attributes.position,b=u(.12,.26)*(rnd()<.5?-1:1),b2=u(-.1,.1);
 for(let n=0;n<p.count;n++){const x=p.getX(n)/w,y=p.getY(n)/h;p.setZ(n,w*(b*4*(x*x)*.5+b*y*y*1.6+b2*x*y*4))}g.computeVertexNormals();
 const m=new R.Mesh(g,new R.MeshStandardMaterial({map:tex(t,k),side:R.DoubleSide,roughness:.9}));sc.add(m);
 P.push({m,fam,card:i,a0:u(0,6.283),w:u(3.4,4.6),R:u(430,620),b:0,rx:u(-.5,.5),ry:u(-.6,.6),rz:u(-.5,.5),wx:u(-2.6,2.6),wy:u(-2.6,2.6),wz:u(-1.6,1.6),d:u(0,.1),sc:1})}
const ks=['a4','gelb','a4','rosa','a4'];let n=0;LB.forEach((l,i)=>l.forEach((t,j)=>{add(['hoch','tief','hoch','seite','tief'][(j+i)%5],i,(i*5+j)%9==4?'blau':ks[(j+i*2)%5],t)}));
['hoch','tief','seite'].forEach(f=>{const q=P.filter(p=>p.fam==f);q.forEach((p,j)=>{p.a0=6.283*j/q.length+u(-.25,.25);p.b=f=='hoch'?170+520*((j*3)%q.length)/q.length+u(-30,30):f=='tief'?1090+560*((j*3)%q.length)/q.length:0;p.w=f=='hoch'?u(3.6,4.4):u(3.9,4.8);p.j=j})});
[['Rechnung',-1,250],['Angebot',1,1640],['E-Mails',-1,1500]].forEach(([t,dir,y],i)=>{add('nah',i,i==1?'gelb':'a4',t);const p=P[P.length-1];p.dir=dir;p.y=y;p.i=i});
const c=x=>Math.max(0,Math.min(1,x)),ph=t=>{if(t<FREEZE-.3)return t;const x=Math.min(.5,t-FREEZE+.3)/.5;return FREEZE-.3+.5*(x-x*x*x/3-x*x*0)*.62+Math.max(0,t-FREEZE-.2)*.05};
const C=[[290,1286],[790,1286],[290,1488],[790,1488]];
function pose(p,t){const m=p.m,q=ph(t),g=t;let x,y,z;
 if(p.fam=='nah'){const v=(t-[.0,.42,.95][p.i])/.42+.5;m.visible=v>0&&v<1&&t<1.55;x=540+p.dir*(v-.5)*2300;y=p.y+Math.sin(v*3)*90;z=1100;m.position.set(x-540,960-y,z);m.rotation.set(p.rx+q*2,p.ry+q*1.5,p.rz+q*2);m.scale.setScalar(1.25);p.L=2;return}
 const th=p.a0+p.w*q;
 if(p.fam=='hoch'){x=540+p.R*1.0*Math.cos(th);z=-380+230*Math.sin(th);y=p.b+70*Math.sin(th*1.0)+24*Math.sin(q*5+p.a0*3)}
 else if(p.fam=='tief'){x=540+p.R*.98*Math.cos(th);z=400*Math.sin(th);y=p.b+70*Math.sin(th)+20*Math.sin(q*5+p.a0*3)}
 else{const sd=p.j%2?1:-1;x=540+sd*(405+70*Math.cos(th));z=120+160*Math.sin(th);y=((p.a0/6.283*1500+q*1050*(sd>0?-1:1))%1500+1500)%1500+100}
 let rx=p.rx+p.wx*.5*Math.sin(q*3.1+p.a0),ry=p.ry+.55*Math.sin(q*2.7+p.a0*2),rz=p.rz+p.wz*.32*Math.sin(q*2.3+p.a0),k=1;
 const st=GO+.02+p.card*.27+p.d,e=c((g-st)/.34);m.visible=e<1;
 if(e>0){const o=e*e*(3-2*e),[cx,cy]=C[p.card],bu=Math.sin(o*3.14159);const sx=x<540?-1:1;x+=(cx-x)*o+sx*170*bu*(p.fam=='hoch'?1:.2);y+=(cy-y)*o;z+=(60-z)*o+260*bu*(o>.35?1:o/.35);rx*=1-o;ry*=1-o;rz*=1-o;k=1-.45*o}
 m.position.set(x-540,960-y,z);m.rotation.set(rx,ry,rz);m.scale.setScalar(k);p.L=z>0&&!(p.fam=="hoch"&&y<985&&Math.abs(x-540)<340)?1:0}
const SUB=6,cx=[back,front,near].map(e=>e.getContext('2d'));
window.sturm=async t=>{const on=t<3.75;[back,front,near,per].forEach(e=>e.style.display=on?'block':'none');if(!on)return;
 cx.forEach(g=>{g.clearRect(0,0,W,H);g.globalCompositeOperation='lighter';g.globalAlpha=1/SUB});
 for(let k=0;k<SUB;k++){const tt=Math.max(0,t+(k/SUB-.5)*.6/30);P.forEach(p=>pose(p,tt));const vis=P.map(p=>p.m.visible);for(let L=0;L<3;L++){if(!P.some((p,i)=>vis[i]&&p.L==L))continue;P.forEach((p,i)=>p.m.visible=vis[i]&&p.L==L);gl.render(sc,cam);cx[L].drawImage(gl.domElement,0,0)}}
 per.src=`mw/${String(Math.floor(t*30+.01)+1).padStart(4,'0')}.webp`;per.style.transform=document.querySelector('#v').style.transform;await per.decode()};
})();
