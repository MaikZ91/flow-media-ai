# Aufgaben aus der 5-Tage-Challenge (Tag 1–3) für KI Basics, Lektionen 08, 10, 13 (Maik, 04.12.2026):
# hinter jeder dieser Lektionen eine Basis-Aufgabe (15 Min., Desktop-App) und ganz am Ende Advanced (optional).
# Learning aus der Challenge: Terminal sorgt für viele Fragen -> nur als Advanced, immer zuletzt.
import html
def pm(t): return f'<div class="pm"><code>{html.escape(t)}</code><button type="button" data-kcopy="ab">Kopieren</button></div>'
def ol(*xs): return "<ol>" + "".join(f"<li>{x}</li>" for x in xs) + "</ol>"
def chk(*xs): return "<ul>" + "".join(f"<li>☐ {x}</li>" for x in xs) + "</ul>"
NEUE_SITZUNG = "Neue Sitzung: in Claude „Code“ eine neue Sitzung starten (bzw. in Codex einen neuen Thread) und wieder den Ordner <code>workshop</code> wählen."

P8 = """Baue in diesem Projektordner eine eigenständige HTML-Datei namens projektkarte.html. Gestalte eine Projektkarte mit großer Überschrift, einem Satz zur Zielgruppe und einem gut sichtbaren nächsten Schritt. Nutze CSS direkt in der Datei, einen klaren Farbkontrast und ein Layout, das auch auf dem Handy gut lesbar ist. Verzichte auf externe Abhängigkeiten.

Projektname: [Projektname]
Angebot oder Idee: [Angebot oder Idee]
Zielgruppe: [Zielgruppe]
Ziel: [Ziel]
Nächster Schritt: [nächster Schritt]
Gewünschter Stil: [optional]

Prüfe zum Schluss, ob projektkarte.html im Projektordner liegt, und nenne mir den relativen Pfad."""
P8T = P8.replace("projektkarte.html", "projektkarte-terminal.html").replace("Prüfe zum Schluss, ob", "Prüfe zum Schluss im Terminal, ob") + " Erklär mir kurz, wo in der Datei der Inhalt (HTML) und das Design (CSS) stehen. Lass vorhandene Dateien unverändert."

L08_BASIS = ["Aufgabe · Basis · 15 Min.",
 "<p><b>Deine erste Projektkarte:</b> eine kleine Website zu deiner Idee mit Name, Zielgruppe und nächstem Schritt. Sie ist zugleich dein Test, ob alles läuft.</p>"
 + ol("Ordner <code>workshop</code> in Claude Code oder Codex öffnen.",
      "Prompt kopieren, die eckigen Klammern mit deinen Angaben füllen, abschicken. Fragt der Agent, ob er die Datei anlegen darf: zulassen.",
      "Im Ordner <code>projektkarte.html</code> per Doppelklick im Browser öffnen. Passt etwas nicht, sag es dem Agenten in einem Satz.")
 + pm(P8)
 + chk("Desktop-App installiert und angemeldet", "„Code“ bzw. „Codex“ geöffnet, Ordner <code>workshop</code> gewählt", "<code>projektkarte.html</code> im Browser offen und passt zu deiner Idee")
 + "<p>Hängst du irgendwo? Schreib mit Screenshot in die Tech-Support-Gruppe.</p>"]
L08_ADV = ("<p><b>Advanced · optional, erst wenn Basis läuft.</b> Dasselbe im Terminal: ohne Fenster, direkt im Ordner. Für den Kurs nicht nötig.</p>"
 "<p><b>Claude Code</b> – Mac/Linux: <code>curl -fsSL https://claude.ai/install.sh | bash</code><br>Windows (PowerShell): <code>irm https://claude.ai/install.ps1 | iex</code><br>Danach im Projektordner <code>claude</code> eingeben.</p>"
 "<p><b>Codex</b> – Mac/Linux: <code>curl -fsSL https://chatgpt.com/codex/install.sh | sh</code><br>Windows: <code>powershell -ExecutionPolicy ByPass -c \"irm https://chatgpt.com/codex/install.ps1 | iex\"</code><br>Danach <code>codex</code> eingeben und „Sign in with ChatGPT“ wählen.</p>"
 + ol("Ins Projektordner wechseln: <code>cd \"PFAD/ZU/workshop\"</code> (Pfad durch deinen ersetzen).", "<code>claude</code> oder <code>codex</code> starten, bei Bedarf anmelden.", "Diesen Prompt einfügen, Klammern füllen:")
 + pm(P8T)
 + '<figure><img src="kurse/ki-basics/bilder/claude-code-terminal.jpg" alt="Claude Code im Terminal." loading="lazy"><figcaption>Claude Code im Terminal. <span>Bild: Anthropic</span></figcaption></figure>')

