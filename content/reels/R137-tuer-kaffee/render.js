const DUR=+require("fs").readFileSync(__dirname+"/dur.txt","utf8");
const {chromium}=require('playwright');(async()=>{const [,,a,z]=process.argv,b=await chromium.launch(),only=a&&!z&&a;const K=only?3:1;
const N=Math.round(DUR*30),L=only?a.split(',').map((t,i)=>[+t,`still/${pad(i)}.jpg`]):[...Array(N).keys()].slice(+a,+z).map(i=>[i/30,`f/${String(i).padStart(4,'0')}.jpg`]);function pad(i){return String(i).padStart(2,'0')}
await Promise.all([...Array(K)].map(async(_,k)=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));await p.goto('file://'+__dirname+'/reel.html');await p.waitForFunction('window.ready');
for(const [t,f] of L.filter((_,i)=>i%K==k)){await p.evaluate(t=>setT(t),t);await p.screenshot({path:f,type:'jpeg',quality:94})}}));await b.close();console.log(L.length)})()
