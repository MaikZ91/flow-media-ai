const {chromium}=require('playwright');
const HEAD=`<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@500;600;700&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif;background:radial-gradient(900px 900px at 50% 45%,#2a2a2e 0%,#0b0b0c 60%,#050505 100%)}
body.tr{background:transparent}
.silver{background:linear-gradient(100deg,#8d8d93 0%,#f4f4f6 28%,#a9a9b0 50%,#fff 72%,#8d8d93 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.k{font:600 32px Inter;letter-spacing:.16em;text-transform:uppercase;color:#bdbdc4}
h1{font:700 104px/1.12 Oswald;text-transform:uppercase}
.logo{position:absolute;left:70px;top:150px;height:44px}
.lab{position:absolute;left:70px;right:70px;top:230px}
.card{position:absolute;left:50%;top:51%;transform:translate(-50%,-50%) rotate(var(--r,0deg));max-width:900px;max-height:940px;border-radius:22px;box-shadow:0 40px 120px rgba(0,0,0,.7),0 0 0 2px rgba(255,255,255,.12)}
.sub{position:absolute;left:70px;right:70px;bottom:300px;font:600 40px/1.3 Inter;color:#e6e6ea}
.grid{position:absolute;left:60px;right:60px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.grid img{width:100%;height:450px;object-fit:cover;object-position:top;border-radius:18px;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.line{height:2px;background:linear-gradient(90deg,transparent,#fff,transparent);margin:40px 0;opacity:.6}
</style></head><body`;
const S={
 t1:` class="tr"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.8) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,0) 70%,rgba(0,0,0,.7) 100%)"></div><img class="logo" src="logo_flow.png"><div class="lab"><div class="k">7 Days AI Challenge · Tag 1</div><h1 style="margin-top:18px">Gestern <span class="silver">angeteasert.</span></h1></div><div class="sub" style="font:700 76px/1.1 Oswald;text-transform:uppercase">Heute die Ergebnisse ↓</div>`,
 grid:`><img class="logo" src="logo_flow.png"><div class="lab"><div class="k">Nach Tag 1</div><h1 style="margin-top:14px;font-size:96px">4 Ideen. <span class="silver">4 Projektkarten.</span></h1></div><div class="grid"><img src="c1.jpg"><img src="c2.jpg"><img src="c3.jpg"><img src="c4.png"></div><div class="sub" style="bottom:240px">Gebaut von Teilnehmenden, mit ihrem eigenen KI-Agenten.</div>`,
 p1:`><img class="logo" src="logo_flow.png"><div class="lab"><div class="k">Projektkarte 01</div></div><img class="card" style="--r:-1.5deg" src="c1.jpg"><div class="sub">Begleitung für Menschen, für die Krebs Teil des Lebens ist.</div>`,
 p2:`><img class="logo" src="logo_flow.png"><div class="lab"><div class="k">Projektkarte 02</div></div><img class="card" style="--r:1.5deg" src="c2.jpg"><div class="sub">Monatsreporting für die Geschäftsführung.</div>`,
 p3:`><img class="logo" src="logo_flow.png"><div class="lab"><div class="k">Projektkarte 03</div></div><img class="card" style="--r:-1deg" src="c3.jpg"><div class="sub">Business-Coaching für Unternehmerinnen in der Fitnessbranche.</div>`,
 p4:`><img class="logo" src="logo_flow.png"><div class="lab"><div class="k">Projektkarte 04</div></div><img class="card" style="--r:1deg;max-width:980px" src="c4.png"><div class="sub">Lichtblicke: Zugang zu sich selbst finden.</div>`,
 sum:`><img class="logo" src="logo_flow.png"><div class="lab" style="top:560px"><div class="k">Tag 1 geschafft</div><h1 style="margin-top:22px">KI-Workspace <span class="silver">eingerichtet.</span></h1><div class="line"></div><h1>Erste Projektkarte <span class="silver">gebaut.</span></h1></div>`,
 end:`><img class="logo" src="logo_flow.png"><div class="lab" style="top:470px"><div class="k">Morgen · Tag 2</div><h1 style="margin-top:22px;font-size:120px">Dein Agent <span class="silver">kennt dich.</span></h1><p style="font:600 44px/1.35 Inter;color:#d6d6d6;margin-top:30px">Wir schreiben das Handbuch für deinen Agenten: die CLAUDE.md.</p><div class="line"></div><p style="font:700 66px/1.15 Oswald;text-transform:uppercase">Du kannst noch einsteigen.<br><span class="silver">Link in Bio</span></p></div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(S)){require('fs').writeFileSync(k+'.html',HEAD+h+'</body></html>');await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(900);await p.screenshot({path:k+'.png',omitBackground:k==='t1'})}
await b.close()})();
