# R077 · AI-Slop vs. Skill (Vorher/Nachher-Flyer)

How-to-Reel, 16 s, 1080×1920. Idee von Maik (06.12.2026): typischer KI-Flyer („AI-Slop“) gegen denselben Inhalt im Premium-Design; was dazwischen fehlt, ist ein Design-Skill.

- **Anlass:** zwei echte Aufsteller in Detmold (Imbiss, Café). **Keine echten Namen, Nummern oder Adressen im Reel** – alles anonymisiert („Dein Imbiss“, „Dein Café“, „Beispiel“). Der QR-Code auf dem Imbiss-Flyer führt auf die 5-Tage-Challenge.
- **Ablauf:** 0–2,4 s Hook „Dein KI-Flyer sieht so aus?“ + Stempel AI-SLOP · 2,4–4,6 s Problem mit ✕-Chips · 4,6–7,6 s SKILL.md-Karte (4 Regeln) · 7,6–10,4 s Wipe Vorher → Nachher · 10,4–12,8 s zweites Beispiel (Café) · 12,8–16 s Endkarte mit Maik + „Link in der Bio“.
- **Hook:** Text (Frage + Vorzeile „Fast schon peinlich 😬“), Bild (Zoom + Wackeln, Stempel fliegt ein), Ton (Track ab Sekunde 3, sofort voll). `hook = problem`.
- **Material:** Slop-Flyer selbst gebaut (`build/fl/slop_*.html`), Premium-Flyer (`build/fl/premium_*.html`, Stil wie Maiks Tribe-Flyer „Blind Date am Tisch“). Fotos: Higgsfield `gpt_image_2_6`, 6 Bilder, ~5 Credits, ohne Menschen. Im Bild gekennzeichnet.
- **Ton:** MZ.9 „Independence 2.1“ ab 3 s, −14 LUFS.
- **Look:** dunkel, fließende Linien, blaue Glas-Karte.
- **Bauen:** `build/build.sh` (render.js → stage.html als Bildfolge, ffmpeg).
