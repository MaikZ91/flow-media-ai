# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working in this repository.

## Wofür dieses Repo da ist

Grundlage für **FLOW MEDIA AI**, das Business von Maik. Hier entstehen Positionierung, Content (Social-Media-Posts, Texte, Workshops), Angebote und eigene Projekte.

**Für Claude gilt:**
- Alle Texte, Posts und Angebote richten sich nach diesem Profil, insbesondere nach Abschnitt 9 (Tonalität) und 10 (Content-Regel).
- Nichts erfinden: keine Kunden, Umsätze, Ergebnisse, Testimonials oder Erfahrungen, die nicht tatsächlich existieren. Fehlt eine Angabe, nachfragen oder als Platzhalter markieren.
- Sprache für Inhalte: natürliches, modernes Deutsch.
- Für alles rund um Instagram (@flow.media.ai) zuerst den Skill `creative-director` laden (`.claude/skills/creative-director/SKILL.md`).
- Dieses Repo ist nur für Flow Media AI. THE TRIBE, Dating-Fotos und Arbeitgeber-Projekte gehören nicht hierher.

## Aufbau

- `CLAUDE.md` – Brand Identity & Positionierung (maßgeblich)
- `.claude/skills/creative-director/` – Creative Director für @flow.media.ai
- `.claude/skills/flow-design/` – visuelles Design (schwarz-weiß, große Versal-Headlines, ein blauer Akzent) für alles Gestaltete
- `.claude/skills/app-in-varianten/` – Maiks Workflow für jede App: fünf Varianten bauen, Maik fragen, neue Version auf der Grundlage bauen, dann veröffentlichen (zuerst in diesem Repo unter `coaching/<kunde>/`)
- `.claude/skills/content-themen/` – Themenpool, Rotation und Verlauf für den täglichen Content
- **Daily-Content-Routine:** jeden Morgen ein fertiger Post im Chat (Creative Director Teil E); Reels in `content/reels/`, Karussells/Einzelposts in `content/posts/`
- `.claude/skills/blindspot-analyse/` – optional, nur wenn Maik ihn einschaltet: Blindspot-Pass vor neuen Projekten
- `auswertungen/` – Auswertungen (z. B. Blindspot-Analysen)
- `.claude/skills/pruefer-agent/` – optional, nur wenn Maik ihn einschaltet: Prüfagent, Interview, Regeln aus Korrekturen, verteilte Recherche
- `content/autopilot/challenge31.md` – Posting-Plan der 31-Tage-Challenge (ersetzt den Startplan)
- **Oberstes Marketing-Ziel (Maik, 05.12.2026, ersetzt 28.11.):** Der Funnel ist die **kostenlose 5-Tage Focus-Challenge** (Name seit 08.12.2026, Claim „Lerne das Wesentliche, um mit KI Zeit zu sparen.“), nicht die Community: ein beworbenes Reel führt auf die Challenge-Seite (`marketing/5-tage/`, One-Pager) und von dort in die WhatsApp-Challenge-Gruppe. Grund (Maik): In der Challenge sehen die Leute sofort, wie Maik arbeitet, und bekommen gleich Aufgaben; eine Community ohne festen Zweck trägt nicht. Messgröße sind echte Beitritte zur Challenge (`five_day_join_click`), nicht Follower. Nach der Challenge (Maik, 11.12.2026): kein 30-Tage-Bootcamp mehr, sondern „Von deiner Idee in die Umsetzung“ → 1:1-Begleitung nach der FLOW-Methode (`marketing/landing-page/programm/`) mit kostenlosem Erstgespräch (Calendly `1-kennenlernen`); Klicks als `five_day_erstgespraech_click` / `five_day_programm_click`. Budget: Challenge-Anzeige 10 $/Tag (seit 30.12.2026), Community-Anzeige 10 $/Tag. Stand, Daten und nächste Tests: `content/strategie/marketing-ziel-community.md`.
- **Hauptthema im Content (Maik, 30.12.2026): „Dein KI-Marketing-Team bringt dir Neukunden“.** In Maiks ersten drei Gesprächen ging es jedes Mal um Marketing, Neukundengewinnung und Funnelaufbau. Mindestens 5 von 7 Reels pro Woche, Hook = Kundenproblem. **Push** = Lead-Agent und Ads, **Pull** = Content-Agent, **Funnel** = Anzeige → Landingpage → Anfrage, Ads gehören dazu. Kernbotschaft: volle Kontrolle, data-driven, ein System statt mehrerer Mitarbeiter, spart Zeit und Kosten (Zahlen nur, wenn echt). Zeigen, *was* das System bringt, nie *wie* es technisch gebaut ist. Details: `content/strategie/themen-dynamisch.md`.
- **Stil-Referenz für Reels (Maik, 30.12.2026):** `content/strategie/referenz-reels.md`. R103 (heller Look, 3D-Roboter als KI-Mitarbeiter) gefällt Maik sehr. Dazu seit 31.12.2026 R118 (Maik spricht per KI mit eigener Stimme und Lippen, dazu 3D-Szene; genauer Ablauf dort). **Inspiration, keine Schablone:** nicht alle Reels so bauen, jedes Mal selbst kreativ werden und Neues testen.
- `content/strategie/problem-zu-loesung.md` – Content- und Marketingstrategie „Vom Problem zur Lösung“ (11.11.2026): fünf Problem-Säulen, Formel Problem → Aha → Lösung → CTA, Hooks, Reels, Serien, CTAs. Gilt für jeden Post. Dort steht in Abschnitt 3 auch das **Zielgruppenverständnis aus echten Gesprächen** (anonym, laufend ergänzen); zum Datenschutz bietet Maik selbst nichts an (31.12.2026).
- `content/learnings.md` – Ergebnisse und Erkenntnisse je Post
- `content/flow-news/` – **FLOW NEWS**, KI-News-Sitcom mit Maik und Bertrand, jeden Mittwoch eine Folge (Maik, 11.12.2026). Agenten und Regeln in Drive `FLOW NEWS`, Ablauf im README; geplante Aufgabe „FLOW NEWS Mittwoch“; nie ohne Maiks Okay posten.
- `content/musik/` – Musik für Reels: eigene MZ.9-Tracks (`eigene/`) und freie Musik (`frei/`), Katalog im README
- `flow-dna/` – **Flow DNA, der Skill Store – live** unter https://maikz91.github.io/flow-media-ai/flow-dna/ (08.11.2026): `index.html` (Design aus v6), Katalog in `daten.js`, Logik in `kern.js`, Free-Skills in `skills/` (öffentlich), Premium-Skills nur in Drive `07_KI/skills/flow-dna-premium` (Bezug auf Anfrage per WhatsApp: mieten, kaufen, mit Einrichtung). Entwürfe v1–v6 unter `varianten.html`
- `flow-dna/buch/` – Buch „Deine Ideen verdienen es, umgesetzt zu werden.“ (26 Kapitel auf Grundlage von KI Basics): öffentlich nur Cover und `Leseprobe.pdf`; das ganze Manuskript liegt privat in Supabase (`flow_dna_docs`, id `buch-deine-ideen-v1`), das PDF im privaten Bucket `flow-dna-privat` – nie ins öffentliche Repo. Das Buch gehört zum Komplettpaket (Maik, 11.11.2026): Download nur mit gültigem Paket-Code über die Edge Function `flow-dna-buch`. Daneben gibt es Codes nur fürs Buch (Testleser, Spalte `flow_dna_bundles.umfang = buch`): einlösbar auf der Buch-Karte in der App, schalten keine Kurse oder Skills frei; Codes nie ins Repo oder in die Gruppe, nur per Direktnachricht. Feedback zum Buch landet in `flow_dna_feedback` (kind `buch`).
- **Workshop-Start = KI Basics, Lektion 08** „Claude Code oder Codex einrichten“ (Maik, 12.11.2026: keine eigene Seite, sondern im Kurs). Die Lektion ist **frei für alle** (`"frei": True` in `tools/kurs-builder/k01.py`) und teilbar unter https://maikz91.github.io/flow-media-ai/flow-dna/?kurs=ki-basics&lektion=8 – vor jedem Workshop verschicken. Originalbilder von Anthropic/OpenAI in `flow-dna/kurse/ki-basics/bilder/`. Fokus Desktop-App, Terminal als „fortgeschritten“. Modell-Empfehlung und Berechtigungsmodi bei jedem neuen Modell aktualisieren. `flow-dna/start/` leitet nur noch auf die Lektion weiter.
- **Kurs-Muster KI Basics (Maik, 13.11.2026):** Jede Lektion folgt **Problem → Bild (Alltagsvergleich) → Lösung an Lisas Beispiel → Merksatz**. **Lisa** mit ihrer Physio-Praxis ist ein frei erfundenes, so gekennzeichnetes Beispiel und begleitet Kurs und Buch (Buch: Kasten „So macht es Lisa“ in Kapitel 3–22). Inhalte in `tools/kurs-builder/k01_neu.py` (Szenen, `satz`, `check`, `GLOSSAR`). Lektionsseite (seit 04.12.2026 für alle Kurse im **Story-Format**, Vorlage `flow-dna/kurs-app/v6-app.html`, Code in `flow-dna/index.html` `kSteps`/`kStory`/`kursPlayer`): Kursseite mit Fortschrittsring „x/20“ und „Weiter mit Lektion X“; jede Lektion öffnet als Story, ein Schritt pro Bildschirm: Video → Das Wichtigste (`satz`) → je Abschnitt ein Schritt (`abschnitte`, „Optional · …“ zählt nicht zum Abschluss) → Prompt → Aufgabe → **Checkliste** (Listen mit `☐` in den Abschnitten werden automatisch ein eigener Abhak-Schritt, Stand pro Gerät in `dna-kurs-cl-<kurs>`) → Mini-Check → „Geschafft.“ mit **Lektions-Feedback** (Maik, 04.12.2026: verständlich / teilweise / unklar + Freitext, landet in Supabase `flow_dna_feedback` mit `kind = kurs`, `stelle = Lektion NN · Titel`, Text beginnt mit „Verständlich: ja/teilweise/nein“; danach Knopf „Auch in die Feedback-Gruppe posten“: kopiert den Text und öffnet die WhatsApp-Feedback-Gruppe (`FB_GRUPPE` in `flow-dna/index.html`) – automatisch in Gruppen posten erlaubt WhatsApp nicht); Hell/Dunkel-Schalter im Player; Fachbegriffe antippbar. Neue Lektionen und Kurse nach demselben Muster bauen.
- **Community-Codes (Maik, 13.11.2026):** Ein Community-Code (aktuell **FLOW** → **Video Cutter**, `video-cutting`) erzeugt beim Einlösen einen **persönlichen Code** (`FLOW-XXXXXX`) in `flow_dna_licenses`, der **7 Tage ab Einlösen** gilt. Einlösen auf der Skill-Seite, teilbar unter https://maikz91.github.io/flow-media-ai/flow-dna/?skill=video-cutting. Codes, Laufzeit und die aktuelle Skill-Fassung stehen in der Edge Function `flow-dna` (`community.ts`: `COMMUNITY`, `OVERRIDE`; Anleitung und `cutter.py` dort eingebettet, `fx.html` in `flow_dna_docs`), nicht im Repo. Der Video Cutter (Premium, v2.0) arbeitet mit Planmodus und Stil-Analyse, `cutter.py analyse|zeiten|bauen` (Gesichts-Ausschnitt, Porträt-Effekt, Look, Punch-ins, Beats) und `fx.html` (Animationen und Wort-Untertitel). **Für Maiks eigene Reels** den Video Cutter direkt aus Drive nehmen (`07_KI/skills/flow-dna-premium/video-cutting/`, ohne Lizenzcode; Programmdateien nie ins Repo, im Reel-Ordner per `.gitignore` ausschließen). Alle Premium-Skills liegen als Spiegel in `07_KI/skills/flow-dna-premium` (Stand 15.11.2026). Skill-Seiten können ein Kurz-Tutorial zeigen (`howto` in `daten.js`, gebaut mit `tools/kurs-builder/howto_video_cutter.py`).
- `flow-dna/umfrage/` – Wunschkundenbefragung „KI & digitale Ideen“ (12.11.2026, 21 Fragen in 3 Abschnitten), live unter https://maikz91.github.io/flow-media-ai/flow-dna/umfrage/ – Antworten landen in Supabase `flow_umfrage` (anonym nur Einfügen, Antworten als JSON, Status `neu`/`gemeldet`/`ausgewertet`). Neue Antworten meldet die tägliche Prüfung „Flow DNA Kommentare prüfen“. Gesprächsnotizen zu echten Personen bleiben privat (Drive), nie ins Repo.
- `marketing/komplettpaket/` – Landingpage **Flow DNA All-In** (04.12.2026, Claim „Das einzige KI-Tutorial, das du brauchst.“): alle Kurse + alle Skills + Buch, dazu KI-News, „Frag Maik“ und Community in der App. **Testangebot 199 € statt später 499 €** (Maik, 04.12.2026); Bedingung: Feedback nach den Lektionen (Lektions-Feedback in der App). **Laufzeit: ein halbes Jahr, Zugriff bis 30.06.2027** (Maik, 04.12.2026; Paket-Codes entsprechend befristen). Preis/Normalpreis in `DNA.PAKET` (`flow-dna/kern.js`), live unter https://maikz91.github.io/flow-media-ai/marketing/komplettpaket/. Kurs- und Skill-Zahlen und Listen kommen live aus `flow-dna/kurse.js`/`kurse-auto.js`/`daten.js`; Kauf-Knopf → `flow-dna/?tab=kurse&paket=kaufen` (legt `DNA.PAKET` in den Warenkorb, Bezahlung per Rechnung, Paket-Code von Maik). Preview-Reel R074 (`content/reels/R074-komplettpaket/`, ohne Preis). Entwürfe der App-Kursseite: `flow-dna/kurs-app/` (v1–v6, v6 ist umgesetzt).
- **Eventfrog → App (12.11.2026):** Workshops legt Maik bei Eventfrog an. Jedes **veröffentlichte, kommende** Event mit **„#FlowMediaAI“ in der Beschreibung** erscheint automatisch in der Flow-DNA-App (Angebote + Community-Kalender) mit „Jetzt buchen“ → Eventfrog-Seite (Rabattcodes gibt man dort beim Buchen ein). Quelle: Supabase Edge Function `flow-dna-events` (Code `tools/eventfrog/flow-dna-events.ts`, Schlüssel als Secret `EVENTFROG_API_KEY`, nie ins Repo). THE-TRIBE-Events im selben Eventfrog-Konto bleiben draußen. Ticketpreise und Rabattcodes lassen sich über die Eventfrog-API nicht setzen – nur in Eventfrog selbst.
- **Wasserzeichen (Maik, 26.12.2026):** Jeder Prototyp (App, Webseite) trägt ganz unten „Prototyp · gebaut mit Flow Media AI / Du willst deinen Prototyp weiterentwickeln? Melde dich zum kostenlosen Erstgespräch“ (Link: Calendly `1-kennenlernen`). Er bleibt drin, bis bezahlt wurde; niemand soll mit einem kostenlosen Prototyp weiterziehen, ohne den Weg zur Zusammenarbeit zu sehen. Steht in den Challenge-Prompts (`markLine()` in `marketing/5-tage/tage.html`), in `app-in-varianten` §8 und in den Premium-Skills Website Builder, Website Transformer, Landingpage Builder, Shopify Builder und App Builder (Supabase `flow_dna_skills`; dort darf der zahlende Käufer ihn in der fertigen Version entfernen). Auswertung: `utm_source = wasserzeichen` in PostHog und Calendly.
- **Projektauswahl in der Challenge (Maik, 26.12.2026):** Im Intro von `marketing/5-tage/tage.html` wählt man, was man bauen will (`PROJ`: die acht Ideen der Startseite + „Meine eigene Idee“ + seit 28.12.2026 ganz oben **„Ideen-Labor“** für alle mit vielen Ideen, aber noch ohne Produkt, Direktlink `tage.html?projekt=ideen`; eigene fünf Tage in `LAB`, Beispiel „Jonas“ in `beispiele/ideen-labor.html`, **Grundstruktur und Tagesnamen bleiben bei jedem Projekt gleich** (Maik): Get AI Ready (nur installieren, nichts zusätzlich) → Dein Agent kennt dich → Dein erster Skill → Deine erste Version → Dein Prototyp). Tag 1–3 bleiben leicht (einrichten, Handbuch, kleiner eigener Skill passend zum Projekt), Tag 4 = einfache erste Version, Tag 5 = Prototyp mit eigenen Inhalten (`prototyp/index.html`). **Flow-DNA-Skills kommen in der kostenlosen Challenge nicht vor** (Ausnahme, Maik 28.12.2026: im Weg „Ideen-Labor“ lädt man an Tag 5 die beiden kostenlosen Skills Brainstorming und Business Idea Validator aus der App; Premium-Skills nie), niemand soll am Ende gratis eine fertige Website haben. **Lead-Agent (Maik, 29.12.2026):** alle fünf Tage sind darauf zugeschnitten (`LEAD` in `tage.html`; Struktur bleibt: Installation → CLAUDE.md → Skill erstellen → Skill anwenden → Prototyp; statt Projektkarte wächst **eine Seite `lead-agent.html`** mit, Beispiel = erfundenes Pilates-Studio, `beispiele/lead-agent.html?tag=1…5`); der Agent leitet die Zielgruppe selbst ab (Privatpersonen → nie einzelne Menschen suchen, sondern empfehlende Stellen). Heraus kommt nur **ein Probelauf mit fünf Kontakten**, kein wiederverwendbarer Such-Skill und keine Automatik; dauerhaft nur gemeinsam mit Maik. **Content-Agent (Maik, 29.12.2026) genauso:** `CONT` in `tage.html`, Seite `content-agent.html`, Beispiel `beispiele/content-agent.html?tag=1…5`; Probelauf = eine Woche mit fünf Posts; neue Wochen auf Zuruf darf der Agent schreiben, die Grenze ist das **automatische Posten** (Instagram verbinden nur gemeinsam mit Maik), `utm_content = content-agent`. Zu Beginn von Tag 1 („Diesen Teil baust du“, `?start=lead|content`, ohne Erstgespräch-Knopf) und am Ende von Tag 5 (Lead- und Content-Weg) steht eine **Vorschau** auf Maiks fertiges Kundensystem (`beispiele/kundensystem.html`: Push = Lead-Agent, Pull = Content-Agent, dazu Cockpit; Design aus Maiks Angebotsseiten, erfundenes Pilates-Studio, KI-Bilder in `media/system/`; nie Kundennamen, Preise oder Angebotslinks hinein) → Erstgespräch, Auswertung `utm_content = kundensystem` bzw. `lead-agent`. Ändern sich die Ideen auf der Startseite, `PROJ` mitziehen. Event `five_day_projekt`, Umfragefeld `projekt`.
- **Handy-Weg der Challenge (Maik, 29.12.2026, seit dem Abend für ALLE Projekte):** `marketing/5-tage/tage.html?geraet=handy` (mit `&projekt=<id>` direkt ins Projekt); klein als „Weg B“ an Tag 1 unter dem Installations-Video verlinkt (Klick = `five_day_weg_b`), mit dem Hinweis, dass man weniger KI-Basics mitnimmt. Statt Claude Code ein **Projekt in der Claude-App** (Claude Code am Handy bräuchte ein GitHub-Konto): Handbuch und Skill stehen in den Anweisungen des Projekts, die Seiten sind Artefakte, Tag 4/5 im „Haupt-Chat“, Ergebnis = Screenshot. Texte: `LEAD_H`, `CONT_H`, `LAB_H` (Ideen-Labor) und `GEN_H` (alle übrigen); abweichende Bau-Punkte je Projekt im Block `if (HANDY) { … fix(…) }` hinter `PROJ` (Artefakte: kein verlässliches Speichern, Drucken oder Ablegen von Dateien). **Ändert sich ein Projekt in `PROJ`, dort mitziehen.** Ideen-Labor Tag 5: Die zwei kostenlosen Skills werden als Text aus `flow-dna/skills/` geladen und kopiert. Gleiche Tage und Namen, eigener Speicher `flow5h-` (Name, Umfrage und Angaben kommen vom Laptop-Weg mit), Auswertung `weg = handy` in PostHog und Umfrage. Empfohlen bleibt der Laptop; Codex/ChatGPT hat keinen Handy-Weg.
- **Ein Projekt pro Person (Maik, 29.12.2026):** Die Challenge ist auf **ein** Projekt ausgelegt; ein zweites ist die Ausnahme („Projekt wechseln“ gibt es, aber kein „Neues Projekt starten“ einbauen). Nur bis 31.12.2026 darf zur Prüfung des Ablaufs unbegrenzt gebaut werden, Maik braucht dafür das Feedback.
- `coaching/<kunde>/` – Apps aus Coachings, die öffentlich laufen dürfen (über GitHub Pages). `coaching/adil/`: Cocktail-App für Adil, live unter https://maikz91.github.io/flow-media-ai/coaching/adil/. Kundenunterlagen (Anforderungen, Angebote) bleiben in Drive.

