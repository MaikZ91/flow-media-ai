const {chromium}=require('playwright');(async()=>{const only=process.argv[2],b=await chromium.launch(),K=only?1:4;
const pg=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/reel.html');await p.waitForFunction('window.ready');return p};
const N=Math.round(14.9*30),L=only?only.split(',').map((t,i)=>[+t,`still/${String(i).padStart(2,'0')}.jpg`]):[...Array(N).keys()].map(i=>[i/30,`f/${String(i).padStart(4,'0')}.jpg`]);
await Promise.all([...Array(K)].map(async(_,k)=>{const p=await pg();for(const [t,f] of L.filter((_,i)=>i%K==k)){await p.evaluate(t=>setT(t),t);await p.screenshot({path:f,type:'jpeg',quality:94})}}));await b.close();console.log(L.length)})()
