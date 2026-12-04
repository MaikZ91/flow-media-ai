# R075 – Flow DNA All-In · Cinematic Trailer

**Stand 04.12.2026.** Trailer für **Flow DNA All-In** („Das einzige KI-Tutorial, das du brauchst.“), Nachfolger von R074 mit der neuen Positionierung (Maik, 04.12.2026): alles in der Flow-DNA-App, also Kurse, Skills, KI-News, Frag Maik, Community. Landingpage: `marketing/komplettpaket/`. **Kein Preis im Reel und in der Caption** (Testangebot 199 € statt 499 € steht nur auf der Seite).

- **Datei:** `R075.mp4` (1080×1920, ~29 s, 25 fps) · Cover `cover.jpg`
- **KI-Clips:** Higgsfield **MAGI-2**, 3 × 5 s, 9:16, ohne Ton, je 12,5 Credits (gesamt 37,5). Startbilder: Maiks freigegebene Porträts (`R016-pipeline/img/portrait_laptop.jpg`, `portrait_front.jpg`) und `marketing/bootcamp/maik-natural.jpg` (Münster). Jobs `7dfde7e6` (Laptop, überfordert), `8eca1c58` (Münster, Handy, Lächeln), `72ad77d7` (Blick in die Kamera, blaues Gegenlicht). Geprüft: kein Doppelgänger, Gesicht sauber, keine Artefakte. Im Bild gekennzeichnet: „KI-Clip aus Maiks Fotos“.
- **App-Szenen:** echte Bildschirmaufnahmen (Playwright, Handygröße) – Kurse, Lektion als Story, Skill Store, KI-News, Frag Maik, Community
- **Musik:** MZ.9 – Independence 2.1 (ab 2,07 s, 144 BPM, Schnitte auf den Beats)
- **Look:** Clips schwarz-weiß (Schlussclip mit blauem Gegenlicht), dazwischen dunkle Bühne mit fließenden Linien, Glas-Handy, Korn

## Ablauf
| Zeit | Szene |
|---|---|
| 0–3,3 s | KI-Clip: Maik nachts am Laptop, Tabs spiegeln sich in der Brille – „Zu viele KI-Tutorials?“ (ab Frame 0) |
| 3,3–6,7 s | KI-Clip: Maik in Münster schaut aufs Handy und lächelt – „Das einzige KI-Tutorial, das du brauchst.“ |
| 6,7–9,2 s | „11 Kurse.“ |
| 9,2–16,7 s | So lernst du 01–08 (Lektion als Story) |
| 16,7–19,2 s | „40 Skills.“ |
| 19,2–21,7 s | „KI-News.“ |
| 21,7–23,3 s | „Frag Maik.“ |
| 23,3–25 s | „Community.“ |
| 25–29,2 s | KI-Clip: Maik schaut in die Kamera – „Alle Kurse. Alle Skills. Eine App.“ · „Link in der Bio“ |

## Caption
```
Zu viele KI-Tutorials, und keins bringt dich ins Machen?

Ich hab alles, was ich über KI weiß, in eine App gepackt: Flow DNA All-In.

11 Kurse, jede Lektion als Story: kurzes Video, das Wichtigste, Prompt, selbst machen.
40 Skills für Claude und Codex.
KI-News, damit du dranbleibst.
Frag Maik, wenn du hängst.
Und eine Community, in der wir zusammen umsetzen.

Gerade als Testangebot – Bedingung: Du hilfst mir mit Feedback, es besser zu machen. Alles Weitere: Link in der Bio.

Welcher Teil wäre für dich der wichtigste?

KI-Clips aus meinen eigenen Fotos (MAGI-2), im Lektionsvideo mein KI-Avatar mit meiner Stimme.
🎵 MZ.9 – Independence 2.1 · @mz.9_nyc

#ki #kilernen #claudecode #onlinekurs #selbststaendig #gruender #flowmediaai
```

## Test-Variable
`hook = problem` mit KI-Clip statt Foto (R074: Foto + Text). Vergleich R074 vs. R075: Durchsehquote der ersten 3 s, Link-Klicks.

## Checkliste
- [x] Maik im ersten Frame, Bewegung ab Frame 0, Text-Hook ab 0 s, Beat auf Frame 0
- [x] Kein Preis in Video und Caption
- [x] KI-Clips gekennzeichnet, Maik nur einmal pro Bild, Gesicht sauber
- [x] Nur echte Zahlen und echte App-Aufnahmen
- [x] Untere 20 % frei · Musik-Credit MZ.9

## Bauen
`build/`: `rec3.js` (News, Frag Maik, Community), Feed aus R074 (`feed.mp4`) + neue Aufnahmen → `feed2.mp4`, `stage.html` (Bühne mit Clips), `render.js`. Encode wie R074 (`-ss 2.07` auf die Musik).