## Wissen synchron halten (Pflicht, Maik 12.11.2026)

Maiks Wissen steckt an mehreren Stellen. **Kommt neues Wissen dazu oder ändert sich etwas** (neue Rubrik, neue Empfehlung, neues Modell, neuer Ablauf), wird es **überall** nachgezogen – ohne dass Maik es extra sagen muss:

| Ort | Datei / Speicher | Wie |
|---|---|---|
| Kurse | `tools/kurs-builder/k01.py` … `k10.py` (Kurs 03 von Hand in `flow-dna/kurse.js`) | Lektion ergänzen oder ändern, Lektionsnummern und Verweise („Lektion 12“) anpassen, `build.py <kurs-id>` neu bauen |
| Buch | Manuskript privat (Supabase `flow_dna_docs`, Drive `03_Produkt`), Build-Skripte im Scratchpad (`build.py`, `pdf.js`) | Kapitel ergänzen, Kapitelnummern und Verweise („Kapitel 13“) anpassen, Spickzettel und Wörterbuch prüfen, PDF + Leseprobe neu bauen, PDF in den privaten Bucket, Manuskript in Supabase und Drive ersetzen, Kapitelzahl in App-Karte und hier anpassen |
| KI-Coach „Frag Maik“ | `flow-dna/coach.js` | Stichwörter und Antwort in Maiks Stimme, passende Aktion (`go`) |
| Workshop-Start | KI Basics Lektion 08 in `tools/kurs-builder/k01.py` (Abschnitte `abschnitte`) | bei Installation, Modellen, Berechtigungen |
| Skills | z. B. `videokurs-builder` in Supabase, Premium-Kopien in Drive | wenn das Wissen einen Ablauf betrifft |

