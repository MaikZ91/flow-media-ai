const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),out=process.argv[2],only=process.argv[3],fps=30,T=12.8,N=Math.round(fps*T),K=4;
const job=async(ts,name)=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/reel.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(const [t,n] of ts){await p.evaluate(t=>setT(t),t);await p.screenshot({path:out+'/'+n+'.jpg',type:'jpeg',quality:95})}};
if(only)await job(only.split(',').map((t,i)=>[+t,'s'+i]));
else await Promise.all([...Array(K)].map((_,k)=>job([...Array(N).keys()].filter(i=>i%K==k).map(i=>[i/fps,'f'+String(i).padStart(4,'0')]))));
await b.close()})();
