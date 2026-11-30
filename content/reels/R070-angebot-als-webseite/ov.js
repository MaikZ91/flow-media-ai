const {chromium}=require('playwright');
const HEAD=`<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Inter:wght@500;600;700&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif}
.k{font:700 34px Inter;letter-spacing:.14em;text-transform:uppercase;color:#cfd8ff}
h1{font:700 120px/1.12 Oswald;text-transform:uppercase}h1 span,.card b span{background:#2F5BFF;padding:0 .12em;border-radius:6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.c{position:absolute;left:70px;right:70px}
.card{position:absolute;left:54px;right:54px;top:150px;background:#0A0A0A;border:2px solid #2a2a2a;border-radius:26px;padding:34px 40px 36px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.card .n{font:700 34px Inter;color:#8ea4ff;letter-spacing:.12em;text-transform:uppercase}
.card b{display:block;font:700 78px/1.12 Oswald;text-transform:uppercase;margin-top:8px}
.card p{font:600 38px/1.3 Inter;color:#cfcfcf;margin-top:12px}
.tag{position:absolute;right:54px;bottom:300px;font:600 26px Inter;color:#fff;background:rgba(0,0,0,.55);padding:8px 16px;border-radius:999px}
s{text-decoration-thickness:8px;text-decoration-color:#ff4d4d}
</style></head><body>`;
const O={
o1:`<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.75) 0%,rgba(0,0,0,0) 16%,rgba(0,0,0,0) 50%,rgba(0,0,0,.88) 70%,rgba(0,0,0,.92) 100%)"></div>
<img src="logo_flow.png" style="position:absolute;left:70px;top:150px;height:46px"><div class="k" style="position:absolute;left:70px;top:220px">Tag 8/31 · Mein Learning der Woche</div><div class="c" style="top:1060px"><h1>Ich schicke keine <span><s>PDF</s></span>-Angebote mehr.</h1></div><div class="tag">Clip mit KI animiert</div>`,
o2:`<div class="card"><div class="n">Sondern</div><b>Eine Seite, die man <span>erlebt.</span></b><p>Das Angebot als Live-Vorschau.</p></div><div class="tag">Beispielseite · Bilder KI</div>`,
o3:`<div class="card"><div class="n">Learning 1</div><b>Erst den <span>Pain</span> finden.</b><p>Im Erstgespräch: Was fehlt wirklich?</p></div><div class="tag">Beispielseite · Bilder KI</div>`,
o4:`<div class="card"><div class="n">Learning 2</div><b>Zeigen statt <span>beschreiben.</span></b><p>Das Ergebnis läuft schon im Angebot.</p></div><div class="tag">Beispielseite · Beispieldaten</div>`,
o5:`<div class="card"><div class="n">Learning 3</div><b>Ein Link. <span>Alles drin.</span></b><p>Klicken statt PDF durchblättern.</p></div><div class="tag">Beispielseite · Bilder KI</div>`,
o6:`<div style="position:absolute;inset:0;background:#0A0A0A"></div><img src="logo_flow.png" style="position:absolute;left:70px;top:300px;height:50px"><div class="c" style="top:520px"><div class="k" style="color:#9a9a9a">Tag 8/31 · #31TageSichtbar</div><h1 style="margin-top:22px;font-size:128px">Dein Angebot ist dein erster <span>Prototyp.</span></h1><p style="font:600 48px/1.35 Inter;color:#d6d6d6;margin-top:40px">Erst verstehen, dann zeigen, dann verkaufen.</p><p style="font:700 64px Oswald;text-transform:uppercase;margin-top:70px">Mehr davon in der Community · Link in Bio</p></div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,h] of Object.entries(O)){require('fs').writeFileSync(k+'.html',HEAD+h+'</body></html>');await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(900);await p.screenshot({path:k+'.png',omitBackground:k!=='o6'})}
await b.close()})();
