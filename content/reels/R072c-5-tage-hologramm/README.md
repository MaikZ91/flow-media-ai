# R072c · 5-Tage-Challenge mit Hologramm-Effekt (05.12.2026)

Basis: R072b (Angebot ab Frame 0, Endkarte ab 6 s). Neu nach Maiks Wunsch: Die ersten Szenen sollen nach KI aussehen.

| Zeit | Bild |
|---|---|
| 0–2 s | Das Auto baut sich aus einem Drahtgitter-Hologramm auf (Higgsfield-Clip rückwärts abgespielt) |
| 2–3 s | Rennszene aus R072 |
| 3–4 s | Digitaler Scan läuft über das Rad, das Rad wird zum Drahtgitter (Higgsfield-Clip, 3-fach schneller) |
| 5–7,3 s | „Lights out. Deine Idee legt los.“ |
| 7,3–12,5 s | Endkarte (wie R072b) |

- Clips: Higgsfield `magi_2`, 9:16, je 5 s (`src/holo_garage.mp4`, `src/holo_wheel.mp4`), zusammen 25 Credits. Alles in Schwarz-Weiß.
- Kennzeichnung bleibt im Bild: „Rennszenen mit KI erstellt“.
- Bauen: `./build.sh` (Overlay `ov.html` und `render.js` unverändert aus R072b).

**Voice-over (05.12.2026, Maiks Wunsch):** dieselbe Stimme wie im „Lost mit KI“-Reel R061 (Orion, ElevenLabs v4 über Higgsfield, Erzähler, nicht Maik). Text, Pausen gestrafft:
„Du gründest. Und bist lost mit KI? Alle rennen los. Keiner zeigt dir den Weg. (Lights out) Und am Ende steht deine Idee online. (Endkarte) Die Fünf-Tage-KI-Challenge. Kostenlos. Start Montag.“
Rohaufnahme mit allen Sätzen in `stimmen/orion_vo.mp3` (15,5 s; „Fünf Tage. Jeden Tag fünfzehn Minuten.“ ist drin, aber nicht verwendet, weil es auf der Endkarte steht). Länge dadurch 12,5 s, Musik leiser, Pieptöne leise.
