# R074 – Komplettpaket Flow DNA (Preview-Reel)

**Stand 04.12.2026.** Cinematisches Preview-Reel für das Komplettpaket (alle Kurse, alle Skills, das Buch). Landingpage: `marketing/komplettpaket/` (dort steht der Preis, im Reel und in der Caption nicht – Regel Maik 29.11.2026).

- **Datei:** `R074.mp4` (1080×1920, 25 s, 25 fps) · Cover `cover.jpg`
- **Musik:** MZ.9 – Independence 2.1 (eigener Track, `content/musik/eigene/mz9_independence-2-1.m4a`, ab 2,07 s, 144 BPM; Szenenwechsel liegen auf den Beats)
- **Look:** dunkel, fließende Linien, Glühen, Korn, Glas-Handy (Website-Look); Maik im Hook (Foto Münster) und im Abschluss (Kreis)
- **Material:** echte Bildschirmaufnahmen der Flow-DNA-App (Playwright, Handygröße), keine Mock-ups
- **KI-Kennzeichnung:** im Video-Schritt der Lektion ist Maiks KI-Avatar zu sehen → Einblendung „Im Video: Maiks KI-Avatar mit seiner Stimme“

## Ablauf (25 s)
| Zeit | Szene |
|---|---|
| 0–2,5 s | Hook: Maik, „Zu viele Tutorials?“ → „KI lernen. Ohne Chaos. Eine App.“ |
| 2,5–5,8 s | Zähler „11 Kurse.“ über der Kursliste |
| 5,8–16,7 s | „So lernst du“ 01–08: Fortschritt, Story, Video, Das Wichtigste, Prompt, Machen hell/dunkel, Geschafft, weiter |
| 16,7–19,2 s | Zähler „40 Skills.“ über dem Skill Store |
| 19,2–21,7 s | 11 Kurse · 79 Lektionen · 40 Skills · 1 Buch → „Ein Zugang.“ |
| 21,7–25 s | Maik-Kreis, „Alle Kurse. Alle Skills. Eine App.“, „Link in der Bio“ |

Zahlen = echter Stand 04.12.2026 (`flow-dna/kurse.js`, `kurse-auto.js`, `daten.js`).

## Caption
```
Zu viele KI-Tutorials, zu wenig umgesetzt?

Ich hab meine Kurse in eine App gepackt. Jede Lektion läuft wie eine Story: kurzes Video, das Wichtigste in einem Satz, Prompt kopieren, selbst machen. Ein Schritt pro Bildschirm, dein Fortschritt läuft mit.

Drin sind 11 Kurse mit 79 Lektionen, 40 Skills für Claude und Codex und mein Buch. Von den KI-Basics bis zum eigenen Instagram-Autopiloten.

Lektion 08 aus KI Basics ist kostenlos. Alles andere: Link in der Bio.

Welcher Kurs wäre dein Start?

Im Video zu sehen: Maiks KI-Avatar mit seiner Stimme.
🎵 MZ.9 – Independence 2.1 · @mz.9_nyc

#ki #kilernen #claudecode #onlinekurs #selbststaendig #gruender #flowmediaai
```

## Test-Variable
`format = produkt-preview` (Bildschirmaufnahmen im Glas-Handy, Kapitel-Labels im Beat) – erstes Reel, das direkt auf ein Bezahlprodukt zeigt. Messen: Link-Klicks / Profilaufrufe, Sends.

## Checkliste
- [x] Maik im ersten Frame, Bewegung ab Frame 0, Text-Hook ab 0 s, Beat auf Frame 0
- [x] Kein Preis im Video und in der Caption
- [x] Nur echte Zahlen, echte App
- [x] KI-Avatar gekennzeichnet
- [x] Untere 20 % frei, Text in sicherer Zone
- [x] Musik-Credit MZ.9

## Bauen
Quellen in `build/`: `rec.js`/`rec2.js` (Aufnahmen), `stage.html` (Bühne, `draw(t)`), `render.js` (Frames), `shots.js` (Screenshots für die Landingpage). Encode:
`ffmpeg -framerate 25 -i frames/f%04d.jpg -ss 2.07 -i mz9_independence-2-1.m4a -t 25 -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -af "afade=t=out:st=23.3:d=1.7" R074.mp4`
