FONT='<link href="https://fonts.googleapis.com/css2?family=Allura&display=block" rel="stylesheet">'
def svg(p,acc): return f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="#f5f3ee" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
PHONE='<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/>'
GLOBE='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'
BAG='<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>'
CLOCK='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
PIN='<path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>'
CUP='<path d="M4 9h13v5a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3"/>'
ARROW='<svg width="70" height="30" viewBox="0 0 70 30" fill="none" stroke="#f5f3ee" stroke-width="2.4" stroke-linecap="round"><path d="M2 15h64M52 3l14 12-14 12"/></svg>'
def cell(ic,b,s,first=False): return f'<div class="cell{" first" if first else ""}">{svg(ic,"")}<div><b>{b}</b><span>{s}</span></div></div>'

seval=f'''<!doctype html><html><head><meta charset="utf-8">{FONT}<link rel="stylesheet" href="base.css"><style>
:root{{--acc:#E2742B}}
.price{{display:flex;align-items:baseline;gap:18px;font:700 50px/1 O;white-space:nowrap;text-transform:uppercase;margin-top:28px}}
.price .dots{{flex:1;border-bottom:3px dotted rgba(245,243,238,.45);transform:translateY(-10px)}}
.price em{{font-style:normal;color:var(--acc);font-size:78px}}
.qr{{flex:none;width:170px;height:170px;padding:10px;border:2px solid #f5f3ee;border-radius:14px;margin-right:36px;background:#000}}
.qr img{{width:100%;height:100%;display:block}}
</style></head><body>
<div class="ph" style="left:720px;top:96px;width:640px;height:1010px;background-image:url(p0.png)"></div>
<div class="ph" style="left:54px;top:1140px;width:700px;height:560px;background-image:url(p1.png);background-position:center 40%"></div>
<div class="ph" style="left:784px;top:1140px;width:576px;height:560px;background-image:url(p2.png)"></div>
<div class="left">
 <div class="mark"><svg width="60" height="70" viewBox="0 0 24 28" fill="none" stroke="#E2742B" stroke-width="1.5" stroke-linejoin="round"><path d="M12 2c1 4 6 6 6 13a6 6 0 0 1-12 0c0-3 1.5-5 3-6 0 2 1 3 2 3 0-4-1-7 1-10z"/></svg>
 <span class="name">Dein Imbiss</span><span class="rule"><i></i><i></i><i></i></span></div>
 <h1>Döner<br>Angebot</h1>
 <div style="margin-top:46px">
  <div class="price">Hähnchendöner<span class="dots"></span><em>5 €</em></div>
  <div class="price">Kalbsdöner<span class="dots"></span><em>6 €</em></div>
 </div>
 <div class="hr"></div>
 <p class="body">Das Angebot gilt nicht für Lieferung.<br>Online bestellen geht natürlich trotzdem.</p>
</div>
<div class="bar"><div class="qr"><img src="qr.png"></div>
 {cell(BAG,"Jetzt online bestellen","QR-Code scannen",True)}
 {cell(CLOCK,"Täglich geöffnet","ab 11 Uhr")}
 {cell(PIN,"Abholen","oder vor Ort essen")}
</div>
<div class="script" style="right:90px;top:1590px">Guten Appetit</div>
</body></html>'''

albino=f'''<!doctype html><html><head><meta charset="utf-8">{FONT}<link rel="stylesheet" href="base.css"><style>
:root{{--acc:#C9A36A}}
.mark .city{{font:500 22px/1 G;letter-spacing:.5em;color:#cfcbc2;margin-top:-4px}}
.sub-script{{font:400 84px/1 'Allura',cursive;color:var(--acc);margin:14px 0 0 6px}}
.arrow{{border-color:#f5f3ee}}
</style></head><body>
<div class="ph" style="left:720px;top:96px;width:640px;height:1010px;background-image:url(p3.png)"></div>
<div class="ph" style="left:54px;top:1140px;width:700px;height:560px;background-image:url(p4.png);background-position:center 35%"></div>
<div class="ph" style="left:784px;top:1140px;width:576px;height:560px;background-image:url(p5.png)"></div>
<div class="left">
 <div class="mark"><svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#C9A36A" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{CUP}</svg>
 <span class="name">Dein Café</span><span class="city">BEISPIEL</span><span class="rule"><i></i><i></i><i></i></span></div>
 <h1 style="margin-top:70px">Nudel-<br>gerichte</h1>
 <div class="sub-script">jetzt bei uns</div>
 <div class="tri" style="margin-top:44px">Penne oder Spaghetti.<br>Drei Saucen.<br>Du wählst.</div>
 <div class="hr"></div>
 <p class="body">Vegane Sauce, Bolognese<br>oder Champignons.</p>
</div>
<div class="bar"><div class="arrow">{ARROW}</div>
 {cell(CLOCK,"Frühstück &amp; Brunch","von 8 bis 18 Uhr",True)}
 {cell(PIN,"Dein Café","mitten in der Stadt")}
 {cell(CUP,"Auch bei uns","Manti, Börek, Baklava")}
</div>
<div class="script" style="right:90px;top:1596px">Komm vorbei</div>
</body></html>'''
open('premium_a.html','w').write(seval);open('premium_b.html','w').write(albino)
