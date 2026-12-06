# R079 · Bertrand · Die Nikolausfolge (animierter Sketch aus Code)

06.12.2026 · 17 s · Komplett programmiert, ohne Video-KI und ohne Credits: Maik und Bertrand als SVG-Zeichentrickfiguren (`anim/stage.html`, Funktion `draw(t)`), Bild für Bild mit Playwright gerendert (`anim/render.js`, 25 fps), Musik per ffmpeg.

Story: Wohnzimmer am Abend, Schnee vorm Fenster, Lichterkette, Nikolausstiefel. Maik (Tasse Tee): „Bertrand, füll mir den Stiefel. Mit Ideen für mein Business.“ → Bertrand (Nikolausmütze, Sonnenbrille) tippt: „Läuft.“ → 12 Bananen fliegen vom Laptop in den Stiefel, „Ideen: 0“ → Zoom auf Maik, große Augen: „Ich meinte IDEEN.“ → Zoom auf Bertrand, Brille rutscht runter: „Hast du nicht gesagt.“ → Endkarte „KI liefert, was du fragst. Nicht, was du meinst.“ + Challenge ab morgen.

Animation: Mund bewegt sich beim Sprechen, Blinzeln, Tippen mit Bildschirmlicht, Dampf aus der Tasse, Lichter blinken, Kamera-Zooms.
Musik: Mixkit „Upbeat Jazz“ ab 20,271 s.

Bauen:
```
cd anim && node render.js
ffmpeg -framerate 25 -i frames/f%04d.jpg -ss 20.271 -i ../../../musik/frei/upbeat-jazz.mp3 -filter_complex "[1:a]atrim=0:17,asetpts=PTS-STARTPTS,afade=t=out:st=15.8:d=1.2,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v libx264 -crf 17 -pix_fmt yuv420p -vf scale=1080:1920 -c:a aac -b:a 192k -movflags +faststart -shortest ../R079.mp4
```
