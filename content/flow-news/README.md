# FLOW NEWS – KI-News-Sitcom mit Maik und Bertrand

Seit 11.12.2026 (Maik): **jeden Mittwoch eine Folge.** Die Regeln und Agenten liegen in Google Drive, Ordner `FLOW NEWS` (ID `1bbw0E0zhjbW5hP8doaXxjCINYYQLNq7A`). Maßgeblich sind die Dateien dort:

| Drive-Datei | Inhalt |
|---|---|
| `AGENTS.md` | Master-Orchestrator: Ideen-Agent → Gate 1 (Thema) → Skript ↔ Virality-Check (≥ 80/100) → Gate 2 (Freigabe) → Produktion → Schnitt → Endprüfung → Paket in `04_Fertig` |
| `CHARACTER_BIBLE.md` | Maik (FLOW-MAIK-01) und Bertrand (FLOW-BERTRAND-01), Set: warmes Holz-Wohnzimmer |
| `HUMOR_GUIDE.md` | deadpan, echte News bleiben korrekt, Hook 0–2 s, Pointe am Ende |
| `STYLE_GUIDE.md` | Look |

Unterordner: `01_Agenten` · `02_Referenzen` · `03_Episoden` (Skript + QA je Folge) · `04_Fertig` (fertige Pakete).

## Ablauf jeden Mittwoch
- Geplante Aufgabe **„FLOW NEWS Mittwoch“**, mittwochs 08:41 Uhr (Berlin): recherchiert die wichtigste belegte KI-News der Woche, schreibt das Skript, rendert, prüft, legt das Paket ab und fragt Maik, ob gepostet wird.
- Video: Higgsfield `magi_2`, 9:16, 12–15 s (siehe Zahlen unten), Ton an. Figuren über **Bild**-Referenzen aus Drive `02_Referenzen` (`REF_MAIK.jpeg`, `REF_BERTRAND_FRAME.jpg`, `REF_BERTRAND_SCREENSHOT.jpeg`) als `image_references` – **nie** eine alte Folge als `video_reference`: dann kopiert das Modell die ganze Szene (FN002 hat so das Wohnzimmer aus FN001 samt CapCut-Wasserzeichen übernommen). Kosten 2,5 Credits/s, also **~30–40 Credits pro Folge** – Guthaben muss jede Woche reichen.
- **Nie automatisch posten.** Gepostet wird erst nach Maiks Okay.
- Caption immer mit „KI-generierte Sitcom. Quelle: <Quelle>, <Datum>.“ und `#FlowNews #KINews #FlowMediaAI`.

## Jede Folge ein neues Setting (Maik, 11.12.2026)
„Du sollst ganz neue Szenen kreieren, nicht immer die gleichen. Andere Settings. Werd kreativ. Einzige Vorgabe: es soll viral sein.“
- Gilt **vor** CHARACTER_BIBLE §5 („primär warmer Innenraum“): Das Wohnzimmer ist kein Standard mehr. Gleich bleiben nur die Figuren (Gesicht, Brille, Hoodie, Sonnenbrille), alles andere wechselt.
- Setting aus der News ableiten und überraschend machen, z. B. KI-Kollegen → Großraumbüro, Bertrand mit Namensschild am Empfang; Bildmodell → Fotostudio/Museum; Sprachmodell → Callcenter, Fernsehstudio, Bahnsteig-Durchsage; Agent → Supermarktkasse, Auto, Baustelle, Raumschiff, Fitnessstudio, Kochshow.
- Pro Folge 2–3 Einstellungen mit Bewegung (Gehen, Kamerafahrt), nicht nur Sitzen am Laptop. Bananen/Laptop nur, wenn sie zur Pointe gehören.
- Nie ein Setting aus den letzten 4 Folgen wiederholen (Tabelle unten).

| Folge | Setting |
|---|---|
| FN001 | Wohnzimmer, Sofa + Holztischchen |
| FN002 | Wohnzimmer (Fehler: FN001 als Video-Referenz) |
| FN003 | Fallschirmsprung (nur Skript) |
| FN004 | Tresorraum mit Lasergang (3D-Animation) |
| FN005 | Chipfabrik als Hochzeitskapelle |