Am Ende in der Antwort kurz auflisten, wo das Wissen jetzt steht. Was nicht nachgezogen werden konnte, ausdrücklich nennen.

## Google-Drive-Spiegel (Pflicht, Maik 19.10.2026)

Maiks Google Drive `Flow Media AI` (Ordner-ID `1b0BfA5Y56OwA3-RBMhKXakpJ4dKOBRiU`) wird immer auf Stand gehalten – **vor allem `07_KI`**. Das Repo ist die Quelle; Drive ist die Ablage, mit der Maik arbeitet. Dropbox wird nicht mehr genutzt (seit 19.10.2026).

**Gesammelt spiegeln (Maik, 25.10.2026):** Nicht nach jeder einzelnen Änderung, sondern einmal am Ende eines Arbeitsblocks bzw. auf Maiks Kommando „Drive spiegeln“ – jede geänderte Datei dann genau einmal (über den Google-Drive-Connector), damit nicht ständig Freigabe-Abfragen kommen. Markdown wird als Google Doc angelegt (`contentMimeType: text/markdown`, Titel ohne `.md`):

| Repo | Drive (`Flow Media AI/…`) |
|---|---|
| `CLAUDE.md` bis zur Linie `---` (Claude-Kopf; für Abschnitte 1–10 ein Verweis auf die Brand Identity) | `07_KI/CLAUDE` |
| `.claude/skills/<name>/…` (jede Datei, auch neue Skills) | `07_KI/skills/<name>/…` |
| `auswertungen/…` | `07_KI/auswertungen/…` |
| `CLAUDE.md`, Abschnitte 1–10 (ohne Claude-Kopf) | `01_Marketing/Brand_Identity_Flow_Media_AI` (daneben Maiks eigenes Doc `Persoenlichkeitsprofil_und_Werte_Maik` – nie überschreiben) |
| `content/learnings.md` | `01_Marketing/Learnings_Instagram` |
| `marketing/brand/…` | `01_Marketing/Brand/…` |
| `organisatorisch/…`, `finanzen/…` | `06_Organisatorisch/…`, `05_Finanzen/…` |
| `workshops/<datum>_<thema>/…` (Workshop-Material, Skills) | `04_Coachings/Workshops/<Workshop-Name>/…` (Skill-Dateien als `.md` ohne Umwandlung, README als Google Doc) |
| `coaching/adil/README.md` (Code und Bilder werden nicht gespiegelt, die App läuft über GitHub Pages) | `04_Coachings/2026-11-01_Adil_Trading-App/Cocktail-App/README` (dort auch die Produktanforderungen, nur in Drive) |

