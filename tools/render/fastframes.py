"""Schnelles Rendern für PIL-Reels (Flow Media AI, 18.12.2026).

Statt jedes Bild als PNG auf die Platte zu schreiben und danach ffmpeg zu starten,
rechnet render() die Bilder parallel auf allen CPU-Kernen und schiebt sie roh
direkt in ffmpeg (Pipe). Kein PNG-Kodieren, keine Temp-Dateien, ffmpeg kodiert
gleichzeitig mit.

    from fastframes import render
    def frame(i): ...; return pil_image   # RGB, W x H
    render(frame, total, out, fps=30, size=(1080, 1920),
           audio=(music_path, start_s), fade_out=1.2)

frame() darf Variablen aus main() benutzen: die Worker entstehen per fork und
erben alles, was beim Aufruf von render() schon existiert.
"""
import multiprocessing as mp
import os
import subprocess
import time

_FN = None


def _one(i):
    im = _FN(i)
    if im.mode != "RGB":
        im = im.convert("RGB")
    return im.tobytes()


def render(frame, total, out, fps=30, size=(1080, 1920), audio=None, fade_out=1.2,
           crf=18, preset="veryfast", workers=None):
    global _FN
    _FN = frame
    t0 = time.time()
    w, h = size
    dur = total / fps
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
           "-r", str(fps), "-i", "-"]
    if audio:
        path, start = audio
        cmd += ["-ss", f"{start:.3f}", "-i", path, "-t", f"{dur:.3f}",
                "-filter_complex", f"[1:a]afade=t=out:st={max(0, dur - fade_out):.2f}:d={fade_out}[a]",
                "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(crf), "-preset", preset,
            "-movflags", "+faststart", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = workers or max(1, (os.cpu_count() or 2) - 1)  # ein Kern bleibt für ffmpeg
    with mp.get_context("fork").Pool(n) as pool:
        for buf in pool.imap(_one, range(total), chunksize=4):
            ff.stdin.write(buf)
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError("ffmpeg fehlgeschlagen")
    print(f"{out} · {dur:.1f} s Video in {time.time() - t0:.0f} s gerendert ({n} Worker)")
    return dur
