from szenen import *
# Kurs 01 · KI Basics – das Fundament für alle weiteren Kurse (Aufbau von Maik, 11.11.2026):
# erst das Mindset (KI als Mitarbeiter), dann Technik, Arbeitsumgebung, Erweiterungen, Agenten, Sicherheit.
KURS = {
 "nr": "01", "code": "FLOW-BASICS-41", "umsetzen": "ca. 4 Std.",
 "intro": {"titel": "KI ist dein Mitarbeiter – so führst du ihn", "scenes": [
  T("Flow DNA · Kurs von Maik Zschach", "KI *Basics.*", "Willkommen im Kurs KI Basics von Maik. Hier lernst du nicht, bessere Prompts zu schreiben. Du lernst, deine KI zu führen – wie einen Mitarbeiter.", pic=True),
  ST("Sechs Bereiche", ["Mindset", "Grundlagen", "Workspace", "Erweitern", "Agenten", "Sicher arbeiten"], "Sechs Bereiche: erst die richtige Haltung, dann die Technik dahinter, deine Arbeitsumgebung, Erweiterungen, Agenten – und sicheres Arbeiten."),
  SP("Weniger prompten. Mehr *sprechen.* Besser delegieren.", "LEITGEDANKE", "Der Leitgedanke des Kurses: weniger prompten, mehr sprechen, besser delegieren – und gemeinsam etwas erschaffen."),
 ]},
 "lektionen": [
  # ───────── 1 · AI Mindset ─────────
  {"bereich": "AI Mindset · Die richtige Zusammenarbeit", "titel": "KI als Mitarbeiter behandeln",
   "scenes": [
    T("Lektion 01", "Kein Werkzeug. Ein *Mitarbeiter.*", "Die meisten nutzen KI wie eine Suchmaschine: Frage rein, Antwort raus. Viel mehr bekommst du, wenn du sie wie einen neuen Mitarbeiter behandelst.", size="m"),
    VS("Zwei Arten, mit KI zu arbeiten", ("Werkzeug", "Frage – Antwort", ["Eine Frage, eine Antwort", "Jedes Mal bei null", "Allgemeine Ergebnisse"]), ("Mitarbeiter", "Einarbeiten", ["Kennt dich und dein Ziel", "Übernimmt ganze Aufgaben", "Wird mit Feedback besser"]), "Der Unterschied: Ein Werkzeug fängt jedes Mal bei null an. Ein Mitarbeiter kennt dein Ziel, übernimmt ganze Aufgaben und wird mit Feedback besser."),
    ST("So arbeitest du sie ein", ["Rolle geben", "Kontext erklären", "Aufgabe übertragen", "Feedback geben", "Mehr zutrauen"], "Du arbeitest sie ein wie einen Menschen: Rolle geben, Kontext erklären, Aufgabe übertragen, Feedback geben – und nach und nach mehr zutrauen."),
    SP("Du bleibst der *Chef.*", "KONTROLLE", "Eins bleibt: Du bist der Chef. Wichtige Ergebnisse prüfst du selbst, und du legst fest, was die KI darf."),
   ],
   "text": "Wer KI wie einen neuen Mitarbeiter einarbeitet, bekommt andere Ergebnisse als jemand, der nur Fragen stellt. Rolle, Kontext, Aufgabe, Feedback – und du behältst die Kontrolle.",
   "punkte": ["<b>Rolle</b>: Sag der KI, als was sie für dich arbeitet (Texterin, Berater, Entwickler)", "<b>Kontext</b>: dein Unternehmen, deine Ziele, deine Arbeitsweise", "<b>Aufgabe</b>: das gewünschte Ergebnis, nicht jeder einzelne Klick", "<b>Feedback</b>: korrigieren statt neu anfangen", "<b>Kontrolle</b>: wichtige Ergebnisse prüfst du, Grenzen legst du fest"],
   "prompt": "Du arbeitest ab jetzt als [Rolle] für mich. Bevor du loslegst: Stell mir die Fragen, die ein neuer Mitarbeiter am ersten Tag stellen würde, damit du mich, mein Angebot und meine Ziele verstehst.",
   "aufgabe": "Gib deiner KI eine Rolle und lass sie dir die Fragen eines neuen Mitarbeiters stellen."},
  {"titel": "Context is King",
   "scenes": [
    T("Lektion 02", "Context is *King.*", "Der wichtigste Hebel für gute Ergebnisse ist nicht der perfekte Prompt. Es ist der Kontext.", size="m"),
    VS("Gleiche Aufgabe, anderes Ergebnis", ("Ohne Kontext", "Allgemein", ["„Schreib einen Post über Yoga“", "Klingt wie jeder andere", "Du schreibst alles um"]), ("Mit Kontext", "Passt zu dir", ["Wer du bist, für wen du arbeitest", "Ein Beispiel, das dir gefällt", "Klingt nach dir"]), "Ohne Kontext rät die KI – und liefert, was für alle passt. Mit Kontext weiß sie, wer du bist, für wen der Text ist und wie er klingen soll."),
    C("Das gehört in deinen Kontext", [("01", "Du", "Wer du bist, was du anbietest"), ("02", "Zielgruppe", "Für wen und welches Problem"), ("03", "Beispiele", "Texte und Seiten, die dir gefallen"), ("04", "Unterlagen", "Dokumente, Notizen, Hintergründe")], "Vier Dinge gehören hinein: du und dein Angebot, deine Zielgruppe, Beispiele, die dir gefallen – und Unterlagen mit Hintergrund."),
    SP("Einmal aufschreiben. *Immer* nutzen.", "DAUERHAFT", "Und das Beste: Diesen Kontext schreibst du einmal auf und nutzt ihn immer wieder. Wie das geht, zeigen die Lektionen zu Projekten und zur CLAUDE.md."),
   ],
   "text": "KI ohne Kontext liefert Durchschnitt. Je besser sie dich, deine Zielgruppe und deine Beispiele kennt, desto weniger musst du nacharbeiten.",
   "punkte": ["Ohne Kontext rät die KI – das Ergebnis passt „für alle“", "<b>Wer du bist</b>: Angebot, Werte, Tonfall", "<b>Für wen</b>: Zielgruppe und ihr Problem", "<b>Beispiele</b>: ein Text, der dir gefällt, sagt mehr als zehn Adjektive", "Dauerhaft ablegen: siehe Lektion 09 (Projekte) und 10 (CLAUDE.md)"],
   "prompt": "Ich gebe dir jetzt Kontext zu mir. Fass ihn danach in einem „Über mich“-Dokument zusammen, das ich in jedem neuen Chat verwenden kann: Wer ich bin, was ich anbiete, für wen, mein Ton, was ich nicht will. Hier meine Infos: [frei erzählen oder einfügen]",
   "aufgabe": "Lass dir ein „Über mich“-Dokument schreiben und speichere es ab."},
  {"titel": "Weniger prompten, mehr sprechen",
   "scenes": [
    T("Lektion 03", "Sprich. *Tipp nicht.*", "Du musst keine komplizierten Prompts schreiben. Sprich deine Gedanken einfach ein – so wie du es einem Kollegen erzählen würdest.", size="m"),
    L("Warum Sprechen besser funktioniert", ["Du sagst in einer Minute mehr, als du in fünf tippst", "Du erzählst Hintergründe, die du nie tippen würdest", "Unsortiert ist okay – die KI sortiert", "Rückfragen klären den Rest"], "Beim Sprechen gibst du in einer Minute mehr Kontext als beim Tippen in fünf. Es darf unsortiert sein – die KI ordnet deine Gedanken."),
    P("So startest du", "Ich erzähle dir gleich frei von meiner Idee.\nHör erst zu. Dann ordne meine Gedanken:\nZiel, offene Fragen, nächste Schritte.\nFrag nach, wenn etwas unklar ist.", "Sag vorher, was mit deinen Gedanken passieren soll: ordnen, offene Fragen sammeln, nächste Schritte vorschlagen.", note=("Mikrofon", "In der App oder die Diktierfunktion deines Handys.")),
    VS("Wann was?", ("Sprechen", "Viel Kontext", ["Ideen und Briefings", "Feedback geben", "Unterwegs"]), ("Schreiben", "Genau sein", ["Namen, Zahlen, Links", "Feste Regeln", "Text zum Kopieren"]), "Sprechen ist stark für Ideen, Briefings und Feedback. Schreiben, wenn es genau sein muss: Namen, Zahlen, feste Regeln."),
   ],
   "text": "Voice Prompting heißt: frei einsprechen statt Prompts bauen. Du lieferst mehr Kontext in weniger Zeit, und die KI macht aus ungefilterten Gedanken eine Struktur.",
   "punkte": ["Mikrofon-Symbol in der KI-App oder Diktierfunktion deines Handys nutzen", "Erst sagen, was die KI mit dem Gesagten tun soll", "Unsortiert reden ist erlaubt – ordnen ist ihre Aufgabe", "Im Dialog bleiben: Rückfragen beantworten statt neu anfangen", "Schreiben, wenn es exakt sein muss (Namen, Zahlen, Regeln)"],
   "prompt": "Ich erzähle dir gleich frei von meiner Idee. Hör erst zu. Dann ordne meine Gedanken in: Ziel, wichtigste Punkte, offene Fragen, nächste drei Schritte. Stell mir Rückfragen, wenn etwas unklar ist.",
   "aufgabe": "Sprich eine Idee ein bis zwei Minuten frei ein und lass sie von der KI ordnen."},
  {"titel": "Briefing, Delegieren, Feedback",
   "scenes": [
    C("Drei Grundprinzipien", [("01", "Briefing statt Prompt", "Erklär das Ziel wie einem neuen Mitarbeiter"), ("02", "Delegieren statt dirigieren", "Ergebnis vorgeben, Weg offen lassen"), ("03", "Zusammenarbeit statt Einmal-Anfrage", "Feedback geben, Wissen teilen")], "Drei Grundprinzipien: Briefing statt Prompt. Delegieren statt dirigieren. Und Zusammenarbeit statt Einmal-Anfrage."),
    L("Ein gutes Briefing", ["Ziel: Was soll am Ende da sein?", "Kontext: Für wen, wozu, was gibt es schon?", "Rahmen: Länge, Format, Ton, Tabus", "Fertig heißt: Woran erkennst du ein gutes Ergebnis?"], "Ein gutes Briefing hat vier Teile: das Ziel, den Kontext, den Rahmen – und woran du ein gutes Ergebnis erkennst."),
    VS("Dirigieren oder delegieren?", ("Dirigieren", "Jeder Schritt", ["„Schreib Satz eins so …“", "Du denkst alles vor", "KI tippt nur ab"]), ("Delegieren", "Das Ergebnis", ["„Ich brauche ein Angebot, das …“", "KI schlägt den Weg vor", "Du prüfst und gibst frei"]), "Beim Dirigieren denkst du jeden Schritt vor. Beim Delegieren gibst du das Ergebnis vor – die KI schlägt den Weg vor, du prüfst."),
    CH("Was du sofort *abgeben* kannst", ["E-Mails", "Angebote", "Posts", "Zusammenfassen", "Ideen", "Übersetzen", "Protokolle", "Listen & Pläne", "Erklären lassen", "Gegenlesen"], "Damit kannst du sofort anfangen: Mails, Angebote, Posts, Zusammenfassungen, Protokolle, Pläne – zehn Aufgaben, die du ab heute abgibst."),
   ],
   "text": "Gute Zusammenarbeit mit KI sieht aus wie gute Führung: klares Briefing, Verantwortung für das Ergebnis abgeben, ehrliches Feedback – und Grenzen, die du festlegst.",
   "punkte": ["<b>Briefing</b>: Ziel, Kontext, Rahmen, „fertig heißt …“", "<b>Delegieren</b>: Ergebnis beschreiben, die KI einen Weg vorschlagen lassen", "<b>Feedback</b>: konkret sagen, was gut ist und was anders soll – nicht neu anfangen", "<b>Grenzen</b>: was sie nicht tun soll (z. B. nichts erfinden, nichts versenden)", "Bewährtes Feedback wird später zur festen Regel (Lektion 11)"],
   "prompt": "Ich brauche [Ergebnis]. Ziel: [wozu]. Für: [Zielgruppe]. Rahmen: [Länge, Format, Ton]. Fertig ist es, wenn [Kriterium]. Schlag mir erst kurz deinen Weg vor, dann leg los. Erfinde nichts – frag nach, wenn dir etwas fehlt.",
   "aufgabe": "Delegiere heute eine echte Aufgabe mit diesem Briefing und gib zweimal Feedback."},
  # ───────── 2 · AI Fundamentals ─────────
  {"bereich": "AI Fundamentals · Die Technik verstehen", "titel": "Wie funktioniert KI?",
   "scenes": [
    T("Lektion 05", "Sie rechnet das *nächste Wort.*", "Ein Sprachmodell – englisch Large Language Model – hat sehr viel Text gelesen. Daraus hat es gelernt, welches Wort wahrscheinlich als nächstes passt.", size="m"),
    ST("So entsteht eine Antwort", ["Deine Eingabe", "Muster erkennen", "Wort für Wort", "Antwort"], "Du gibst etwas ein. Das Modell erkennt Muster und schreibt die Antwort Wort für Wort – immer das, was am besten passt."),
    VS("Was daraus folgt", ("Stark", "Sprache", ["Schreiben, erklären, ordnen", "Ideen und Entwürfe", "Code und Struktur"]), ("Vorsicht", "Wissen", ["Schlägt nicht automatisch nach", "Kann überzeugend falsch liegen", "Kennt dich nicht von allein"]), "Deshalb ist KI stark in Sprache, Ideen und Struktur. Aber: Sie schlägt nicht automatisch nach. Sie kann etwas erfinden, das überzeugend klingt."),
    SP("Klingt sicher heißt nicht *richtig.*", "MERKEN", "Merk dir: Klingt sicher heißt nicht richtig. Wie du Ergebnisse prüfst, zeigt Lektion 19."),
   ],
   "text": "Du musst die Technik nicht im Detail kennen. Ein Bild reicht: Ein Sprachmodell sagt das wahrscheinlichste nächste Wort voraus. Das erklärt seine Stärken – und warum es manchmal Dinge erfindet.",
   "punkte": ["<b>KI</b>: Oberbegriff für Systeme, die Aufgaben lösen, für die man sonst Denken braucht", "<b>LLM</b> (Large Language Model): Sprachmodell, trainiert mit sehr viel Text", "Antwort entsteht Wort für Wort nach Wahrscheinlichkeit", "<b>Halluzination</b>: eine erfundene, aber plausibel klingende Aussage", "Mehr dazu: Lektion 19 (Qualitätskontrolle)"],
   "aufgabe": "Frag deine KI nach etwas, das du sicher weißt, und prüf die Antwort auf Fehler."},
  {"titel": "Die verschiedenen KI-Modelle",
   "scenes": [
    C("Drei bekannte Assistenten", [("01", "Claude", "Texte, Websites, Apps, lange Aufgaben"), ("02", "ChatGPT", "Alltagsfragen, Bilder, großer Funktionsumfang"), ("03", "Gemini", "Wenn du viel mit Google arbeitest")], "Es gibt viele Assistenten. Die drei bekanntesten: Claude, ChatGPT und Gemini. Alle drei können den Alltag."),
    VS("Modell ist nicht gleich Modell", ("Schnell", "Für Alltägliches", ["Kurze Fragen", "Einfache Texte", "Antwortet sofort"]), ("Stark", "Für Anspruchsvolles", ["Lange, schwere Aufgaben", "Code und Konzepte", "Braucht etwas länger"]), "Jeder Anbieter hat schnelle Modelle für Alltägliches und starke Modelle für schwere Aufgaben. Für Wichtiges nimmst du das starke."),
    T("Lektion 06", "Nimm *eins.* Lern es richtig.", "Wichtiger als das perfekte Tool: Nimm eins und lern es richtig, statt fünf nur halb zu kennen.", size="m"),
    L("So entscheidest du", ["Wofür hast du schon ein Konto?", "Eine Woche lang nur dieses Tool", "Erst wechseln, wenn dir wirklich etwas fehlt"], "Fang mit dem an, wofür du schon ein Konto hast. Nutze es eine Woche. Wechseln kannst du später immer noch."),
   ],
   "text": "Du brauchst nicht jedes neue Tool. Ein Assistent, den du gut kennst und der dich kennt, bringt mehr als fünf, die du nur ausprobiert hast. Die Modelle ändern sich schnell – das Prinzip bleibt.",
   "punkte": ["<b>Claude</b>: Maiks Hauptwerkzeug für Texte, Websites, Apps und Automatisierungen", "<b>ChatGPT</b>: breiter Alltags-Assistent, stark bei Bildern", "<b>Gemini</b>: praktisch, wenn du tief in Google-Diensten steckst", "Schnelles Modell für Alltägliches, starkes Modell für Wichtiges", "Entscheidend ist, dass die KI dich und deine Ziele kennt – nicht der Markenname"],
   "links": [["Claude", "https://claude.ai", "Assistent von Anthropic"], ["ChatGPT", "https://chatgpt.com", "Assistent von OpenAI"], ["Gemini", "https://gemini.google.com", "Assistent von Google"]],
   "aufgabe": "Entscheide dich für einen Assistenten und finde heraus, wo du dort das Modell wechselst."},
  {"titel": "Prompting & Kommunikation",
   "scenes": [
    C("Eine gute Anweisung hat vier Teile", [("01", "Rolle", "Wer bist du, worum geht's?"), ("02", "Ergebnis", "Was soll rauskommen? Länge, Format"), ("03", "Für wen", "Zielgruppe und Ton"), ("04", "Tabu", "Was auf keinen Fall?")], "Wenn du doch schreibst: Eine gute Anweisung hat vier Teile. Deine Rolle, das Ergebnis, für wen es ist – und was tabu ist."),
    P("So klingt das", "Ich bin Physiotherapeutin mit eigener Praxis.\nSchreib eine freundliche Absage-Mail für einen\nTermin, max. 5 Sätze, per Du.\nKeine Floskeln, biete zwei Ersatztermine an.", "Zum Beispiel: Wer du bist, was du brauchst, wie lang, in welchem Ton – und was du nicht willst.", note=("Mit Beispiel", "Füg einen Text an, der dir gefällt.")),
    VS("Zwei Arten von Aufträgen", ("Einfacher Prompt", "Schnell", ["Ein Satz, eine Frage", "Für Kleinigkeiten", "Ergebnis: brauchbar"]), ("Strukturierter Auftrag", "Gründlich", ["Rolle, Ergebnis, Rahmen", "Mit Beispiel", "Ergebnis: passt beim ersten Mal"]), "Für Kleinigkeiten reicht ein Satz. Für alles Wichtige lohnt sich ein strukturierter Auftrag mit Beispiel."),
    SP("Nicht neu anfangen. *Nachschärfen.*", "DER TRICK", "Und dann: nicht neu anfangen, sondern nachschärfen. Kürzer. Lockerer. Drei Varianten. So wird jedes Ergebnis gut."),
   ],
   "text": "Die meisten schlechten Antworten liegen am Auftrag, nicht an der KI. Vier Angaben und ein Beispiel reichen – danach schärfst du im Gespräch nach.",
   "prompt": "Ich bin [Beruf/Rolle]. Schreib mir [Ergebnis] für [Zielgruppe], [Länge], im Ton [locker/sachlich]. Vermeide [Tabu]. Hier ein Beispiel, das mir gefällt: [Beispiel]. Gib mir drei Varianten.",
   "punkte": ["<b>Rolle</b>: wer du bist und worum es geht", "<b>Ergebnis</b>: Format, Länge", "<b>Für wen</b>: Zielgruppe und Ton", "<b>Tabu</b>: was nicht vorkommen soll", "<b>Beispiel</b>: zeig, was dir gefällt", "Danach nachschärfen statt neu anfangen"],
   "aufgabe": "Kopier den Prompt, füll die Klammern für eine echte Aufgabe aus und schärfe das Ergebnis zweimal nach."},
  # ───────── 3 · AI Workspace ─────────
  {"bereich": "AI Workspace · Deine Arbeitsumgebung", "titel": "Claude Code oder Codex einrichten",
   "scenes": [
    T("Lektion 08", "Ein Agent auf *deinem* Computer.", "Bevor du mit Agenten arbeitest, brauchst du das richtige Programm. Und zwar nicht im Browser, sondern als Desktop-App auf deinem Computer.", size="m"),
    C("Drei Formen", [("01", "Web", "Chat im Browser – sieht nichts auf deinem PC"), ("02", "Desktop-App", "Agent arbeitet in deinem Ordner"), ("03", "Terminal", "Dasselbe für Fortgeschrittene")], "Es gibt drei Formen: Web, Desktop-App und Terminal. Der Chat im Browser beantwortet Fragen. Die Desktop-App arbeitet direkt mit deinen Dateien."),
    ST("Claude Code in vier Klicks", ["Herunterladen", "Anmelden", "Oben „Code“", "Ordner wählen"], "Für Claude Code: von claude.com laden, anmelden, oben auf Code klicken und einen Ordner auswählen."),
    SH("Bereit zum *Loslegen.*", "../../flow-dna/kurse/ki-basics/bilder/claude-code-ordner.jpg", 27, 47, "So sieht Claude Code aus: Oben schreibst du deine Aufgabe, darunter wählst du, woran Claude arbeitet – deinen Ordner.", items=["Aufgabe eingeben", "Ordner wählen"], tag="Ordner", src="Anthropic", bar="Claude Code"),
    SH("Jeder Schritt *sichtbar.*", "../../flow-dna/kurse/ki-basics/bilder/claude-code-desktop.jpg", 20, 86, "Während Claude arbeitet, siehst du jeden Schritt: was es liest und was es schreibt. Unten links stellst du den Modus ein.", items=["Claude liest Dateien", "Claude schreibt Dateien", "Unten links: der Modus"], tag="Modus", src="Anthropic", bar="Claude Code", zoom=1.6),
    SH("Codex: *New chat.*", "../../flow-dna/kurse/ki-basics/bilder/codex-seitenleiste.jpg", 40, 16, "Bei Codex öffnest du die ChatGPT-App, wechselst oben auf Codex und startest mit New chat.", items=["ChatGPT-App öffnen", "Oben „Codex“", "New chat"], tag="New chat", src="OpenAI", bar="Codex", ar=1.225, zoom=1.6),
    SH("Ordner auf, *loslegen.*", "../../flow-dna/kurse/ki-basics/bilder/codex-app.jpg", 42, 67, "Dann öffnest du deinen Ordner und schreibst deine Aufgabe ins Eingabefeld – genau wie bei Claude.", items=["Ordner öffnen", "Aufgabe eingeben"], tag="Aufgabe", src="OpenAI", bar="Codex", zoom=1.5),
    L("Zwei Einstellungen", ["Modell: Opus 5.5 auf Medium für fast alles", "Haiku für Schnelles, Fable für sehr Großes", "Modus: Auto – fragt nur bei Riskantem", "Nie: Bypass permissions"], "Dann zwei Einstellungen: Als Modell Opus auf Medium, als Modus Auto. Den Modus, der gar nicht mehr fragt, lässt du aus."),
   ],
   "frei": True,
   "text": "Claude Code und Codex sind Agenten: Sie arbeiten auf deinem Computer, in einem Ordner, den du auswählst. Darum nimmst du die Desktop-App statt des Browser-Chats. Du brauchst nur eine der beiden: Hast du ein bezahltes Claude-Abo, nimm Claude Code. Zahlst du für ChatGPT, nimm Codex. Dauer: etwa 15 Minuten.",
   "abschnitte": [
    ["Chat ist nicht gleich Agent", "<p>Claude und ChatGPT gibt es in drei Formen: <b>Web</b> (im Browser, sieht nichts auf deinem Computer), <b>Desktop-App</b> (der Agent arbeitet direkt mit deinen Dateien) und <b>Terminal</b> (dasselbe als Befehl, für Fortgeschrittene). Ein Chat beantwortet Fragen. Ein Agent bekommt eine Aufgabe und erledigt sie: Er legt Dateien an und baut Websites und Apps.</p>"],
    ["Variante A · Claude Code", "<p>Voraussetzung: ein bezahltes Claude-Abo (Pro oder höher).</p><ol><li><b>Herunterladen:</b> <a href=\"https://claude.com/download\" target=\"_blank\" rel=\"noopener\">claude.com/download</a> erkennt Mac oder Windows. Mac: Claude in „Programme“ ziehen. Windows: Installer starten.</li><li><b>Anmelden</b> mit deinem Claude-Konto. Du landest zuerst im Chat.</li><li><b>Oben auf „Code“ klicken.</b> Erst dort arbeitet Claude als Agent auf deinem Computer.</li><li><b>Ordner wählen:</b> Leg auf dem Schreibtisch einen leeren Ordner <code>workshop</code> an und wähl ihn unter dem Eingabefeld aus. Claude arbeitet nur darin.</li></ol><figure><img src=\"kurse/ki-basics/bilder/claude-code-desktop.jpg\" alt=\"Claude Code in der Desktop-App: Aufgabe eingeben, Claude liest und schreibt Dateien. Unten links der Modus.\" loading=\"lazy\"><figcaption>Claude Code in der Desktop-App: Aufgabe eingeben, Claude liest und schreibt Dateien. Unten links der Modus. <span>Bild: Anthropic</span></figcaption></figure><figure><img src=\"kurse/ki-basics/bilder/claude-code-ordner.jpg\" alt=\"Bereit zum Loslegen: oben das Eingabefeld, darunter wählst du, woran Claude arbeitet.\" loading=\"lazy\"><figcaption>Bereit zum Loslegen: Eingabefeld und darunter der Projektordner. <span>Bild: Anthropic</span></figcaption></figure><p>Windows: Meldet die App „Git is required“, installiere <b>Git for Windows</b> (einfach durchklicken) und starte Claude neu.</p>"],
    ["Variante B · Codex", "<p>Voraussetzung: ein ChatGPT-Konto, sicher mit bezahltem Plus-Abo.</p><ol><li><b>Herunterladen:</b> Codex steckt in der ChatGPT-Desktop-App: <a href=\"https://chatgpt.com/download/\" target=\"_blank\" rel=\"noopener\">chatgpt.com/download</a>.</li><li><b>Anmelden</b> mit deinem ChatGPT-Konto.</li><li><b>Auf „Codex“ wechseln</b> und mit <b>New chat</b> starten. Der Schalter Chat/Work über dem Eingabefeld gehört zu ChatGPT, nicht zu Codex.</li><li><b>Ordner öffnen:</b> leeren Ordner <code>workshop</code> anlegen und in Codex öffnen.</li></ol><figure><img src=\"kurse/ki-basics/bilder/codex-app.jpg\" alt=\"Die Codex-App: links „New chat“ und deine Projekte, unten das Eingabefeld.\" loading=\"lazy\"><figcaption>Die Codex-App: links „New chat“ und deine Projekte, unten das Eingabefeld. <span>Bild: OpenAI</span></figcaption></figure><figure><img src=\"kurse/ki-basics/bilder/codex-seitenleiste.jpg\" alt=\"Oben „Codex“ wählen, dann „New chat“.\" loading=\"lazy\"><figcaption>Oben „Codex“ wählen, dann „New chat“. <span>Bild: OpenAI</span></figcaption></figure>"],
    ["Modell und Berechtigung", "<p><b>Modell</b> (Stand November 2026): <b>Opus 5.5 auf Medium</b> für fast alles, <b>Haiku 5.5</b> für schnelle kleine Aufgaben, <b>Fable 5.2</b> für sehr große Projekte. In Codex nimmst du das empfohlene Standardmodell.</p><p><b>Berechtigung</b> (Leiste unter dem Eingabefeld): <b>Auto</b> – arbeitet flüssig und fragt nur bei Riskantem. Gibt es Auto nicht, nimm <b>Accept edits</b>. <b>Manual</b> fragt bei jedem Schritt, <b>Plan</b> plant nur. <b>Bypass permissions nie verwenden.</b> In Codex lässt du die Voreinstellung, wie sie ist.</p>"],
    ["Der Test", "<p>Schreib mit ausgewähltem Ordner <code>workshop</code> den Prompt unten in Claude Code oder Codex. Liegt danach <code>hallo.html</code> in deinem Ordner, bist du startklar.</p><ul><li>☐ Desktop-App installiert</li><li>☐ angemeldet, bezahltes Abo aktiv</li><li>☐ „Code“ bzw. „Codex“ geöffnet</li><li>☐ Ordner <code>workshop</code> ausgewählt</li><li>☐ Testdatei angelegt</li></ul><p>Hängst du irgendwo? Schreib mit Screenshot in die Tech-Support-Gruppe.</p>"],
    ["Optional · Terminal für Fortgeschrittene", "<p>Für den Workshop reicht die Desktop-App. Befehle aus den offiziellen Anleitungen:</p><p><b>Claude Code</b> – Mac/Linux: <code>curl -fsSL https://claude.ai/install.sh | bash</code><br>Windows (PowerShell): <code>irm https://claude.ai/install.ps1 | iex</code><br>Danach im Projektordner <code>claude</code> eingeben.</p><p><b>Codex</b> – Mac/Linux: <code>curl -fsSL https://chatgpt.com/codex/install.sh | sh</code><br>Windows: <code>powershell -ExecutionPolicy ByPass -c \"irm https://chatgpt.com/codex/install.ps1 | iex\"</code><br>Danach <code>codex</code> eingeben und „Sign in with ChatGPT“ wählen.</p><figure><img src=\"kurse/ki-basics/bilder/claude-code-terminal.jpg\" alt=\"Claude Code im Terminal.\" loading=\"lazy\"><figcaption>Claude Code im Terminal. <span>Bild: Anthropic</span></figcaption></figure>"],
   ],
   "prompt": "Leg in diesem Ordner eine Datei hallo.html an: eine kleine Seite mit meinem Namen und dem heutigen Datum.",
   "punkte": ["<b>Claude Code</b>: claude.com/download → anmelden → oben auf <b>Code</b> → Ordner wählen", "<b>Codex</b>: ChatGPT-Desktop-App → <b>Codex</b> → New chat → Ordner öffnen", "<b>Modell</b>: Opus 5.5 auf Medium als Standard", "<b>Modus</b>: Auto (sonst Accept edits) – nie Bypass permissions"],
   "links": [["Claude herunterladen", "https://claude.com/download", "Desktop-App von Anthropic"], ["ChatGPT herunterladen", "https://chatgpt.com/download/", "Desktop-App mit Codex"]],
   "aufgabe": "Installiere Claude Code oder Codex, wähl einen Ordner „workshop“ und lass eine Datei hallo.html anlegen."},
  {"titel": "Projekte einrichten",
   "scenes": [
    T("Lektion 09", "Ein *Büro* für jede Aufgabe.", "Ein Projekt ist wie ein eigenes Büro für ein Thema: Dort liegen deine Unterlagen und deine Anweisungen – und jeder neue Chat kennt sie schon.", size="m"),
    VS("Chat oder Projekt?", ("Einzelner Chat", "Vergisst", ["Jedes Mal neu erklären", "Unterlagen neu hochladen", "Alles durcheinander"]), ("Projekt", "Behält", ["Anweisungen gelten immer", "Wissen liegt bereit", "Ein Thema, ein Ort"]), "Im einzelnen Chat erklärst du alles neu. Im Projekt gelten deine Anweisungen immer, und dein Wissen liegt bereit."),
    TR("So kannst du aufteilen", "Meine Projekte\n  Marketing      ← Posts, Newsletter\n  Angebote       ← Vorlagen, Preise\n  Website        ← Texte, Bilder\n  Buchhaltung    ← Belege sortieren", "Teil deine Arbeit in Bereiche: zum Beispiel Marketing, Angebote, Website. Jeder Bereich bekommt sein eigenes Projekt.", note=("Auch woanders", "ChatGPT und Gemini haben Ähnliches.")),
    L("In jedes Projekt gehört", ["Eine kurze Anweisung: Wer bin ich, was passiert hier?", "Die wichtigsten Unterlagen", "Ein Beispiel für ein gutes Ergebnis"], "In jedes Projekt gehören drei Dinge: eine kurze Anweisung, die wichtigsten Unterlagen – und ein Beispiel für ein gutes Ergebnis."),
   ],
   "text": "Projekte machen aus einzelnen Chats eine Arbeitsumgebung. Die KI kennt dort deine Anweisungen und Unterlagen dauerhaft – du erklärst nichts mehr doppelt.",
   "punkte": ["In Claude: links „Projekte“ → neues Projekt anlegen", "Projektanweisung: wer du bist, worum es hier geht, wie Ergebnisse aussehen sollen", "Unterlagen ins Projektwissen legen (siehe Lektion 12)", "Ein Projekt pro Aufgabenbereich statt eines für alles", "Das Prinzip gibt es auch bei anderen Assistenten"],
   "links": [["Claude Projekte", "https://claude.ai/projects", "Hier legst du Projekte an"]],
   "aufgabe": "Leg ein Projekt für deinen wichtigsten Arbeitsbereich an und füg dein „Über mich“-Dokument ein."},
  {"titel": "CLAUDE.md – dauerhafter Kontext",
   "scenes": [
    T("Lektion 10", "Das *Handbuch* für deine KI.", "Die CLAUDE.md ist eine einfache Textdatei: das Handbuch für deine KI. Claude Code liest sie bei jedem Start – ohne dass du etwas sagen musst.", size="m"),
    TR("Das steht drin", "# CLAUDE.md\n## Wer ich bin\nCoach für Gründerinnen, Bielefeld.\n## Wie ich klinge\nPer Du, kurz, ohne Floskeln.\n## Regeln\n- Nichts erfinden, nachfragen\n- Keine Kundendaten speichern", "Darin steht, wer du bist, wie du klingst und welche Regeln gelten. Kurz und klar.", bar="CLAUDE.md", note=("Kurz halten", "Eine Seite reicht für den Anfang.")),
    P("So entsteht sie", "Lies mein „Über mich“-Dokument und\nschreib daraus eine CLAUDE.md:\nwer ich bin, mein Ton, meine Regeln.\nFrag nach, was dir noch fehlt.", "Du schreibst sie nicht selbst. Du lässt sie aus deinem Über-mich-Dokument schreiben und ergänzt, was fehlt.", note=("Ohne Claude Code", "Derselbe Text passt in die Projektanweisung.")),
    SP("Einmal erklären. *Nie wieder.*", "DER HEBEL", "Der Hebel: Was in der CLAUDE.md steht, musst du nie wieder erklären. Jede Korrektur, die sich wiederholt, gehört dort hinein."),
   ],
   "text": "Die CLAUDE.md ist dein dauerhafter Kontext als Datei: Wer du bist, wie du arbeitest, was gilt. Claude Code liest sie automatisch. Derselbe Inhalt funktioniert als Projektanweisung in der App.",
   "punkte": ["Liegt im Hauptordner deines Projekts und wird von Claude Code automatisch gelesen", "Inhalt: wer du bist, Zielgruppe, Ton, Regeln, wichtige Ordner", "Kurz halten – lieber eine klare Seite als zehn vage", "Wiederkehrende Korrekturen dort eintragen", "Vertiefung im Kurs 05 „Claude Code“"],
   "prompt": "Lies mein „Über mich“-Dokument und schreib daraus eine CLAUDE.md: Wer ich bin, für wen ich arbeite, mein Ton, meine Regeln. Halte sie auf einer Seite. Frag nach, was dir noch fehlt.",
   "aufgabe": "Lass dir deine erste CLAUDE.md schreiben – oder füg den Text als Projektanweisung ein."},
  {"titel": "Rules – Regeln und Vorgaben",
   "scenes": [
    T("Lektion 11", "Regeln, die *immer* gelten.", "Rules sind feste Vorgaben für deine KI. Sie gelten nicht nur in diesem Chat, sondern jedes Mal.", size="m"),
    L("Typische Regeln", ["Nichts erfinden – lieber nachfragen", "Immer per Du, kurze Sätze", "Preise nur aus meiner Preisliste", "Vor dem Versenden immer fragen"], "Zum Beispiel: Nichts erfinden. Immer per Du. Preise nur aus meiner Preisliste. Und vor dem Versenden immer fragen."),
    VS("Hinweis oder Regel?", ("Im Chat gesagt", "Einmal", ["Gilt nur jetzt", "Morgen vergessen", "Du wiederholst dich"]), ("Als Regel abgelegt", "Dauerhaft", ["In Projektanweisung oder CLAUDE.md", "Gilt in jedem Chat", "Einmal schreiben"]), "Was du nur im Chat sagst, gilt nur jetzt. Was als Regel in der Projektanweisung oder der CLAUDE.md steht, gilt in jedem Chat."),
    SP("Jede Korrektur wird eine *Regel.*", "SO LERNT SIE", "So lernt deine KI dazu: Wenn du etwas zum zweiten Mal korrigierst, mach eine Regel daraus."),
   ],
   "text": "Regeln sind dein Standard: Ton, Qualität, Tabus. Abgelegt in der Projektanweisung oder CLAUDE.md gelten sie dauerhaft – so arbeitet die KI jedes Mal nach deinen Vorgaben.",
   "punkte": ["Regeln kurz und eindeutig formulieren („immer“, „nie“, „nur wenn“)", "Ablegen: Projektanweisung in der App, CLAUDE.md oder der Ordner <code>.claude/rules</code> in Claude Code", "Mit Begründung funktionieren Regeln besser („weil …“)", "Zweimal korrigiert? Dann wird es eine Regel", "Wenige klare Regeln schlagen eine lange Liste"],
   "prompt": "Schau dir unser Gespräch an: Welche Korrekturen habe ich dir gegeben? Formuliere daraus kurze, eindeutige Regeln, die ich in meine Projektanweisung oder CLAUDE.md übernehmen kann.",
   "aufgabe": "Schreib fünf Regeln auf, die deine KI immer einhalten soll, und leg sie dauerhaft ab."},
  {"titel": "Dateien, Wissen und Dokumente",
   "scenes": [
    CH("Das kann deine KI *lesen*", ["PDF", "Word", "Excel", "Bilder", "Screenshots", "Präsentationen", "Text & Notizen", "Tabellen"], "Deine KI liest nicht nur Chat-Text. Sie liest auch PDFs, Word- und Excel-Dateien, Bilder und Screenshots."),
    C("Was du damit machst", [("01", "Zusammenfassen", "30 Seiten in fünf Punkten"), ("02", "Fragen stellen", "„Was steht zu den Kosten drin?“"), ("03", "Vergleichen", "Zwei Angebote nebeneinander"), ("04", "Weiterverarbeiten", "Aus Notizen wird ein Angebot")], "Du lässt zusammenfassen, stellst Fragen an ein Dokument, vergleichst zwei Angebote – oder machst aus Notizen ein fertiges Angebot."),
    TR("Dein Wissen im Projekt", "Projektwissen\n  ueber-mich.md      ← wer du bist\n  angebot-preise.pdf ← Leistungen\n  beispiel-posts.md  ← dein Ton\n  haeufige-fragen.md ← Antworten", "Was du oft brauchst, legst du ins Projektwissen: dein Über-mich, deine Preise, Beispiele für deinen Ton.", note=("Aktuell halten", "Die KI kennt nur den Stand der Datei.")),
    SP("Sie weiß nur, was *drinsteht.*", "GRENZE", "Die Grenze: Die KI kennt nur, was in der Datei steht – und nur den Stand von damals. Veraltete Unterlagen ergeben veraltete Antworten."),
   ],
   "text": "Mit eigenen Dateien wird aus allgemeinem Wissen dein Wissen. Leg ab, was du oft brauchst – und halte es aktuell, denn die KI kennt nur den Stand der Datei.",
   "punkte": ["Dateien direkt in den Chat ziehen oder ins Projektwissen legen", "Gut geeignet: Zusammenfassen, Fragen, Vergleichen, Weiterverarbeiten", "Wichtige Zahlen aus Dokumenten selbst gegenprüfen", "Unterlagen aktuell halten – alte Preisliste, alte Antworten", "Vorher prüfen, ob die Datei sensible Daten enthält (Lektion 20)"],
   "prompt": "Lies das angehängte Dokument. Gib mir: 1. die fünf wichtigsten Punkte, 2. was für mich als [Rolle] daraus folgt, 3. was unklar ist oder fehlt. Zitiere die Stellen, auf die du dich beziehst.",
   "aufgabe": "Lad ein eigenes Dokument hoch und lass es mit dem Prompt auswerten."},
  # ───────── 4 · AI Extensions ─────────
  {"bereich": "AI Extensions · Fähigkeiten erweitern", "titel": "Skills – eigene KI-Fähigkeiten",
   "scenes": [
    T("Lektion 13", "Eine Anleitung, die die KI *behält.*", "Ein Skill ist eine Anleitung für eine bestimmte Aufgabe. Die KI lädt ihn von selbst, wenn die Aufgabe dran ist.", size="m"),
    VS("Prompt oder Skill?", ("Prompt", "Einmal", ["Jedes Mal neu tippen", "Mal gut, mal schlecht", "Wissen geht verloren"]), ("Skill", "Immer", ["Einmal schreiben", "Gleichbleibend gut", "Teilbar und verkaufbar"]), "Der Unterschied zum Prompt: Den tippst du jedes Mal neu. Ein Skill bleibt, liefert gleichbleibend gut – und lässt sich teilen."),
    TR("So sieht ein Skill aus", ".claude/skills/\n  angebot-schreiben/\n    SKILL.md      ← die Anleitung\n    vorlagen/     ← z. B. Angebot.md\n    beispiele/    ← gelungene Ergebnisse", "Ein Skill ist ein Ordner: eine Datei mit der Anleitung, dazu Vorlagen und Beispiele.", note=("Fertige Skills", "Findest du im Flow DNA Store.")),
    ST("So kommst du zu deinem ersten", ["Aufgabe einmal lösen", "„Mach daraus einen Skill“", "In neuem Chat testen", "Regel ergänzen"], "Dein erster Skill entsteht so: Aufgabe einmal mit der KI lösen. Dann sagen: Mach daraus einen Skill. Testen – und verbessern."),
   ],
   "text": "Skills machen wiederkehrende Abläufe reproduzierbar: Was einmal gut funktioniert hat, wird zur Anleitung, die die KI immer wieder nutzt.",
   "punkte": ["Ein Skill = Ordner mit <code>SKILL.md</code> plus Vorlagen und Beispielen", "Die Beschreibung entscheidet, wann die KI ihn lädt", "Fertige Skills installieren oder eigene aus einer gelungenen Session bauen", "Funktioniert in Claude Code, der Claude-App und Codex", "Vertiefung im Kurs 08 „Skills bauen &amp; verkaufen“"],
   "links": [["Installation", "skills/INSTALLATION.md", "So legst du einen Skill ab"], ["Flow DNA Store", "?tab=home", "Fertige Skills zum Ausprobieren"]],
   "aufgabe": "Installiere einen Free-Skill aus dem Store und lass die KI damit eine Aufgabe erledigen."},
  {"titel": "MCPs & Konnektoren",
   "scenes": [
    T("Lektion 14", "Deine KI bekommt *Zugang.*", "Bisher kann deine KI nur lesen, was du ihr gibst. Mit Konnektoren greift sie selbst auf deine Programme zu.", size="m"),
    C("Drei Begriffe, einfach erklärt", [("01", "MCP", "Der Standard: wie KI und Programme reden"), ("02", "MCP-Server", "Die Brücke zu einem Programm"), ("03", "Konnektor", "Fertige Verbindung, per Klick eingerichtet")], "Drei Begriffe: MCP ist der Standard, über den KI und Programme miteinander reden. Ein MCP-Server ist die Brücke zu einem Programm. Ein Konnektor ist eine fertige Verbindung, die du per Klick einrichtest."),
    CH("Womit du dich *verbinden* kannst", ["Google Drive", "Gmail", "Kalender", "Notion", "Datenbanken", "GitHub", "Buchungstools", "Eigene APIs"], "Verbinden kannst du zum Beispiel Google Drive, deine Mails, den Kalender, Notion oder eine Datenbank."),
    L("Berechtigungen im Griff", ["Nur verbinden, was du wirklich brauchst", "Lesen ist harmloser als Schreiben", "Bei Senden und Löschen: immer nachfragen lassen", "Zugänge prüfen und wieder entfernen"], "Wichtig sind die Berechtigungen: Verbinde nur, was du brauchst. Lesen ist harmloser als Schreiben. Und beim Senden und Löschen soll die KI immer fragen."),
   ],
   "text": "MCP (Model Context Protocol) ist ein offener Standard, über den KI auf externe Programme zugreift. Konnektoren sind fertige Verbindungen auf dieser Basis – du richtest sie in den Einstellungen ein und entscheidest, was erlaubt ist.",
   "punkte": ["<b>MCP</b>: der Standard (die „Steckdose“)", "<b>MCP-Server</b>: stellt Daten und Aktionen eines Programms bereit", "<b>Konnektor</b>: fertige Verbindung in der App, meist per Anmeldung eingerichtet", "In Claude: Einstellungen → Konnektoren", "Regel: so wenig Zugriff wie möglich, Schreibrechte nur mit Rückfrage"],
   "aufgabe": "Verbinde einen Dienst (z. B. Google Drive) und lass die KI dort eine Datei finden und zusammenfassen."},
  # ───────── 5 · AI Agents ─────────
  {"bereich": "AI Agents · KI eigenständig arbeiten lassen", "titel": "Agenten und Subagents",
   "scenes": [
    VS("Chatbot oder Agent?", ("Chatbot", "Antwortet", ["Du fragst, er antwortet", "Ein Schritt", "Du machst den Rest"]), ("Agent", "Handelt", ["Bekommt ein Ziel", "Plant mehrere Schritte", "Nutzt Tools, prüft sich selbst"]), "Ein Chatbot antwortet. Ein Agent handelt: Er bekommt ein Ziel, plant die Schritte, nutzt Werkzeuge und prüft sein Ergebnis."),
    ST("So arbeitet ein Agent", ["Ziel", "Plan", "Ausführen", "Prüfen", "Ergebnis"], "Er arbeitet in einer Schleife: Ziel verstehen, planen, ausführen, prüfen – bis das Ergebnis steht."),
    C("Subagents: ein kleines Team", [("01", "Recherche", "Sammelt Informationen"), ("02", "Umsetzung", "Baut oder schreibt"), ("03", "Prüfung", "Kontrolliert ohne Vorwissen")], "Subagents sind Helfer, an die ein Agent Teilaufgaben abgibt: einer recherchiert, einer setzt um, einer prüft. Wie ein kleines Team."),
    T("Lektion 15", "Erst *eine* gute Zusammenarbeit.", "Wann lohnt sich das? Bei Aufgaben mit vielen Schritten. Für den Anfang gilt: erst eine gute Zusammenarbeit, dann ein Team.", size="m"),
   ],
   "text": "Ein Agent ist KI, die ein Ziel selbstständig in Schritten verfolgt und dabei Werkzeuge nutzt. Subagents teilen große Aufgaben auf. Je mehr sie selbst tun, desto wichtiger sind dein Briefing und deine Grenzen.",
   "punkte": ["<b>Chatbot</b>: antwortet – <b>Agent</b>: plant, handelt, prüft", "<b>Subagent</b>: Helfer für eine Teilaufgabe mit eigenem, frischem Kontext", "Sinnvoll bei vielen Schritten, Recherche oder paralleler Arbeit", "Gutes Briefing (Lektion 04) wird hier noch wichtiger", "Praxis im Kurs 05 „Claude Code“ und Kurs 07 „Automatisierung“"],
   "aufgabe": "Notier eine Aufgabe aus deinem Alltag mit mindestens fünf Schritten, die ein Agent übernehmen könnte."},
  {"titel": "Tools & Tool Use",
   "scenes": [
    T("Lektion 16", "Die KI bekommt *Hände.*", "Tools sind die Hände deiner KI. Ohne sie kann sie nur schreiben. Mit ihnen kann sie etwas tun.", size="m"),
    C("Was sie damit kann", [("01", "Websuche", "Aktuelles recherchieren, mit Quellen"), ("02", "Dateien", "Erstellen und bearbeiten"), ("03", "Daten", "Tabellen auswerten, Diagramme"), ("04", "Aktionen", "Über Konnektoren in deinen Programmen")], "Sie sucht im Web, erstellt und bearbeitet Dateien, wertet Tabellen aus – und führt über Konnektoren Aktionen in deinen Programmen aus."),
    VS("Lesen oder handeln?", ("Unkritisch", "Lesen", ["Suchen und nachschlagen", "Zusammenfassen", "Entwürfe erstellen"]), ("Mit Rückfrage", "Handeln", ["Senden und veröffentlichen", "Löschen und überschreiben", "Bezahlen und buchen"]), "Unterscheide: Lesen und Entwerfen ist unkritisch. Bei Senden, Löschen und Bezahlen soll die KI immer erst fragen."),
    SP("Du gibst *frei.*", "BERECHTIGUNG", "Du entscheidest, welche Tools erlaubt sind – und gibst kritische Schritte selbst frei."),
   ],
   "text": "Mit Tools wird aus einem Gesprächspartner ein Umsetzer: recherchieren, Dateien bauen, Daten auswerten, in Programmen handeln. Welche Tools erlaubt sind, legst du fest.",
   "punkte": ["Websuche: für Aktuelles – Quellen anzeigen lassen", "Dateien: Dokumente, Tabellen, Präsentationen, Code", "Datenanalyse: Tabelle hochladen, Fragen stellen", "Aktionen über Konnektoren (Lektion 14)", "Kritisches (Senden, Löschen, Bezahlen) nur mit deiner Freigabe"],
   "prompt": "Recherchiere im Web: [Thema]. Gib mir die fünf wichtigsten Punkte mit Quelle und Datum. Sag ehrlich, wo die Quellen dünn sind oder sich widersprechen.",
   "aufgabe": "Lass deine KI etwas Aktuelles mit Websuche recherchieren und prüf zwei der Quellen."},
  # ───────── 6 · AI Productivity & Safety ─────────
  {"bereich": "AI Productivity & Safety · Effizient und sicher", "titel": "Tokens, Context Window, Kosten",
   "scenes": [
    T("Lektion 17", "Ihr *Arbeitsgedächtnis* ist begrenzt.", "KI rechnet in Tokens – das sind Wortstücke. Und sie hat ein Arbeitsgedächtnis, das Context Window. Das ist groß, aber nicht unendlich.", size="m"),
    ST("Was im Context Window liegt", ["Deine Anweisungen", "Der ganze Chat", "Hochgeladene Dateien", "Ihre Antworten"], "Im Context Window liegt alles zusammen: deine Anweisungen, der ganze Chat, hochgeladene Dateien und ihre eigenen Antworten."),
    VS("Warum sie Dinge vergisst", ("Voller Chat", "Zäh", ["Sehr langer Verlauf", "Frühes geht verloren", "Antworten werden ungenauer"]), ("Frischer Chat", "Klar", ["Neues Thema, neuer Chat", "Kurze Zusammenfassung mitnehmen", "Wichtiges steht im Projekt"]), "Wird der Chat sehr lang, geht Frühes verloren, und die Antworten werden ungenauer. Die Lösung: neues Thema, neuer Chat."),
    L("So sparst du Tokens", ["Neues Thema, neuer Chat", "Nur hochladen, was nötig ist", "Dauerhaftes ins Projekt statt in jeden Chat", "Kleines Modell für kleine Aufgaben"], "So gehst du sparsam damit um: neuer Chat pro Thema, nur Nötiges hochladen, Dauerhaftes ins Projekt – und kleine Aufgaben an das schnelle Modell."),
   ],
   "text": "Tokens sind die Währung der KI, das Context Window ihr Arbeitsgedächtnis. Wer beides versteht, bekommt bessere Antworten und stößt seltener an Limits.",
   "punkte": ["<b>Token</b>: Wortstück – Eingabe und Ausgabe werden in Tokens gezählt", "<b>Context Window</b>: alles, was die KI gerade „im Kopf“ hat", "Im Abo: Nutzungslimits – über die Schnittstelle (API): Abrechnung nach Tokens", "Lange Chats werden ungenauer: zusammenfassen lassen und neu starten", "Dauerhaftes gehört in Projekt, CLAUDE.md oder Skill"],
   "prompt": "Fass unseren bisherigen Chat so zusammen, dass ich in einem neuen Chat nahtlos weitermachen kann: Ziel, Entscheidungen, aktueller Stand, offene Punkte.",
   "aufgabe": "Lass dir einen langen Chat zusammenfassen und mach in einem neuen Chat weiter."},
  {"titel": "Multimodale KI",
   "scenes": [
    CH("Mehr als *Text*", ["Text", "Bild lesen", "Bild erzeugen", "Sprache verstehen", "Stimme erzeugen", "Video", "Dokumente", "Code"], "KI kann längst mehr als Text: Bilder lesen und erzeugen, Sprache verstehen und sprechen, Videos erstellen. Das nennt man multimodal."),
    C("Bilder lesen – im Alltag", [("01", "Screenshot", "„Was bedeutet diese Fehlermeldung?“"), ("02", "Foto", "Whiteboard oder Notizzettel abtippen"), ("03", "Design", "„Bau mir eine Seite in diesem Stil“"), ("04", "Beleg", "Rechnung auslesen und einordnen")], "Am nützlichsten im Alltag: Bilder lesen. Ein Screenshot einer Fehlermeldung, ein Foto vom Whiteboard, ein Design als Vorlage."),
    VS("Nicht jedes Modell kann alles", ("Oft dabei", "Standard", ["Text und Dokumente", "Bilder lesen", "Spracheingabe"]), ("Je nach Tool", "Spezial", ["Bilder erzeugen", "Stimme und Musik", "Video"]), "Nicht jedes Modell kann alles. Text, Bilder lesen und Spracheingabe gehören meist dazu. Für Bilder, Stimme und Video gibt es oft eigene Werkzeuge."),
    SP("KI-Inhalte *kennzeichnen.*", "FAIR BLEIBEN", "Und: Kennzeichne KI-Bilder und KI-Stimmen, wenn sie echt wirken könnten. So wie dieses Video – die Stimme ist eine KI-Stimme."),
   ],
   "text": "Multimodal heißt: Die KI arbeitet mit Text, Bild, Ton und Video. Im Alltag bringt dir vor allem das Lesen von Bildern und Screenshots sofort etwas.",
   "punkte": ["Screenshot statt Beschreibung: Fehler, Formulare, Designs", "Fotos von Notizen und Whiteboards abtippen lassen", "Bild-, Stimm- und Videoerzeugung: oft eigene Tools", "KI-Bilder und KI-Stimmen kennzeichnen, wenn sie echt wirken könnten", "Keine echten Personen ohne deren Einverständnis nachbilden"],
   "aufgabe": "Mach einen Screenshot von etwas, das du nicht verstehst, und lass es dir erklären."},
  {"titel": "Halluzinationen und Qualitätskontrolle",
   "scenes": [
    T("Lektion 19", "Vertrauen ist gut. *Prüfen* ist Pflicht.", "KI erfindet manchmal Dinge – und klingt dabei völlig sicher. Das nennt man Halluzination. Du brauchst eine Routine dagegen.", size="m"),
    L("Hier passiert es am häufigsten", ["Zahlen, Daten, Preise", "Quellen, Zitate, Links", "Namen und Lebensläufe", "Recht, Steuern, Medizin"], "Am häufigsten passiert es bei Zahlen, Quellen und Zitaten, bei Namen – und bei Recht, Steuern und Medizin."),
    ST("Deine Prüf-Routine", ["Quelle zeigen lassen", "Stichprobe prüfen", "„Was ist unsicher?“", "Selbst entscheiden"], "Deine Routine: Quelle zeigen lassen. Eine Stichprobe selbst prüfen. Fragen: Wobei bist du unsicher? Und dann selbst entscheiden."),
    VS("Wer entscheidet?", ("KI darf", "Vorbereiten", ["Entwürfe und Varianten", "Vor- und Nachteile", "Rechercheüberblick"]), ("Du musst", "Entscheiden", ["Was rausgeht", "Verträge, Geld, Gesundheit", "Alles über Menschen"]), "Die KI bereitet vor: Entwürfe, Varianten, Überblick. Du entscheidest – bei allem, was rausgeht, bei Geld, Verträgen und Menschen."),
   ],
   "text": "Halluzinationen lassen sich nicht ganz abstellen, aber gut abfangen: Quellen verlangen, Stichproben prüfen, nach Unsicherheit fragen. Die Verantwortung für das Ergebnis bleibt bei dir.",
   "punkte": ["Warum es passiert: siehe Lektion 05", "Regel hinterlegen: „Nichts erfinden – sag, wenn du etwas nicht weißt“", "Bei Fakten: Websuche einschalten und Quellen prüfen", "Zweiter Blick: Ergebnis in neuem Chat kritisch prüfen lassen", "Rechtliches, Medizinisches, Finanzielles: Fachleute fragen"],
   "prompt": "Prüf deinen letzten Text kritisch: Welche Aussagen sind Fakten, die ich gegenprüfen sollte? Wobei bist du unsicher? Was hast du angenommen, ohne es zu wissen? Liste das ehrlich auf.",
   "aufgabe": "Lass ein KI-Ergebnis mit dem Prompt prüfen und kontrolliere zwei Fakten selbst."},
  {"titel": "Datenschutz und Sicherheit",
   "scenes": [
    L("Das gehört *nicht* in den Chat", ["Passwörter und Zugangsdaten", "Kundendaten mit Namen", "Gesundheits- und Finanzdaten anderer", "Vertrauliches aus deinem Job"], "Wichtig: Passwörter, Kundendaten und Vertrauliches aus deinem Job gehören nicht in einen KI-Chat."),
    VS("So bleibst du sicher", ("Riskant", "Echte Daten", ["Name, Adresse, Diagnose", "Ganze Kundenliste", "Interne Dokumente"]), ("Besser", "Neutral machen", ["Namen durch Platzhalter", "Nur das Nötige einfügen", "Regeln deines Arbeitgebers beachten"]), "Mach Daten neutral: Namen durch Platzhalter ersetzen und nur einfügen, was für die Aufgabe nötig ist."),
    VS("Cloud oder lokal?", ("Cloud-KI", "Beim Anbieter", ["Sehr leistungsfähig", "Daten verlassen dein Gerät", "Einstellungen und Verträge prüfen"]), ("Lokale KI", "Auf deinem Gerät", ["Daten bleiben bei dir", "Meist schwächer", "Braucht starke Hardware"]), "Cloud-KI ist stark, aber deine Daten verlassen dein Gerät. Lokale KI läuft bei dir, ist aber meist schwächer. Für Sensibles: Einstellungen und Verträge prüfen."),
    L("Sicher mit Konnektoren", ["So wenig Zugriff wie nötig", "Schreiben, Senden, Löschen nur mit Rückfrage", "Fremden Dateien und Webseiten nicht blind folgen", "Zugänge regelmäßig aufräumen"], "Bei Konnektoren gilt: so wenig Zugriff wie nötig. Senden und Löschen nur mit Rückfrage. Und: Die KI soll Anweisungen aus fremden Dateien oder Webseiten nicht blind folgen."),
   ],
   "text": "Wer die Grenzen kennt, arbeitet entspannt mit KI: keine sensiblen Daten eingeben, Zugriffe klein halten, kritische Aktionen selbst freigeben. Das ist keine Rechtsberatung – bei Kundendaten im Zweifel fachlich klären.",
   "punkte": ["Keine Passwörter, Zugangsdaten oder echten Kundendaten in den Chat", "Namen und Details durch Platzhalter ersetzen", "In den Einstellungen prüfen, ob deine Chats zum Training genutzt werden", "Regeln deines Arbeitgebers zur KI-Nutzung beachten", "Konnektoren: wenig Rechte, Rückfrage vor Senden/Löschen, regelmäßig aufräumen", "Bei personenbezogenen Daten im Geschäft: Datenschutz fachlich klären"],
   "aufgabe": "Öffne die Datenschutz-Einstellungen deiner KI und schreib drei Dinge auf, die du nie eingibst."},
 ],
 "spick": [["Mitarbeiter-Formel", "Rolle geben\nKontext erklären\nErgebnis übertragen\nFeedback geben\nKontrolle behalten"], ["Briefing", "Ziel: Was soll da sein?\nKontext: Für wen, wozu?\nRahmen: Länge, Ton, Tabus\nFertig heißt: …"], ["Dauerhafter Kontext", "Projekt → Anweisung + Wissen\nCLAUDE.md → Handbuch\nRules → gilt immer\nSkill → Ablauf"], ["Prüf-Routine", "Quelle zeigen lassen\nStichprobe prüfen\n„Was ist unsicher?“\nSelbst entscheiden"], ["Nie eingeben", "Passwörter\nKundendaten mit Namen\nVertrauliches aus dem Job"]],
 "faq": [["Die Antworten sind zu allgemein.", "Dann fehlt Kontext: wer du bist, für wen das Ergebnis ist und ein Beispiel, das dir gefällt (Lektion 02). Danach nachschärfen."], ["Muss ich alle 20 Lektionen der Reihe nach machen?", "Der Bereich „AI Mindset“ (Lektion 01–04) ist die Grundlage. Danach kannst du springen – die Lektionen verweisen aufeinander."], ["Stimmt das, was die KI sagt?", "Nicht immer. Fakten, Zahlen und Quellen prüfst du selbst – besonders bei Recht, Gesundheit und Geld (Lektion 19)."], ["Brauche ich ein bezahltes Abo?", "Zum Lernen reicht meist die kostenlose Version. Ein Abo lohnt sich, wenn du täglich damit arbeitest. Projekte, Konnektoren und starke Modelle sind je nach Anbieter Teil des Abos."], ["Ich nutze nicht Claude. Geht der Kurs trotzdem?", "Ja. Claude ist das Beispiel, die Prinzipien (Kontext, Briefing, Regeln, Prüfen) gelten für jeden Assistenten. CLAUDE.md und Skills sind am stärksten in Claude."], SUPPORT],
 "ende": {"titel": "Du führst jetzt deine KI.", "text": "Du weißt, wie du Kontext gibst, delegierst, deine Arbeitsumgebung aufbaust und Ergebnisse prüfst. Nächster Schritt: Halte fest, wer du bist – im Kurs „Mit KI zur Personal Brand“ wird daraus ein Skill, den jede KI nutzt."},
}