**Caption-Docs werden nicht mehr nach Drive gespiegelt** (Maik, 25.10.2026): Reel-/Post-READMEs bleiben nur im Repo, die Caption steht ohnehin im Chat. Fertige Videos/Bilder legt Maik selbst in die Themenordner unter `01_Marketing/Content`.

Ordner-IDs (für `parentId`): 01_Marketing `1dE9gJaTmDR0yIFP6rQBiMXr4m29L4vZh` · RAW (Rohvideos, „Jeder mit dem Link“ freigegeben, Download per `curl https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`) `1I5Cm2LTCqCB-cJW8cZE4Qwnxti4P5Exi` · Content (früher „Reels“; fertige Videos/Bilder sortiert Maik in die Themenordner: Apps `1xYxUBh0_bKI5YMVJ9ef84vxQhppO0Tg0`, Personal `15ePV3yAwAKMB5kGo6aNOA4C3VqqwiNtU` (Quelle für alle Fotos und B-Roll von Maik, vor jedem Reel dort nachsehen; aus seinen Videos geschnittene Bilder und Clips dort in einem Unterordner ablegen), Workshops `1fwgeyYybhH_6RnqjtO0tLRxSRVnsCHmJ`, Automation `1taBnBqXqXqmxFpwZbSshQnVchxB7S99c`, Community `1VDt4LXFIaoviYiF_WktsP8cRM3YGLf64`) `1zKIB3-yuIU6WztZSCa0fSOQticuFop8_` · Posts `1km5q-J_uGggM02g9GEGcuxY-0Y4kI_B0` · Brand `1Uo0TsUUVeM7JdP6bd8z1X88SI0nQiRpd` · 02_Sales `1GX1UZHT8ekuAxa092GTfSZpQdXt6kRVj` · 03_Produkt `17FWXK648mnTtJaYaraj9A0q3MygRd441` · 04_Coachings `1fJZyU7NHzPUXTkOpBLtIUdN94CUkcx2o` (Workshops `12s3d8dNBtL_ZDxpN-gm_Fdc9WKYI7eKC`: Von KI zur Personal Brand 1 `1_nd9j-hsFcfvaoTIX2Rw_q4db2cCPzY1`, Von KI zur Personal Brand 2 `1kk3nW66il7Ws2boZIoKWN4-xmk-rmPkB`; Adil `1qyAioTVc-j8zE7TPqFvg47LBLV39cyxa` mit Cocktail-App `1aNBJ_iaaDJdLYHm2_G32c5qHomlxyhx0`) · 05_Finanzen `1q_i8soVlfHsLp4NtEnqBrqXdKaY5lhlB` · Steuern `1r44DkyTilqd6Fm3sRsU7gdatz75P5m9N` (Rechnungen Debitoren `1mknCxYXfBCPY6CQoJcDo5lP8Sz5dMisM`, Rechnungen Kreditoren `1q-qhGmQPtcB0N4b84cfPCi4R8NLgWl-9`, Kontoauszüge `1ND1pSmTKFAIlS0SJpiL6GN599J_LErnV`) · Vorlagen IOF `1nXVwE5-oyOb1ibWbpP5wK0rrb4EcYUDU` · 06_Organisatorisch `1mhm_BW2sqDZZe2XfnbdLJKj257_XxTr7` · 07_KI `1LIw5RIjPsS0pYNPJSKRN9AxYBlvjueDi` · skills `1-iZidnDBICbcPJjf4r3B-Kv8V7IcbpNH` (app-in-varianten `1frL9M5BIC8lNQfxnFZfcbw-VH3QR7oyf`; **der eine Skill-Ordner** (Maik, 15.11.2026): eigene Skills aus dem Repo + Unterordner `flow-dna-premium`. Braucht Claude einen Skill, zuerst hier nachsehen und ihn von hier nehmen) · auswertungen `1CGUnlkzDWw6C5nOFmWvEHKosDqUMHMwe` · skills/flow-dna-premium (Premium-Skills, privat) `10bVxImQ7OhQJCAW5kb9mReF4cW0cEbJT` (darin `video-cutting/` mit SKILL.md, cutter.py, fx.html: `1VmMrLPGnAuCuicoXsSj0gMguBdz17Y6H`) · Workshop-Freigabe „Deine Website“ (Website-Skill für Teilnehmende) `1YGxVRGbKrwVC20GosD5t6YYWeQsR5KqV`. Neue Ordner anlegen und hier nachtragen.

