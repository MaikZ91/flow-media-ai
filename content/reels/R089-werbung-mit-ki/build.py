"""R089 · Werbung mit KI optimiert (Challenge Tag 21/31).

Daten-Reel: Kosten pro Seitenbesucher je Anzeige (echte Meta-Zahlen, Stand 18.12.2026),
jede Anzeige als kleine Karte mit kurzem Clip, Klickrate gegen den Meta-Branchenvergleich,
dann "5 Dinge, die ich mit KI geändert habe" und Endkarte als WhatsApp-Chat mit Maik (CTA: PN).

Aufruf:  python3 build.py   (Quellvideos in src/, Musik aus content/musik/frei)
"""
import math
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(HERE, "src")
MUSIC = os.path.join(REPO, "content", "musik", "frei", "uplifting-bass.mp3")
MSTART = 48.343
B = 0.4528                      # Beat (132,5 BPM)
W, H, FPS = 1080, 1920, 30

OSWALD = "/home/user/the-tribe-bot/tribe_autopilot/fonts/Oswald.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
BLUE = (47, 91, 255)
WHITE = (255, 255, 255)
BG = (11, 11, 11)

# (Kürzel, Datei, Startsekunde im Clip, Kosten pro Seitenbesucher, Klickrate, Start)
# Kosten = Ausgaben / Landingpage-Aufrufe laut Meta (Laufzeit je Anzeige).
# R072: alle drei Versionen zusammen (104,62 $ / 8).
ADS = [("R072", "ad_r072.mp4", 0.5, 13.08, "04.12."),
       ("R080", "ad_r080.mp4", 1.0, 7.95, "07.12."),
       ("R061b", "ad_r061b.mp4", 2.5, 3.78, "10.12."),
       ("Bertrand", "ad_bertrand.mp4", 0.8, 2.76, "10.12."),
       ("R067", "ad_r067.mp4", 0.5, 1.58, "12.12."),
       ("R088", "ad_r088.mp4", 0.5, 1.03, "16.12.")]

DINGE = [("Zahlen statt Bauchgefühl", "KI wertet jeden Morgen Meta + Seite aus"),
         ("Schwache Anzeigen raus", "5 von 6 sind pausiert"),
         ("Zielgruppe direkt ansprechen", "Selbstständige & Gründer: 37 % → 75 %"),
         ("Platzierungen geprüft", "Feed bringt Leads, Story kaum"),
         ("Engpass gefunden", "Jetzt ist die Landingpage dran")]

T_HOOK = 7 * B
T_ADS = T_HOOK + 6 * 3 * B
T_BENCH = T_ADS + 8 * B
T_DINGE = T_BENCH + 5 * 4 * B
T_END = T_DINGE + 20 * B

# WhatsApp-CTA (Maik, 18.12.2026): Nachrichten von Maik, nacheinander mit Tipp-Punkten
CHAT = [("Du willst dir auch deinen Lead-Funnel aufbauen?", 5),
        ("Ich unterstütze dich dabei und geb dir die Werkzeuge an die Hand: mein Lead-Optimierungs-Agenten-System.", 9),
        ("Melde dich per PN.", 14)]
WA_BG, WA_IN, WA_HEAD, WA_GREEN = (11, 20, 26), (32, 44, 51), (32, 44, 51), (37, 211, 102)
CLIP_N = int(3 * B * FPS) + 2

_fc = {}


def font(kind, size):
    key = (kind, size)
    if key not in _fc:
        if kind == "osw":
            f = ImageFont.truetype(OSWALD, size)
            try:
                f.set_variation_by_axes([700])
            except Exception:
                pass
        else:
            f = ImageFont.truetype(INTER.format(kind), size)
        _fc[key] = f
    return _fc[key]


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def txt(d, xy, s, f, fill=WHITE, a=1.0, spacing=0, anchor="la"):
    if a <= 0:
        return
    col = fill + (int(255 * min(1, a)),)
    if spacing:
        x, y = xy
        if anchor == "ma":
            x -= sum(d.textlength(c, font=f) + spacing for c in s) / 2
        for c in s:
            d.text((x, y), c, font=f, fill=col)
            x += d.textlength(c, font=f) + spacing
    else:
        d.text(xy, s, font=f, fill=col, anchor=anchor)


def wrap(d, s, f, maxw):
    out, line = [], ""
    for w in s.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            line = t
        else:
            out.append(line); line = w
    return out + [line]


