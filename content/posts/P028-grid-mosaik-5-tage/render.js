// Rendert mosaik.html (3104x4050) und schneidet 9 Kacheln 1080x1350 (4:5) + Raster-Vorschau.
const {chromium}=require('playwright');const path=require('path');const {execSync}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:3104,height:4050}});
await p.goto('file://'+path.resolve('mosaik.html'));await p.waitForTimeout(2500);
await p.locator('#m').screenshot({path:'gross.png'});await b.close();
execSync('mkdir -p kacheln');
for(let r=0;r<3;r++)for(let c=0;c<3;c++){const n=r*3+c+1;
 execSync(`ffmpeg -v error -y -i gross.png -vf "crop=1080:1350:${c*1012}:${r*1350}" -q:v 2 kacheln/k${n}.jpg`);}
// Profil-Vorschau: 3:4-Ausschnitt je Kachel, 2-px-Fugen
execSync(`ffmpeg -v error -y -i gross.png -vf "crop=3036:4050:34:0,scale=1012:1350" -q:v 3 vorschau_gross.jpg`);
})();
