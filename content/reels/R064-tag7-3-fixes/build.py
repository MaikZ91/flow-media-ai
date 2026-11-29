"""R064 · Tag 7/31 · Mini-Tutorial: „Claude klingt nicht nach dir? 3 Fixes.“
B-Roll: MAGI-2-Clip (Hände an Tastatur, KI, gekennzeichnet). Tipps aus Maiks echtem Setup.
Musik: MZ.9 – Independence 2.1 (ab 3 s)."""
import subprocess, pathlib
D = pathlib.Path(__file__).parent; R = D.parents[1]
CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,.85) 0%,rgba(10,10,10,.25) 22%,rgba(10,10,10,.15) 45%,rgba(10,10,10,.8) 68%,rgba(10,10,10,.95) 100%)}
.dk{position:absolute;inset:0;background:rgba(10,10,10,.62)}
.c{position:absolute;left:70px;right:70px}.k{font:700 36px Montserrat;text-transform:uppercase;letter-spacing:.05em;color:rgba(255,255,255,.85)}
h1{font:700 118px/1.32 Oswald;text-transform:uppercase;margin-top:8px}h1 span{background:#2F5BFF;padding:.02em .12em 0;border-radius:6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.n{font:700 200px/1 Oswald;color:#2F5BFF}.t{font:700 96px/1.32 Oswald;text-transform:uppercase;margin-top:10px}
.s{font:500 44px/1.42 Inter;color:rgba(255,255,255,.92);margin-top:26px}.s b{color:#fff;background:rgba(47,91,255,.35);padding:0 .15em;border-radius:4px}
.logo{position:absolute;left:70px;top:250px;height:40px}"""
O = {
 "o0": '<div class="g"></div><img class="logo" src="logo_flow.png"><div class="c" style="bottom:420px"><div class="k">Tag 7/31 · Mini-Tutorial</div><h1>Claude klingt<br>nicht nach dir?<br><span>3 Fixes.</span></h1></div>',
 "o1": '<div class="dk"></div><img class="logo" src="logo_flow.png"><div class="c" style="top:520px"><div class="n">01</div><div class="t">Gib ihm<br>dein Profil.</div><div class="s">Eine Datei: wer du bist, für wen du arbeitest, wie du klingst. Claude liest sie bei <b>jeder</b> Aufgabe mit.</div><div class="s" style="font-size:36px;color:rgba(255,255,255,.65)">Bei mir: CLAUDE.md im Projektordner.</div></div>',
 "o2": '<div class="dk"></div><img class="logo" src="logo_flow.png"><div class="c" style="top:520px"><div class="n">02</div><div class="t">Mach einen<br>Skill draus.</div><div class="s">Was du öfter brauchst, schreibst du <b>einmal</b> als Anleitung. Dann sieht jeder Post gleich nach dir aus.</div><div class="s" style="font-size:36px;color:rgba(255,255,255,.65)">Bei mir: der Skill „Creative Director“.</div></div>',
 "o3": '<div class="dk"></div><img class="logo" src="logo_flow.png"><div class="c" style="top:520px"><div class="n">03</div><div class="t">Korrektur<br>= Regel.</div><div class="s">Jedes „Nee, so nicht“ kommt als Regel in die Datei. Dann passiert der Fehler <b>kein zweites Mal</b>.</div></div>',
 "o4": '<div class="dk"></div><img class="logo" src="logo_flow.png"><div class="c" style="top:600px"><h1 style="font-size:104px">Speichern.<br>Heute <span>ausprobieren.</span></h1><div class="s">Welcher Fix fehlt dir noch?<br>Schreib mir die Nummer 👇</div></div>',
}
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for k, body in O.items():
        f = D / "_o.html"
        f.write_text(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@700&family=Inter:wght@500&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
        pg.goto(f.resolve().as_uri()); pg.wait_for_timeout(1200); pg.screenshot(path=str(D / f"{k}.png"), omit_background=True)
    b.close(); (D / "_o.html").unlink()
B = 60 / 144 * 8  # 8 Beats ≈ 3,33 s
T = [2.6, B + 0.4, B + 0.4, B, 2.6]  # Hook, 3 Tipps, Ende
tot = sum(T); st = [sum(T[:i]) for i in range(5)]
V = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p,setsar=1"
fc = (f"[0:v]trim=0:{T[0]},setpts=PTS-STARTPTS,{V}[h];"
      f"[1:v]setpts=2*PTS,{V},boxblur=6:1,trim=0:{tot - T[0]},setpts=PTS-STARTPTS[bg];"
      f"[h][2:v]overlay[a0];"
      f"[bg][3:v]overlay=enable='lt(t,{T[1]})'[b1];[b1][4:v]overlay=enable='between(t,{T[1]},{T[1]+T[2]})'[b2];"
      f"[b2][5:v]overlay=enable='between(t,{T[1]+T[2]},{T[1]+T[2]+T[3]})'[b3];[b3][6:v]overlay=enable='gte(t,{T[1]+T[2]+T[3]})'[b4];"
      "[a0][b4]concat=n=2:v=1:a=0,format=yuv420p[v];"
      f"[7:a]atrim=start=3.0,asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st={tot-1}:d=1,volume=0.85[m];"
      f"[0:a]atrim=0:{T[0]},asetpts=PTS-STARTPTS,volume=0.7[ty];[m][ty]amix=inputs=2:duration=first:normalize=0[a]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(D / "magi_raw.mp4"), "-stream_loop", "3", "-i", str(D / "magi_raw.mp4"),
    *sum([["-i", str(D / f"o{i}.png")] for i in range(5)], []), "-i", str(R / "musik/eigene/mz9_independence-2-1.m4a"),
    "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{tot:.2f}",
    "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(D / "R064.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1.2", "-i", str(D / "R064.mp4"), "-frames:v", "1", str(D / "cover.jpg")], check=True)
print("ok", round(tot, 2))