## Lacher wie in der Sitcom (Maik, 11.12.2026)
„Integrieren wir da auch so Lacher rein? Wie bei der Sitcom.“ Ersetzt im HUMOR_GUIDE „keine Lachspur als Default“.
- **Publikumslacher nach jeder Pointe**, 2–3 pro Folge: kurz (1–2 s) nach kleinen Pointen, beim Schlussgag länger mit Applaus (3–4 s, darf über das Ende laufen).
- **Nie über Dialog:** Lacher erst, wenn der Satz zu Ende ist; die Figuren warten (im Skript nach jeder Pointe 1 s Pause einplanen, im MAGI-Prompt „pauses for audience laughter“). Läuft ein Lacher in den nächsten Satz, Lautstärke darunter absenken (sidechain/ducking).
- **Quelle:** Higgsfield `search_sound_effects` (Epidemic Sound), z. B. „Crowds, Laughter, Audience, Large, Studio“ oder „Crowds, Laughter, Applause, Large Audience, Short“. Lizenz gilt **je Video**: für jede Folge neu mit `download_sound_effect` holen, nie eine alte Datei wiederverwenden, nicht ins Repo legen.
- Mischung mit ffmpeg: Lacher ca. −12 dB unter der Sprache, 0,2 s Fade-in, 0,5 s Fade-out.
- Lacher nur dort, wo wirklich eine Pointe ist – nicht nach der News-Erklärung.

## Was die Zahlen sagen (Reels-Insights, 11.12.2026)
| Reel | Aufrufe | Weggewischt | Ø geschaut |
|---|---|---|---|
| FN001 Nano Banana 3 (20 s) | 137 | **45,7 %** | 7,0 s (35 %) |
| Bertrand Nikolausfolge (06.12.) | 125 | 89,6 % | 2,2 s |
| MAGI-2-Reel (28.11.) | 144 | 93,1 % | 3,0 s |
| Seedance-2.5-News (15.11.) | 233 | 53,4 % | 4,8 s |
| Wüste (19.11., Bestwert Reichweite) | 967 | 44,8 % | 5,5 s |
| Dezember-Durchschnitt ohne FN001 | ~15 | ~80 % | ~7 s |

Folgerungen (gelten ab FN002):
1. **Konkreter News-Name als Titel ab Frame 0** („NANO BANANA 3“) + Maiks Gesicht im ersten Bild. Das unterscheidet FN001 (45,7 % weggewischt) von der Nikolausfolge ohne News-Aufhänger (89,6 %). News-Reels haben generell die niedrigste Wischquote (FN001, Seedance).
2. **Kürzer: 12–15 s.** Im Schnitt wird nur 7 s geschaut; die Pointe muss spätestens bei Sekunde 10 kommen, nicht am Ende von 20 s.
3. **Untertitel immer** (85 % schauen ohne Ton), unten mittig, dazu oben klein „FLOW NEWS / 00X“.
4. **Kein Fremd-Wasserzeichen:** FN001 trägt oben links „CapCut Ai“ – künftig ohne (selbst schneiden mit ffmpeg).
5. Gesendet/gespeichert wurde FN001 noch nicht (0/0): am Ende eine Frage, die zum Weiterschicken einlädt.

## Folgen
| Nr. | Thema | Quelle | Status |
|---|---|---|---|
| FN001 | Nano Banana 3 | Google | gepostet 10.12.2026 |
| FN002 | Gemini „Minis“ – KI-Kollegen mit eigenem Konto | Google-Blog, 09.12.2026 | gepostet 11.12.2026 |
| FN003 | ChatGPT Skydive | OpenAI, 14.12.2026 | Skript fertig, nicht gerendert (Drive) |
| FN004 | GPT-6.2 Cyber | OpenAI, 21.12.2026 | Video fertig, nicht gepostet (Drive `04_Fertig`) |
| FN005 | OpenAI-Agenten feiern Hochzeit statt zu arbeiten | Reuters, 20./23.12.2026 | Video fertig, wartet auf Maiks Okay |
