"""R069 · Teaser „Tag 1 läuft – steig noch ein“ (7 Days AI Challenge, 30.11.2026). Storyboard gpt_image_2_6 high aus Maiks Fotos,
MAGI-2 15 s mit Ton (magi_raw.mp4). Trailer-Texte im Silber-Look der Challenge, ohne Preis."""
import subprocess, pathlib
D = pathlib.Path(__file__).parent
DUR = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(D / "magi_raw.mp4")]))
HEAD = """<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Montserrat:wght@600&family=Inter:wght@500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;height:1920px;position:relative;color:#fff;font-family:Inter,sans-serif}
.k{font:600 30px Montserrat;letter-spacing:.32em;text-transform:uppercase;color:rgba(255,255,255,.85)}
h1{font:700 150px/1 Oswald;text-transform:uppercase;margin-top:16px;background:linear-gradient(100deg,#9a9aa0 0%,#ffffff 30%,#b9b9c0 55%,#ffffff 80%);-webkit-background-clip:text;background-clip:text;color:transparent}
.t{font:600 64px/1.15 Oswald;text-transform:uppercase}
.s{font:500 36px/1.4 Inter;color:rgba(255,255,255,.85);margin-top:16px}
.gt{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.75) 0%,rgba(0,0,0,0) 34%,rgba(0,0,0,0) 62%,rgba(0,0,0,.8) 100%)}
.c{position:absolute;left:80px;right:80px}
</style></head><body>"""
P = {
 "o1": '<div class="gt"></div><div class="c" style="top:270px"><div class="k">7 Days AI Challenge</div><h1>Tag 1<br>läuft.</h1></div>',
 "o2": '<div class="gt"></div><div class="c" style="bottom:420px"><div class="t">Heute: dein KI-Workspace</div><div class="s">und deine erste Projektkarte.</div></div>',
 "o3": '<div class="gt"></div><div class="c" style="bottom:420px"><div class="t">7 Tage.<br>15 Minuten am Tag.</div></div>',
 "o4": '<div class="gt"></div><div class="c" style="bottom:420px"><div class="t">Du kannst noch<br>einsteigen.</div></div>',
 "o5": '<div class="c" style="top:560px;text-align:center"><img src="logo_flow.png" style="height:46px;margin:0 auto 40px;display:block"><div class="k">7 Days AI Challenge</div></div><div class="c" style="top:1180px;text-align:center"><h1 style="font-size:110px">Steig noch ein.</h1><div class="s" style="margin-top:26px;letter-spacing:.2em;text-transform:uppercase;font-size:32px">Link in der Bio</div></div>',
}
T = [(0, 2.45, "o1"), (2.55, 7.4, "o2"), (7.5, 9.95, "o3"), (10.05, 12.4, "o4"), (12.6, DUR, "o5")]
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for k, body in P.items():
        f = D / "_o.html"; f.write_text(HEAD + body + "</body></html>", encoding="utf-8"); pg.goto(f.resolve().as_uri()); pg.wait_for_timeout(1200)
        pg.screenshot(path=str(D / f"{k}.png"), omit_background=True)
    b.close(); (D / "_o.html").unlink()
inp = ["-i", str(D / "magi_raw.mp4")]
fc = "[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v0];"
last = "v0"
for i, (a, e, k) in enumerate(T):
    inp += ["-loop", "1", "-t", f"{DUR}", "-i", str(D / f"{k}.png")]
    fc += f"[{i+1}:v]format=rgba,fade=t=in:st={a}:d=0.25:alpha=1[t{i}];[{last}][t{i}]overlay=0:0:enable='between(t,{a},{e})'[v{i+1}];"
    last = f"v{i+1}"
fc += f"[{last}]format=yuv420p[out];[0:a]afade=t=out:st={DUR-0.5}:d=0.5[a]"
subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", fc, "-map", "[out]", "-map", "[a]", "-t", f"{DUR:.2f}",
                "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "slow", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(D / "R069.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1.0", "-i", str(D / "R069.mp4"), "-frames:v", "1", str(D / "cover.jpg")], check=True)
print("ok", round(DUR, 2))