# Fassung 13.11.2026: Szenen, Merksatz und Mini-Check je Lektion kommen aus k01_neu.py (Problem → Bild → Lisa → Merksatz).
from k01_neu import NEU, GLOSSAR, INTRO_LISA
assert len(NEU) == len(KURS["lektionen"])
for _l, _n in zip(KURS["lektionen"], NEU): _l.update(_n)
KURS["intro"]["scenes"].insert(1, INTRO_LISA)
KURS["glossar"] = GLOSSAR
KURS["hinweis"] = "Animierte Videos mit KI-Stimme, das Intro mit Maiks KI-Avatar und seiner Stimme (gekennzeichnet). Lisa und ihre Physio-Praxis sind ein frei erfundenes Beispiel. Jede Lektion endet mit einer Aufgabe."

# Fassung 04.12.2026 (Maik): Aufgaben aus der 5-Tage-Challenge (Tag 1–3) hinter Lektion 08, 10, 13 – Basis + Advanced, Terminal nur als Advanced am Ende.
from aufgaben_challenge import L08_BASIS, L08_ADV, P8, L10_AB, L13_AB
_L = KURS["lektionen"]
_L[7]["abschnitte"] = [a for a in _L[7]["abschnitte"] if a[0] != "Der Test"]
_L[7]["abschnitte"].insert(-1, L08_BASIS)
_L[7]["abschnitte"][-1] = ["Optional · Terminal für Fortgeschrittene", L08_ADV]   # Advanced; Titel bleibt (Sprungmarke #terminal)
_L[7]["prompt"] = P8
_L[7]["aufgabe"] = "Lass deinen Agenten im Ordner „workshop“ deine erste Projektkarte bauen. Advanced, wenn du magst: dasselbe im Terminal."
_L[9]["abschnitte"] = L10_AB
_L[9]["aufgabe"] = "Lass deinen Agenten aus der Projektkarte deine CLAUDE.md schreiben und teste sie in einer neuen Sitzung mit dem Agenten-Ausweis."
_L[12]["abschnitte"] = L13_AB
_L[12]["aufgabe"] = "Bau deinen ersten eigenen Skill für eine Aufgabe, die du oft machst, und teste ihn in einer neuen Sitzung."