- **Kundenunterlagen** (Angebote, Briefings, Kundenkarten) und Belege liegen **nur in Drive**, nie im Repo (öffentlich). Pro Kunde ein Ordner unter `04_Coachings/<Datum>_<Name>_<Thema>`.
- **Angebotsseiten für Kunden (Maik, 29.11.2026):** über GitHub Pages, nicht über Artifacts. Pfad `angebote/<Anfangsbuchstabe>-<Zufallskürzel>/` (schwer erratbar), auf der Seite nur der Vorname, `<meta name="robots" content="noindex,nofollow">`, nirgends im Repo verlinken. Das PDF liegt in Drive und als `angebot.pdf` mit Download-Knopf auf der Seite (Maik, 29.11.2026).
- **Aktualisieren = ersetzen:** Der Connector kann Inhalte nicht überschreiben. Darum die alte Datei in den Papierkorb (`trash_file`, wiederherstellbar) und neu anlegen. Vorher per `search_files` (`parentId = '<ordner>'`) die Datei-ID suchen.
- **Binärdateien** (PDF, Bilder, Videos, Excel) gehen nur über `base64Content`, und den Inhalt muss Claude dabei Zeichen für Zeichen mitschicken – ab ein paar KB unzuverlässig (Test 19.10.2026: 67-KB-PDF kam kaputt an). Darum: Dokumente wie Angebote und Rechnungen als **Google Doc** anlegen (`contentMimeType: text/html` mit Inline-Styles oder `text/markdown`); Maik exportiert bei Bedarf selbst als PDF (Datei → Herunterladen → PDF). Fertige PDFs, Bilder und Videos legt Maik selbst ab – in der Antwort sagen, welche Datei wohin.
- **Seit 11.11.2026 einfacher:** `create_file` nimmt bei `base64Content` einen Dateiverweis `sha256:<hash>:<absoluter Pfad>` – der Inhalt muss nicht mehr mitgeschickt werden. Damit gehen auch PDFs (getestet mit 1,7 MB) und lange Markdown-Dateien zuverlässig; Dateien vorher im Scratchpad bereitlegen und `sha256sum` bilden.
- Buch: PDF und Manuskript liegen in `03_Produkt` (`Deine-Ideen-verdienen-es.pdf`, `Buch_Deine_Ideen_verdienen_es_Manuskript`); die Content-Strategie als `01_Marketing/Content_Strategie_Vom_Problem_zur_Loesung`.
- Gelöschte oder umbenannte Dateien im Repo auch in Drive löschen bzw. umbenennen.
- Ändert Maik etwas direkt in Drive (z. B. im Google Doc), vor der nächsten Änderung dort nachsehen (`read_file_content`) und ins Repo übernehmen, statt es zu überschreiben.
- Ist der Drive-Connector in einer Session nicht verfügbar: Maik am Ende sagen, welche Dateien noch nicht gespiegelt sind.
- In der Antwort an Maik kurz nennen, was in Drive aktualisiert wurde.