def eur(v):
    return f"{v:.2f}".replace(".", ",") + " $"


def lines_layer(t, color=(255, 255, 255), alpha=40):
    """Fließende Linien wie im Website-Hero."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k in range(7):
        pts = []
        for x in range(-20, W + 40, 20):
            y = (1350 + k * 38 + 90 * math.sin(x / 260 + t * 0.9 + k * 0.5)
                 + 40 * math.sin(x / 120 - t * 1.3 + k))
            pts.append((x, y))
        c = BLUE + (110,) if k == 3 else color + (alpha,)
        d.line(pts, fill=c, width=3 if k == 3 else 2)
    return im


def glass(d, box, r=30, a=1.0):
    d.rounded_rectangle(box, radius=r, fill=(255, 255, 255, int(16 * a)),
                        outline=(255, 255, 255, int(55 * a)), width=2)


def comp(base, im, xy=(0, 0)):
    base.paste(im, xy, im)


def glow(base, cx, cy, rad, a):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - rad, cy - rad * 0.55, cx + rad, cy + rad * 0.55), fill=BLUE + (int(120 * a),))
    comp(base, g.filter(ImageFilter.GaussianBlur(70)))


def circle(img, size, dx=0):
    s = min(img.size)
    left = (img.width - s) // 2 + dx
    im = img.crop((left, 0, left + s, s)).resize((size, size), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    im.putalpha(m)
    return im


def clip_frames(name, start, w, h):
    tmp = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-i", os.path.join(SRC, name),
                    "-frames:v", str(CLIP_N), "-vf", f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}",
                    os.path.join(tmp, "c%03d.png")], check=True)
    fr = []
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=18, fill=255)
    for i in range(1, CLIP_N + 1):
        p = os.path.join(tmp, f"c{i:03d}.png")
        if os.path.exists(p):
            im = Image.open(p).convert("RGBA")
            im.putalpha(m)
            fr.append(im)
    return fr


def main(out):
    maik = Image.open(os.path.join(REPO, "flow-dna", "img", "maik_avatar.jpg")).convert("RGB")
    maik_s = circle(maik, 96, dx=-8)
    maik_b = circle(maik, 240, dx=-8)
    CW, CH = 150, 267
    clips = [clip_frames(n, s, CW, CH) for _, n, s, *_ in ADS]
    hook_clip = clip_frames("ad_r088.mp4", 0.5, 300, 533)

    total = int((T_END + 0.0) * FPS)
    tmp = tempfile.mkdtemp()
    for i in range(total):
        t = i / FPS
        base = Image.new("RGB", (W, H), BG)
        comp(base, lines_layer(t))
        d = ImageDraw.Draw(base, "RGBA")
        # Kopf
        comp(base, maik_s, (60, 170))
        txt(d, (176, 190), "MAIK · FLOW MEDIA AI", font("SemiBold", 28), spacing=3)
        txt(d, (176, 230), "Tag 21/31", font("Regular", 28), a=0.6)

        if t < T_HOOK:
            u = t
            txt(d, (60, 330), "2 WOCHEN WERBUNG", font("SemiBold", 40), spacing=4, a=0.85)
            txt(d, (60, 382), "MIT KI OPTIMIERT", font("SemiBold", 40), spacing=4, a=0.85)
            k = ease((u - 0.25) / 1.7)
            v = 13.08 + (1.03 - 13.08) * k
            glow(base, 340, 620, 360, k)
            d = ImageDraw.Draw(base, "RGBA")
            txt(d, (48, 450), eur(v), font("osw", 230), fill=BLUE if k > 0.98 else WHITE)
            txt(d, (60, 740), "pro Seitenbesucher", font("Bold", 54))
            a = ease((u - 2.0) / 0.3)
            if a > 0:
                f = font("Medium", 40)
                txt(d, (60, 830), "vorher 13,08 $", f, a=0.6 * a)
                wv = d.textlength("vorher 13,08 $", font=f)
                d.line((60, 856, 60 + wv * a, 856), fill=(255, 255, 255, int(200 * a)), width=4)
            fr = hook_clip[min(len(hook_clip) - 1, int(u * FPS) % len(hook_clip))]
            comp(base, fr, (W - 300 - 60, 960))
            d.rounded_rectangle((W - 360, 960, W - 60, 1493), radius=18, outline=BLUE + (200,), width=3)
            txt(d, (W - 210, 1505), "R088 · heute aktiv", font("SemiBold", 26), anchor="ma", a=0.8)
        elif t < T_ADS:
            u = t - T_HOOK
            txt(d, (60, 330), "01 · JEDE ANZEIGE", font("SemiBold", 30), fill=BLUE, spacing=3)
            txt(d, (60, 372), "Kosten pro", font("osw", 92))
            txt(d, (60, 482), "Seitenbesucher", font("osw", 92))
            base_y, maxh, x0 = 1400, 500, 45
            seg = 3 * B
            n = min(len(ADS), int(u / seg) + 1)
            for j in range(n):
                name, _, _, cost, start = ADS[j]
                v = u - j * seg
                gx = x0 + j * 168
                hh = max(10, int(maxh * cost / 13.08 * ease(v / 0.45)))
                col = BLUE if j == len(ADS) - 1 else (255, 255, 255)
                d.rounded_rectangle((gx, base_y - hh, gx + CW, base_y), radius=12,
                                    fill=col + (235 if j == len(ADS) - 1 else 60,))
                fr_list = clips[j]
                fr = fr_list[min(len(fr_list) - 1, int(v * FPS))] if v < seg else fr_list[min(len(fr_list) - 1, int(seg * FPS) - 1)]
                ty = base_y - hh - CH - 14
                pa = ease(v / 0.25)
                if pa < 1:
                    fr = fr.copy()
                    fr.putalpha(Image.eval(fr.getchannel("A"), lambda p, pa=pa: int(p * pa)))
                comp(base, fr, (gx, ty + int((1 - pa) * 40)))
                d.rounded_rectangle((gx, ty, gx + CW, ty + CH), radius=18,
                                    outline=(BLUE if j == len(ADS) - 1 else (255, 255, 255)) + (int(160 * pa),), width=3)
                txt(d, (gx + CW / 2, base_y + 16), eur(cost), font("Bold", 34), anchor="ma", a=pa)
                txt(d, (gx + CW / 2, base_y + 60), name, font("Medium", 26), anchor="ma", a=0.7 * pa)
                txt(d, (gx + CW / 2, base_y + 94), start, font("Regular", 24), anchor="ma", a=0.5 * pa)
            txt(d, (60, 1556), "Ausgaben ÷ Seitenaufrufe laut Meta, Laufzeit je Anzeige", font("Regular", 26), a=0.55)
        elif t < T_BENCH:
            u = t - T_ADS
            txt(d, (60, 330), "02 · BRANCHENVERGLEICH", font("SemiBold", 30), fill=BLUE, spacing=3)
            txt(d, (60, 372), "Klickrate", font("osw", 110))
            rows = [("Vorher · R080", 1.70, False), ("Branchenmitte", 2.84, False), ("Jetzt · R088", 4.02, True)]
            for j, (lab, val, hi) in enumerate(rows):
                a = ease((u - j * B) / 0.3)
                y = 590 + j * 190
                glass(d, (60, y, 1020, y + 160), a=a)
                txt(d, (100, y + 22), lab, font("SemiBold", 36), a=a)
                bw = int(620 * val / 4.02 * ease((u - j * B) / 0.5))
                d.rounded_rectangle((100, y + 90, 100 + max(bw, 8), y + 126), radius=18,
                                    fill=(BLUE if hi else (255, 255, 255)) + (int((255 if hi else 110) * a),))
                txt(d, (980, y + 72), f"{val:.2f} %".replace(".", ","), font("osw", 64),
                    fill=BLUE if hi else WHITE, a=a, anchor="ra")
            a = ease((u - 3.2 * B) / 0.3)
            txt(d, (60, 1190), "41 % über der Branchenmitte.", font("Bold", 46), a=a)
            txt(d, (60, 1255), "1.000 Impressionen: 27 $ statt 36 $.", font("Medium", 40), a=a * 0.85)
            txt(d, (60, 1556), "Meta-Branchenvergleich · Lead-Kampagnen · letzte 14 Tage", font("Regular", 26), a=0.55)
        elif t < T_DINGE:
            u = t - T_BENCH
            txt(d, (60, 330), "03 · TAG 21", font("SemiBold", 30), fill=BLUE, spacing=3)
            txt(d, (60, 372), "5 Dinge, die ich", font("osw", 84))
            txt(d, (60, 470), "mit KI geändert habe", font("osw", 84))
            n = min(5, int(u / (4 * B)) + 1)
            for j in range(n):
                v = u - j * 4 * B
                a = ease(v / 0.3)
                y = 610 + j * 178 + int((1 - a) * 30)
                glass(d, (60, y, 1020, y + 158), a=a)
                txt(d, (96, y + 30), f"0{j + 1}", font("osw", 78), fill=BLUE, a=a)
                txt(d, (220, y + 30), DINGE[j][0], font("Bold", 42), a=a)
                txt(d, (220, y + 88), DINGE[j][1], font("Regular", 34), a=a * 0.75)
        else:
            u = t - T_DINGE
            a1, a2 = ease(u / 0.3), ease((u - 2 * B) / 0.3)
            txt(d, (60, 300), "Klicks laufen.", font("osw", 100), a=a1)
            glow(base, 400, 500, 320, a2 * 0.7)
            d = ImageDraw.Draw(base, "RGBA")
            txt(d, (60, 420), "Jetzt ist die Seite dran.", font("osw", 100), fill=BLUE, a=a2)
            ac = ease((u - 4 * B) / 0.35)
            if ac > 0:
                y0 = 600 + int((1 - ac) * 40)
                d.rounded_rectangle((60, y0, 1020, 1530), 34, fill=WA_BG + (int(255 * ac),))
                d.rounded_rectangle((60, y0, 1020, y0 + 120), 34, fill=WA_HEAD + (int(255 * ac),))
                d.rectangle((60, y0 + 80, 1020, y0 + 120), fill=WA_HEAD + (int(255 * ac),))
                ms = maik_s.resize((76, 76), Image.LANCZOS)
                ms.putalpha(Image.eval(ms.getchannel("A"), lambda p: int(p * ac)))
                comp(base, ms, (96, y0 + 22))
                d = ImageDraw.Draw(base, "RGBA")
                txt(d, (192, y0 + 26), "Maik · Flow Media AI", font("SemiBold", 34), a=ac)
                txt(d, (192, y0 + 70), "online", font("Regular", 26), fill=WA_GREEN, a=ac)
                y = y0 + 160
                fb = font("Regular", 38)
                for text, beat in CHAT:
                    v = u - beat * B
                    if v < -1.2 * B:
                        break
                    if v < 0:  # Tipp-Punkte
                        d.rounded_rectangle((100, y, 250, y + 70), 26, fill=WA_IN + (255,))
                        for k in range(3):
                            on = int((t * 6 + k) % 3 == 0)
                            d.ellipse((132 + k * 34, y + 27, 148 + k * 34, y + 43), fill=(160, 170, 175, 150 + 105 * on))
                        break
                    a = ease(v / 0.25)
                    ls = wrap(d, text, fb, 720)
                    bh = 36 + len(ls) * 52 + 30
                    dy = int((1 - a) * 20)
                    d.rounded_rectangle((100, y + dy, 100 + 776, y + dy + bh), 26, fill=WA_IN + (int(255 * a),))
                    d.polygon([(100, y + dy + 4), (82, y + dy), (100, y + dy + 26)], fill=WA_IN + (int(255 * a),))
                    for k, ln in enumerate(ls):
                        txt(d, (132, y + dy + 26 + k * 52), ln, fb, a=a)
                    txt(d, (840, y + dy + bh - 40), "12:34", font("Regular", 22), fill=(160, 170, 175), a=a, anchor="ra")
                    y += bh + 24
            txt(d, (60, 1556), "Ausgewertet mit KI · Zahlen: Meta-Werbekonto, Stand 18.12.2026", font("Regular", 26), a=0.55 * a1)
        if i > 0 and any(abs(t - x) < 1 / FPS / 2 + 1e-6 for x in (T_HOOK, T_ADS, T_BENCH, T_DINGE)):
            comp(base, Image.new("RGBA", (W, H), (255, 255, 255, 120)))
        base.save(os.path.join(tmp, f"f{i:04d}.png"), compress_level=1)

    dur = total / FPS
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%04d.png"),
                    "-ss", f"{MSTART:.3f}", "-i", MUSIC, "-t", f"{dur:.3f}",
                    "-filter_complex", f"[1:a]afade=t=out:st={dur - 1.2:.2f}:d=1.2[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.4", "-i", out, "-frames:v", "1", "-q:v", "3",
                    os.path.join(HERE, "cover.jpg")], check=True)
    print(out, round(dur, 2))


if __name__ == "__main__":
    main(os.path.join(HERE, "R089.mp4"))