P10A = """Lies die Datei projektkarte.html in diesem Projektordner. Schreib daraus eine Datei namens CLAUDE.md in denselben Ordner (bei Codex: AGENTS.md). Sie ist das Handbuch für jeden Agenten, der hier arbeitet: Er liest sie bei jedem Start zuerst. Halte sie kurz, höchstens eine Seite, in einfachem Markdown:

# Projekt
Name, Idee, Zielgruppe, Ziel und nächster Schritt aus der Projektkarte.

# Über mich
[wer du bist, in ein bis zwei Sätzen]

# So arbeiten wir
Ton: [z. B. per Du, locker, kurze Sätze]

# Regeln
- Immer: [was dein Agent immer tun soll]
- Nie: [was er nie tun soll]
- Nichts erfinden. Fehlt eine Angabe, frag nach.

Zeig mir zum Schluss den Inhalt der Datei. Lass projektkarte.html unverändert."""
P10B = "Lies die Datei CLAUDE.md (bei Codex: AGENTS.md) in diesem Projektordner und nutze nur, was dort steht. Bau daraus eine eigenständige HTML-Datei namens agent-ausweis.html: einen Steckbrief im Ausweis-Look mit der Überschrift „Das weiß mein Agent über mich“. Zeig Projektname, für wen, Ziel, wie du klingen sollst und meine Regeln. Gibt es einen Abschnitt „Gelernt“, zeig ihn auch. CSS direkt in der Datei, gut lesbar auf dem Handy, keine externen Abhängigkeiten. Nenne mir zum Schluss den relativen Pfad."
P10C = """Arbeite in diesem Projektordner mit der Datei CLAUDE.md (bei Codex: AGENTS.md).

1. Ergänze unter „# Regeln“ diese Regel: „Korrigiere ich dich, schlag am Ende der Aufgabe vor, die Korrektur als kurze Regel unter # Gelernt einzutragen. Trag sie erst ein, wenn ich zustimme.“
2. Füge am Ende den Abschnitt „# Gelernt“ hinzu, vorerst leer.

Zeig mir zum Schluss die Datei. Ändere sonst nichts."""
P10D = "Schreib mir einen kurzen Instagram-Post zu meinem Projekt. Speichere deine Antwort zusätzlich unverändert in der Datei vorher.md in diesem Ordner."
P10E = "Schreib mir einen kurzen Instagram-Post zu meinem Projekt. Halte dich an alle Regeln aus CLAUDE.md (bei Codex: AGENTS.md), auch die unter „Gelernt“. Speichere deine Antwort zusätzlich unverändert in der Datei nachher.md in diesem Ordner."
P10F = "Lies vorher.md, nachher.md und den Abschnitt „Gelernt“ in CLAUDE.md (bei Codex: AGENTS.md). Bau daraus eine eigenständige HTML-Datei namens vorher-nachher.html mit der Überschrift „Mein Agent hat gelernt.“: links „Vorher“ mit dem Text aus vorher.md, rechts „Nachher“ mit dem Text aus nachher.md, darunter „Die Regeln, die mein Agent gelernt hat“ als nummerierte Liste. Hebe die Nachher-Seite sichtbar hervor. CSS direkt in der Datei, auf dem Handy untereinander, keine externen Abhängigkeiten. Nenne mir zum Schluss den relativen Pfad."
L10_AB = [
 ["Aufgabe · Basis · 15 Min.",
  "<p><b>Dein Agenten-Ausweis:</b> Erst schreibt dein Agent die CLAUDE.md aus deiner Projektkarte (Lektion 08). Dann beweist eine neue Sitzung, dass er dich kennt.</p>"
  + "<p><b>1 · Handbuch schreiben</b> (Ordner <code>workshop</code> geöffnet, Klammern füllen):</p>" + pm(P10A)
  + f"<p><b>2 · Test in einer neuen Sitzung.</b> {NEUE_SITZUNG}</p>" + pm(P10B)
  + chk("CLAUDE.md bzw. AGENTS.md liegt im Ordner", "In einer neuen Sitzung entstand <code>agent-ausweis.html</code>", "Du erkennst dich im Ausweis wieder")
  + "<p>Ohne Claude Code oder Codex: Derselbe Text passt als Projektanweisung in ein Claude-Projekt (Lektion 09).</p>"],
 ["Advanced · optional · ca. 20 Min.",
  "<p><b>Das Gedächtnis-Experiment.</b> Erst wenn Basis läuft. Du bringst deinem Agenten mit drei Korrekturen bei, wie du es willst, und zeigst mit einem Vorher/Nachher, dass er es in jeder neuen Sitzung noch weiß.</p>"
  + "<p><b>Runde 1 · Gedächtnis einbauen</b></p>" + pm(P10C)
  + f"<p><b>Runde 2 · Vorher-Antwort</b> in einer neuen Sitzung:</p>" + pm(P10D)
  + "<p><b>Runde 3 · Drei Korrekturen</b> in derselben Sitzung, je eine Nachricht, z. B. „Kürzer, höchstens drei Sätze.“ · „Ende immer mit einer Frage.“ · „Keine Emojis, lieber ein konkreter Tipp.“ Schlägt der Agent eine Regel vor: „Ja, eintragen“.</p>"
  + f"<p><b>Runde 4 · Nachher-Antwort</b> wieder in einer neuen Sitzung:</p>" + pm(P10E)
  + "<p><b>Runde 5 · Vorher/Nachher-Karte</b> in derselben Sitzung:</p>" + pm(P10F)
  + "<p>Mehr zu Regeln: Lektion 11.</p>"],
]