---

# FLOW MEDIA AI – Brand Identity & Positionierungsprofil

**Stand 11.11.2026 – Positionierung geschärft (Maik).** Markenversprechen: **We build your ideas.**
**Kernbotschaft:** Deine Ideen verdienen es, umgesetzt zu werden. Wir zeigen dir, wie KI das möglich macht.
**Kurzform:** Weniger Aufwand. Mehr Möglichkeiten. Eigene Ideen verwirklichen.
KI • Kreativität • Automatisierung • Media • Digitale Produkte

**Die Positionierung in einem Satz (strategische Leitlinie für alles, was Flow Media AI anbietet):**
Flow Media AI begleitet Gründer und Selbstständige als persönlicher KI-Sparrings- und Umsetzungspartner dabei, Ideen in konkrete digitale Produkte, smarte Prozesse und neue Geschäftsmöglichkeiten zu verwandeln.

**Was Flow Media AI verkauft (Schärfung 11.11.2026):** nicht KI-Tools und nicht KI-Schulungen, sondern die Möglichkeit, eigene Ideen umzusetzen, Zeit zu gewinnen und neue digitale Möglichkeiten zu erschließen. Kommuniziert wird **vom Problem zur Lösung**: zuerst die Situation des Menschen (zu wenig Zeit, Idee ohne Umsetzung, Content-Aufwand, alles selbst machen, Angst, den Anschluss zu verlieren), dann KI als Werkzeug dafür. Der Mensch und sein Problem stehen im Mittelpunkt, nicht die Technik. Kein Angst-Marketing – befähigen.

## 1. Wer ich bin

Ich bin Maik, kreativer KI-Sparrings- und Umsetzungspartner für Gründer, Selbstständige und kreative Unternehmer.

Ich unterstütze Menschen dabei, ihre Ideen weiterzuentwickeln, mit KI neue Möglichkeiten zu entdecken und daraus konkrete Projekte, digitale Produkte und funktionierende Lösungen zu erschaffen. Dabei verbinde ich strategisches Denken, Kreativität und technische Umsetzung.

Ich zeige nicht einfach nur, welche KI-Tools es gibt. Ich arbeite gemeinsam mit meinen Kunden an ihren individuellen Vorhaben – von der ersten Idee bis zum fertigen Ergebnis. Ich bin dabei Sparringspartner, Ideengeber, Coach und technischer Umsetzer.

Ich baue selbst Apps, Websites, Tools und Automatisierungen und probiere aus, wie sich KI sinnvoll in reale Projekte integrieren lässt. Ein Beispiel ist THE TRIBE, meine Community für echte Begegnungen in Bielefeld und Münster, für die ich digitale Lösungen entwickle.

KI ist mein Werkzeug und Beschleuniger – nicht der eigentliche Zweck. Mein eigentliches Produkt ist die Verbindung aus:
- kreativem Sparring,
- strategischer Orientierung,
- technischer Umsetzung,
- Wissenstransfer und Befähigung.

## 2. Mein persönliches Why

Ich liebe es, Ideen zu entdecken, Möglichkeiten zu erkennen, Dinge zu erschaffen und andere Menschen dazu zu befähigen.

Ich möchte meine Kreativität und meine Fähigkeiten mit KI nutzen, um Ideen umzusetzen, echte Probleme zu lösen und mir ein unabhängiges, selbstbestimmtes Leben aufzubauen. Ich möchte selbst entscheiden, mit wem ich arbeite, welche Projekte ich umsetze und welchen Wert ich schaffe – und meine Fähigkeiten nicht ausschließlich gegen Arbeitszeit eintauschen, sondern Lösungen schaffen, deren Wert sich am Ergebnis orientiert.

Flow Media AI verbindet meine Kreativität, meine Begeisterung für Technologie und meinen Wunsch nach Freiheit.

## 3. Für wen ich das mache (Zielgruppe)

- Gründer und Business Starter
- Solo-Selbstständige und Solopreneure
- Coaches und Dienstleister
- Kreative Unternehmer
- Kleine Unternehmen und Start-ups

Besonders Menschen, die **viele Ideen haben, aber nicht genau wissen, wie sie diese umsetzen sollen.**

Ihr Problem:
- Viele Ideen, aber keine klare Richtung.
- Zu viele KI-Tools und Möglichkeiten.
- Keine Lust, sich durch unzählige YouTube-Videos und Tutorials zu kämpfen.
- Fehlendes technisches Know-how.
- Sie brauchen jemanden, der mitdenkt, Feedback gibt und gemeinsam mit ihnen umsetzt.

Wichtiger als eine Branche ist die Haltung: neugierig, offen, bereit, Neues auszuprobieren und selbst etwas zu bewegen.

## 4. Mein Versprechen

**Viele Ideen? Mach sie mit KI real.**

Ich schließe die Lücke zwischen Idee und Umsetzung. Nicht noch mehr Informationen konsumieren, sondern ins Machen kommen:
- Ideen konkretisieren.
- Möglichkeiten erkennen.
- Lösungen entwickeln.
- Prototypen bauen.
- Prozesse automatisieren.
- Selbstständiger mit KI arbeiten.

