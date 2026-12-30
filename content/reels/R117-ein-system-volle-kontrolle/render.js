// node render.js <root with node_modules and reel/> <out> [t,t,...] ; serves files locally because of ES modules
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const root=path.resolve(process.argv[2]),out=process.argv[3],only=process.argv[4],fps=30,ty={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg'};
const sv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':ty[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);await new Promise(r=>sv.on('listening',r));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),K=4;
const page=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));await p.goto(`http://localhost:${sv.address().port}/reel/reel.html`);await p.waitForFunction('window.ready',null,{timeout:60000});return p};
const run=async ts=>{if(!ts.length)return;const p=await page();for(const [t,n] of ts){const f=out+'/'+n+'.jpg';if(!only&&fs.existsSync(f))continue;await p.evaluate(t=>window.setT(t),t);await p.screenshot({path:f,type:'jpeg',quality:94})}};
let L;if(only)L=only.split(',').map((t,i)=>[+t,'s'+String(i).padStart(2,'0')]);else{const p=await page(),d=await p.evaluate(()=>window.DUR);await p.close();L=[...Array(Math.round(d*fps)).keys()].map(i=>[i/fps,'f'+String(i).padStart(4,'0')])}
console.time('t');await Promise.all([...Array(K)].map((_,k)=>run(L.filter((_,i)=>i%K==k))));console.timeEnd('t');await b.close();sv.close()})();