P13A = """Bau mit mir einen Skill für diese wiederkehrende Aufgabe: [Aufgabe, z. B. Instagram-Posts schreiben].

Lies zuerst CLAUDE.md (bei Codex: AGENTS.md) in diesem Projektordner, damit der Skill zu meinem Projekt und meinem Ton passt.

Leg dann den Ordner .claude/skills/<kurzer-name>/ an (bei Codex: .agents/skills/<kurzer-name>/; klein, mit Bindestrichen, z. B. post-schreiben) und darin die Datei SKILL.md mit:

1. Ganz oben zwischen zwei Zeilen mit --- die Felder name (der Ordnername) und description: ein bis zwei Sätze, wofür der Skill da ist und wann er genutzt werden soll.
2. # Ablauf: [deine Schritte]
3. # Gutes Ergebnis: [woran du ein gutes Ergebnis erkennst]
4. # Nie: [was nie passieren soll]
5. # Prüfe vor der Ausgabe: eine kurze Checkliste aus den Punkten oben.

Ergänze in CLAUDE.md (bzw. AGENTS.md) unter „# Skills“ eine Zeile mit Skill-Name, wofür er da ist und dem Pfad zur SKILL.md.

Fehlt dir etwas, frag mich zuerst. Zeig mir zum Schluss die SKILL.md und nenne beide relativen Pfade."""
P13B = "Erledige diese Aufgabe für mein Projekt: [dieselbe Aufgabe]. Ein Beispiel reicht.\n\nSag mir danach, ob du dafür einen Skill benutzt hast und welchen. Bau dann eine eigenständige HTML-Datei namens skill-karte.html mit der Überschrift „Mein erster Skill“: Name des Skills, wofür er da ist, wann er greift, seine Schritte und dein Ergebnis von eben als Test. CSS direkt in der Datei, gut lesbar auf dem Handy, keine externen Abhängigkeiten. Nenne mir zum Schluss den relativen Pfad."
P13C = """Arbeite an meinem Skill in .claude/skills/ (bei Codex: .agents/skills/).

1. Leg im Skill-Ordner den Unterordner beispiele/ an und darin zwei Dateien mit diesen Beispielen:
Beispiel 1: [Text einfügen]
Beispiel 2: [Text einfügen]
2. Ergänze in der SKILL.md unter „# Ablauf“ als ersten Schritt: „Lies die Beispiele in beispiele/ und triff ihren Ton und ihre Länge. Kopiere nie Sätze daraus.“

Zeig mir die geänderte SKILL.md. Ändere sonst nichts."""
P13D = """Nutze meinen Skill aus .claude/skills/ (bei Codex: .agents/skills/) für drei Texte zum selben Thema: [Thema einfügen]

1. einen Instagram-Post
2. einen Story-Text, höchstens zwei Zeilen
3. einen Newsletter-Absatz

Halte dich an Ablauf, Beispiele und Prüfliste des Skills. Prüfe jeden Text gegen die Prüfliste und schreib darunter, was passt und was nicht. Speichere alles in skill-test.md in diesem Ordner."""
P13E = "Lies meinen Skill in .claude/skills/ (bei Codex: .agents/skills/) und die Datei skill-test.md. Schreib dieselben drei Texte zum selben Thema noch einmal, jetzt mit allen Regeln des Skills.\n\nBau daraus eine eigenständige HTML-Datei namens skill-test.html mit der Überschrift „Ein Skill, drei Formate“: oben Name und Beschreibung des Skills, darunter die drei neuen Texte als Karten (Post, Story, Newsletter) und ganz unten „Die Regel, die ich nachgeschärft habe“. CSS direkt in der Datei, auf dem Handy untereinander, keine externen Abhängigkeiten. Nenne mir zum Schluss den relativen Pfad."
L13_AB = [
 ["Aufgabe · Basis · 15 Min.",
  "<p><b>Deine Skill-Karte:</b> ein eigener Skill für eine Aufgabe, die du oft machst, zum Beispiel Posts in deinem Stil. Dann testest du in einer neuen Sitzung, ob dein Agent ihn von selbst nutzt.</p>"
  + "<p><b>1 · Skill bauen</b> (Ordner <code>workshop</code> mit deiner CLAUDE.md aus Lektion 10):</p>" + pm(P13A)
  + f"<p><b>2 · Test in einer neuen Sitzung</b>, ohne den Skill zu nennen. {NEUE_SITZUNG}</p>" + pm(P13B)
  + chk("Ordner mit <code>SKILL.md</code> liegt unter <code>.claude/skills/</code> bzw. <code>.agents/skills/</code>", "Der Agent hat den Skill in der neuen Sitzung von selbst genutzt", "<code>skill-karte.html</code> ist im Browser offen")],
 ["Advanced · optional · ca. 20 Min.",
  "<p><b>Die Skill-Werkstatt.</b> Erst wenn Basis läuft. Du gibst deinem Skill Beispiele mit, lässt ihn drei Formate schreiben und schärfst eine Regel nach. Am Ende liefert er nicht nur einmal gut.</p>"
  + "<p><b>Runde 1 · Beispiele mitgeben:</b> zwei Texte, die dir gefallen (eigene oder Stilvorbilder).</p>" + pm(P13C)
  + "<p><b>Runde 2 · Drei Formate</b> in einer neuen Sitzung:</p>" + pm(P13D)
  + "<p><b>Runde 3 · Regel schärfen:</b> Lies die drei Texte. Was stört dich? Sag es in einem Satz, z. B. „Stories höchstens 12 Wörter.“ Dann: „Trag das als Regel in die SKILL.md ein.“</p>"
  + "<p><b>Runde 4 · Skill-Test</b> in einer neuen Sitzung:</p>" + pm(P13E)],
]