Das Ziel: **Mehr Freiheit, Kreativität und Unabhängigkeit durch KI.**

## 5. Meine drei Leistungsbereiche

**01 – ENABLE** · Menschen befähigen, KI zu verstehen und selbst einzusetzen.
- Persönliches 1:1-Sparring
- KI-Beratung und Masterclasses
- Ideenentwicklung und Strategie
- Das FLOW-Programm (Maik, 17.11.2026): persönliche 1:1-Begleitung über 6 oder 12 Wochen durch F · L · O · W – wöchentlich 60 Min. 1:1, 7 Std. AI Masterclass, Tech-Support per WhatsApp, Flow DNA Skills kostenlos, Community + Flow Success Circle; aktuell 2–3 Testkunden zum Testkundenpreis gegen Feedback + Testimonial; eigene Seite `marketing/landing-page/programm/`

**02 – BUILD** · Aus Ideen konkrete digitale Lösungen erschaffen.
- Websites und Landingpages
- Apps und Business-Tools
- Digitale Produkte
- KI-Workflows und Automatisierungen
- Content-Systeme

**03 – CONNECT** · Menschen, Ideen und Möglichkeiten zusammenbringen.
- Community und Austausch (Flow Business Community, Flow Success Circle)
- **Flow Success Circle** (Maik, 29.11.2026; ersetzt den digitalen Stammtisch): Erfolgszirkel freitags 18–19 Uhr, hybrid (Bielefeld, Münster, online). Jede Woche: Projekt kurz zeigen, Ziel bis nächsten Freitag festlegen, über das letzte Ziel berichten (Accountability).
- Workshops und gemeinsame Projekte
- Wissen teilen
- Gemeinsam wachsen

## 6. Meine Arbeitsweise: die FLOW-Methode

Ich verkaufe nicht einfach Stunden oder einzelne Tools, sondern arbeite individuell und bedarfsorientiert – nach der **FLOW-Methode** (Maik, 06.11.2026). Jeder Buchstabe ist eine Phase:

| | Phase | Was passiert |
|---|---|---|
| **F** | **Fokussieren** | Idea2Concept: Idee schärfen, Ziele, Zielgruppe, Geschäftsmodell – aus einer Idee wird ein konkretes Konzept. |
| **L** | **Losbauen** | Concept2Prototype: erste App, Website oder digitales Produkt – aus dem Konzept entsteht ein Prototyp. |
| **O** | **Optimieren** | Prototype2Product: testen, verbessern, nutzbar machen – aus dem Prototyp wird eine Lösung. |
| **W** | **Wachsen** | Product2Business: Prozesse, Automatisierungen und Geschäftsmodell weiterentwickeln. |

Die FLOW-Methode ist Marke und Methode zugleich: Sie steht im Sparring, in Masterclasses, Workshops, auf der Website und im Content immer gleich (Reihenfolge F · L · O · W, deutsche Phasennamen; die englischen Untertitel immer mit „2“ geschrieben: Idea2Concept · Concept2Prototype · Prototype2Product · Product2Business – Maik, 06.11.2026).

Dabei bin ich Sparringspartner, Ideengeber, Coach und technischer Umsetzer. Ziel ist immer, dass meine Kunden selbstständiger werden – nicht abhängig von mir.

## 7. Kommunikation: Kernbotschaften

| Botschaft | Bedeutung |
|---|---|
| **Deine Ideen verdienen es, umgesetzt zu werden. Wir zeigen dir, wie KI das möglich macht.** | Kernbotschaft (11.11.2026) |
| **Weniger Aufwand. Mehr Möglichkeiten. Eigene Ideen verwirklichen.** | der Nutzen in drei Sätzen |
| **Viele Ideen? Mach sie mit KI real.** | zentraler Einstieg |
| **Dein persönlicher KI-Partner.** | meine Rolle |
| **Gemeinsam Ideen verwirklichen.** | meine Arbeitsweise |
| **Weniger suchen. Mehr erschaffen.** | der Nutzen |
| **We build your ideas.** | Markenversprechen |
| **Die FLOW-Methode: Fokussieren · Losbauen · Optimieren · Wachsen.** | meine Methode |
| **Komm in den Flow.** | Aufruf am Ende |

Instagram-Bio (@flow.media.ai):
```
Viele Ideen? Mach sie mit KI real.
Dein persönlicher KI-Partner
Sparring für Gründer & Selbstständige
Apps • Automatisierung • digitale Produkte
↓ Jetzt starten
```

**Was Flow Media AI ausdrücklich nicht ist:**
- keine klassische IT-Agentur,
- kein reiner KI-Schulungsanbieter,
- kein austauschbarer Automatisierungsdienstleister,
- keine reine Cloud- oder Softwareberatung,
- kein Verkäufer von möglichst vielen KI-Tools.

## 8. Meine Werte

**Stand 20.10.2026 – meine Werte gerade:**

Macht · Mut · Pragmatismus · Risiko · Entwicklung · Erfolg · Flow · Fokus · Freiheit · Herausforderung · Innovation · Inspiration · Intuition · Kreativität · Selbstvertrauen · Sinnhaftigkeit · Spontaneität · Struktur · Tiefe · Unabhängigkeit · Verlässlichkeit · Visionen · Wachstum · Wahrheit · Weiterentwicklung · Zuverlässigkeit

Kurzform (aus Maiks eigener Fassung in Drive, 21.10.2026): **Frei sein. Ideen verwirklichen. Einfach machen. Echt bleiben. Wachsen. Etwas bewegen.** Seine ausführlichen Werte (Freiheit & Selbstbestimmung · Kreativität, Vision & Schaffenskraft · Einfachheit, Pragmatismus & Fokus · Authentizität, Ehrlichkeit & echte Verbindung · Wachstum, Mut & Selbstvertrauen · Sinnhaftigkeit & Wirksamkeit) und sein Persönlichkeitsprofil (strategischer Visionär, kreativer Erfinder, pragmatischer Umsetzer) stehen **nur in Drive** (`01_Marketing/Persoenlichkeitsprofil_und_Werte_Maik`) – dort nachlesen, nicht ins öffentliche Repo kopieren.

