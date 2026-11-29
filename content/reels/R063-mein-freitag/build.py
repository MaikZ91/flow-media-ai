"""R063 · „Mein Freitag, 18 Uhr.“ Persönliches Reel zum Flow Success Circle.
Echte Fotos von Maik (content/personal), Szene 1+4 = Münster-Foto mit MAGI-2 animiert (KI, gekennzeichnet).
Musik: MZ.9 – Falling Leaves (eigene). Szenen auf 4 Beats (108 BPM ≈ 2,22 s)."""
import subprocess, pathlib
D = pathlib.Path(__file__).parent; P = D.parents[1] / "personal"
CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif}
.g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,.8) 0%,rgba(10,10,10,.25) 24%,rgba(10,10,10,0) 38%,rgba(10,10,10,0) 55%,rgba(10,10,10,.8) 76%,rgba(10,10,10,.92) 100%)}
.c{position:absolute;left:70px;right:70px}.k{font:700 38px Montserrat;text-transform:uppercase;letter-spacing:.05em}
h1{font:700 128px/1.32 Oswald;text-transform:uppercase;margin-top:8px}h1 span{background:#2F5BFF;padding:.02em .12em 0;border-radius:6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.s{font:600 42px/1.35 Inter;color:rgba(255,255,255,.9);margin-top:22px}.logo{position:absolute;left:70px;top:250px;height:40px}
.chips{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}.chips b{font:700 36px Oswald;text-transform:uppercase;padding:12px 24px;border:3px solid #fff;border-radius:999px}"""
O = {
 "o1": '<div class="c" style="bottom:400px"><div class="k">Ab jetzt fest im Kalender</div><h1>Mein Freitag,<br><span>18 Uhr.</span></h1></div>',
 "o2": '<div class="c" style="bottom:400px"><h1>Ideen hab<br>ich <span>genug.</span></h1><div class="s">Was hilft: jemand, der nächste Woche nachfragt.</div></div>',
 "o3": '<div class="c" style="bottom:400px"><div class="k">Darum gibt es jetzt den</div><h1>Flow <span>Success</span><br>Circle</h1><div class="s">Projekt zeigen · Ziel für die Woche · nächsten Freitag berichten</div></div>',
 "o4": '<div class="c" style="bottom:400px"><h1>Kommst <span>du?</span></h1><div class="chips"><b>Fr. 18–19 Uhr</b><b>Bielefeld</b><b>Münster</b><b>online</b></div><div class="s">Für Gründer & Selbstständige · Link in Bio</div></div>',
}
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for k, body in O.items():
        f = D / "_o.html"
        f.write_text(f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@700&family=Inter:wght@600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><div class="g"></div><img class="logo" src="logo_flow.png">{body}</body></html>', encoding="utf-8")
        pg.goto(f.resolve().as_uri()); pg.wait_for_timeout(1200); pg.screenshot(path=str(D / f"{k}.png"), omit_background=True)
    b.close(); (D / "_o.html").unlink()

B = 60 / 108 * 4  # 2.222 s
T1, T2, T3, T4 = B * 1.5, B, B, B * 1.3
V = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p,setsar=1"
def kb(img, dur, z0, z1, y="ih/2-(ih/zoom/2)"):  # Ken Burns aus echtem Foto
    n = int(dur * 30)
    return (f"[{img}:v]scale=2160:-2,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='{y}':d={n}:s=1080x1920:fps=30,format=yuv420p,setsar=1")
fc = (f"[0:v]trim=0:{T1},setpts=PTS-STARTPTS,{V}[s1];"
      f"{kb(1, T2, 1.0, 1.12)}[s2];{kb(2, T3, 1.38, 1.28, 'ih*0.2')}[s3];"
      f"[0:v]trim=start={T1},setpts=(PTS-STARTPTS)*{T4/(5.2-T1):.3f},trim=0:{T4},{V}[s4];"
      "[s1][3:v]overlay[a1];[s2][4:v]overlay[a2];[s3][5:v]overlay[a3];[s4][6:v]overlay[a4];"
      "[a1][a2][a3][a4]concat=n=4:v=1:a=0[v];"
      f"[7:a]atrim=start=3.0,asetpts=PTS-STARTPTS,afade=t=out:st={T1+T2+T3+T4-0.8}:d=0.8,volume=0.9[m];"
      f"[0:a]atrim=0:{T1},asetpts=PTS-STARTPTS,volume=0.35[amb];[m][amb]amix=inputs=2:duration=first:normalize=0[a]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(D / "magi_raw.mp4"),
    "-i", str(P / "selfie-nah.jpg"), "-i", str(P / "cafe-weinglas.jpg"),
    *sum([["-i", str(D / f"o{i}.png")] for i in range(1, 5)], []),
    "-i", str(D.parents[1] / "musik/eigene/mz9_falling-leaves.m4a"),
    "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{T1+T2+T3+T4:.2f}",
    "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(D / "R063.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1.5", "-i", str(D / "R063.mp4"), "-frames:v", "1", str(D / "cover.jpg")], check=True)
print("ok", T1 + T2 + T3 + T4)