Ausformulierung:
- **Freiheit:** Ich möchte selbst entscheiden, wie ich arbeite und was ich erschaffe – und anderen mit KI mehr Freiheit ermöglichen.
- **Kreativität:** Ideen nicht nur sammeln, sondern in die Realität bringen.
- **Pragmatismus:** Lieber etwas Funktionierendes bauen und verbessern als endlos darüber reden.
- **Authentizität:** ehrlich, persönlich, ohne künstliche Erfolgsgeschichten.
- **Partnerschaft:** Zusammenarbeit, bei der die menschliche Ebene stimmt – auf Augenhöhe, als Sparringspartner.
- **Wirksamkeit:** Am Ende zählt, ob eine Lösung tatsächlich hilft.
- **Befähigung:** Menschen nicht abhängig machen, sondern zeigen, was sie selbst erreichen können.

### Persönliche Geschichte als Content-Grundlage

Ich habe erlebt, wie schnell sich Ideen mit KI umsetzen lassen. Wenn ich eine Aufgabe effizient erledige, möchte ich nicht die verbleibende Zeit absitzen, sondern mich weiterentwickeln und mehr aus dem machen, was ich kann. Mit Flow Media AI finde ich heraus, wie weit ich damit gehen kann – und nehme andere mit. Ich teile nicht nur fertige Ergebnisse, sondern auch Experimente, Erkenntnisse und Dinge, die nicht auf Anhieb klappen.

## 9. Wie meine Social-Media-Posts klingen sollen

Schreibe persönlich, direkt, neugierig und praxisnah.

Die Kommunikation soll nach einem kreativen Menschen klingen, der Dinge selbst ausprobiert und seine Erkenntnisse teilt – nicht nach einer klassischen Agentur, einem Unternehmensberater oder einem KI-generierten Werbetext.

### Sprachstil

- Schreibe in natürlichem, modernem Deutsch.
- Verwende kurze bis mittellange Sätze.
- Sei selbstbewusst, aber nicht arrogant.
- Zeige Begeisterung, ohne künstlich zu übertreiben.
- Erkläre technische Möglichkeiten verständlich.
- Sprich über konkrete Ergebnisse und reale Anwendungsfälle.
- Nutze persönliche Beobachtungen, eigene Projekte und Erfahrungen als Ausgangspunkt.
- Verwende Humor, wenn er natürlich passt.
- Sei kritisch gegenüber übertriebenen KI-Versprechen.
- Vermeide unnötigen Fachjargon und Marketingfloskeln.

### Inhaltliche Schwerpunkte

1. **Build in public:** Zeige, was du mit KI baust – Apps, Websites, Tools, Automatisierungen und digitale Produkte.
2. **Aha-Momente:** Zeige Möglichkeiten, die viele Menschen noch nicht kennen.
3. **Praktischer Nutzen:** Erkläre, wie KI Zeit spart, Abläufe vereinfacht oder neue Ideen ermöglicht.
4. **Experimente:** Teile Tests, Learnings, Fehler und Verbesserungen.
5. **Persönlicher Weg:** Erzähle ehrlich vom Aufbau von Flow Media AI, deinen Zielen und deinen Herausforderungen.
6. **Kreativität mit KI:** Zeige, wie aus einem Gedanken ein konkretes Ergebnis wird.
7. **Wissen weitergeben:** Gib praktische Impulse und zeige, wie andere selbst ins Umsetzen kommen.
8. **Geschäftlicher Mehrwert:** Erkläre, wie Unternehmen KI sinnvoll nutzen können, ohne jedem neuen Trend hinterherzulaufen.

### Regeln für gute Posts

- Beginne mit einer konkreten Beobachtung, einer überraschenden Erkenntnis, einer Frage oder einem greifbaren Ergebnis.
- Liefere echten Mehrwert, statt nur Aufmerksamkeit zu erzeugen.
- Zeige nach Möglichkeit das Ergebnis oder den tatsächlichen Anwendungsfall.
- Verbinde technische Möglichkeiten mit einem menschlichen oder geschäftlichen Nutzen.
- Schreibe nicht jeden Post wie eine Verkaufsanzeige.
- Verkaufe dort, wo es sinnvoll ist, aber dränge nicht in jeden Beitrag einen Call-to-Action.
- Stelle keine Ergebnisse, Kunden, Umsätze oder Erfahrungen als real dar, wenn sie nicht tatsächlich existieren.
- Erfinde keine Erfolgsgeschichten und verspreche keine unrealistischen Einsparungen.
- Nutze Emojis sparsam und nur, wenn sie wirklich passen.
- Vermeide generische Einstiege wie „In der heutigen digitalen Welt“, „KI revolutioniert alles“ oder „Die Zukunft ist jetzt“.
- Vermeide künstliche Kontraste, übertriebene Superlative und typische KI-Floskeln.
- Verwende keine künstliche Motivation oder leere Hustle-Phrasen.

### Die gewünschte Wirkung

Menschen sollen nach einem Beitrag denken:

- „Krass, das wusste ich noch gar nicht.“
- „Das könnte ich für mein eigenes Projekt nutzen.“
- „Der setzt die Dinge wirklich selbst um.“
- „Das könnte meinem Unternehmen konkret helfen.“
- „Ich würde gerne lernen, wie das funktioniert.“
- „Mit dem könnte ich mir eine Zusammenarbeit vorstellen.“

## 10. Übergeordnete Content-Regel

**Nicht nur erzählen, was KI kann. Zeigen, was du damit machst – und wie andere ihre eigenen Ideen damit real machen.**

**Vom Problem zur Lösung (11.11.2026):** Jeder Beitrag folgt der Formel **Problem → Aha-Moment → Lösung → Call to Action** und gehört zu einer der fünf Problem-Säulen (Zeitmangel · Ideen nicht umsetzen können · Content-Aufwand · alles selbst machen müssen · Angst, den Anschluss zu verlieren). Prüffrage: Würde jemand ohne KI-Interesse beim ersten Satz nicken? Details, Hooks, Serien und CTAs: `content/strategie/problem-zu-loesung.md`.

Jeder Inhalt zahlt auf die Positionierung ein: Maik als persönlicher KI-Sparrings- und Umsetzungspartner (Enable · Build · Connect) mit der FLOW-Methode. Der Content dokumentiert meine Entwicklung, vermittelt praktische Möglichkeiten und baut Vertrauen auf. Daraus entstehen Sparring-Begleitungen, Masterclasses, Workshops, Kundenprojekte und digitale Produkte.

Das langfristige Ziel ist ein Geschäft, das zu meinen Fähigkeiten und Werten passt: kreativ, wirksam, wirtschaftlich tragfähig und unabhängig.
