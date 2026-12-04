/* Kurs-App – gemeinsamer Kern der fünf Varianten (Maik, 04.12.2026).
   Daten: ../kurse.js + ../kurse-auto.js. Jede Lektion wird in Schritte zerlegt:
   Video → Verstehen → Abschnitte → Prompt → Aufgabe → Mini-Check. Fortschritt im Browser (dieselben Schlüssel wie Flow DNA). */
(function () {
  const P = new URLSearchParams(location.search);
  const KURS = (window.FLOW_KURSE || { kurse: [] }).kurse.find(k => k.id === (P.get("kurs") || "ki-basics"));
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const ls = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d } catch (e) { return d } };
  const lsSet = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)) } catch (e) {} };
  const nr = i => String(i + 1).padStart(2, "0");
  const fix = u => /^(https?:|\?|#|\.\.\/)/.test(u) ? u : "../" + u;  // Pfade aus kurse.js sind relativ zu flow-dna/
  const html = h => String(h).replace(/(src|href)="(?!https?:|#|\?|\.\.\/|mailto:)([^"]+)"/g, (m, a, u) => `${a}="../${u}"`);

  function steps(l, i) {
    const S = [];
    const v = l.videos && l.videos[0];
    if (v) S.push({ id: "video", kurz: "Video", t: "Schau das Video", min: "2–3 Min.", html: `<video class="kv" controls playsinline preload="metadata" poster="${fix(v[1])}" src="${fix(v[0])}"></video>` });
    S.push({ id: "satz", kurz: "Verstehen", t: "Das Wichtigste", min: "1 Min.", html:
      `<p class="satz">${esc(l.satz || l.text)}</p>${l.satz && l.text ? `<p>${l.text}</p>` : ""}${l.punkte ? `<ul>${l.punkte.map(x => `<li>${x}</li>`).join("")}</ul>` : ""}` });
    (l.abschnitte || []).forEach(([t, h], j) => S.push({ id: "ab" + j, kurz: t.replace(/^(Optional|Aufgabe|Variante [AB]) · /, ""), t, opt: /^Optional/.test(t), html: html(h) }));
    if (l.prompt) S.push({ id: "prompt", kurz: "Prompt", t: "Prompt kopieren", min: "1 Min.", html: `<p>Kopier den Prompt und schick ihn deiner KI. Ersetze die Teile in eckigen Klammern.</p><div class="pm"><code>${esc(l.prompt)}</code><button type="button" data-copy>Kopieren</button></div>` });
    if (l.aufgabe) S.push({ id: "aufgabe", kurz: "Machen", t: "Deine Aufgabe", min: "10–15 Min.", html: `<p class="auf">${esc(l.aufgabe)}</p>${l.links ? `<div class="ln">${l.links.map(([t, u, n]) => `<a href="${fix(u)}" target="_blank" rel="noopener"><b>${esc(t)} ↗</b><span>${esc(n)}</span></a>`).join("")}</div>` : ""}` });
    if (l.check) S.push({ id: "check", kurz: "Check", t: "Kurz prüfen", min: "30 Sek.", check: true, html: checkHtml(l, i) });
    return S;
  }
  function checkHtml(l, i) {
    const c = l.check, ans = ls("dna-kurs-check-" + KURS.id, {})[i], has = ans !== undefined;
    return `<div class="kq" data-ki="${i}"><b>${esc(c.f)}</b>${c.a.map((a, j) => `<button type="button" data-kq="${j}" class="${has ? (j === c.r ? "ok" : j === ans ? "no" : "") : ""}">${has && j === c.r ? "✓ " : has && j === ans ? "✗ " : ""}${esc(a)}</button>`).join("")}${has ? `<p class="erg">${ans === c.r ? "Richtig. " : "Nicht ganz. "}${esc(c.e)}</p>` : ""}</div>`;
  }
  const done = () => ls("dna-kurs-done-" + KURS.id, []);
  const stepDone = () => ls("dna-kurs-steps-" + KURS.id, {});
  // Hell/Dunkel: gespeicherte Wahl, sonst der Standard der Variante (<html data-default="dark|light">)
  const root = document.documentElement;
  const theme = () => root.dataset.theme;
  root.dataset.theme = ls("dna-theme", null) || root.dataset.default || "dark";
  const KA = window.KA = {
    theme, themeBtn: () => `<button type="button" class="thm" data-thm aria-label="Hell oder dunkel">${theme() === "dark" ? "☀" : "☾"}</button>`,
    kurs: KURS, esc, nr, fix, steps,
    lek: i => KURS.lektionen[i], titel: i => KURS.module[i],
    bereich: i => { let b = ""; Object.keys(KURS.bereiche || {}).forEach(k => { if (+k <= i) b = KURS.bereiche[k] }); return b },
    done, isDone: i => done().includes(i),
    setDone(i, on = true) { const d = done().filter(x => x !== i); if (on) d.push(i); lsSet("dna-kurs-done-" + KURS.id, d) },
    stepsDone: i => stepDone()[i] || [],
    setStep(i, id, on = true) { const a = stepDone(); const s = (a[i] || []).filter(x => x !== id); if (on) s.push(id); a[i] = s; lsSet("dna-kurs-steps-" + KURS.id, a); if (s.length >= steps(KURS.lektionen[i], i).filter(x => !x.opt).length) KA.setDone(i) },
    next: () => { const d = done(); const n = KURS.lektionen.findIndex((l, i) => !d.includes(i)); return n < 0 ? 0 : n },
    pct: i => { const s = steps(KURS.lektionen[i], i).filter(x => !x.opt), d = KA.stepsDone(i); return KA.isDone(i) ? 1 : s.filter(x => d.includes(x.id)).length / s.length },
    start: (+P.get("lektion") || 0) - 1,
    onCheck: null
  };
  document.addEventListener("click", e => {
    const cp = e.target.closest("[data-copy],[data-kcopy]");
    if (cp) { const t = cp.previousElementSibling.textContent; const ok = () => { cp.textContent = "✓ Kopiert"; setTimeout(() => cp.textContent = "Kopieren", 1500) };
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(ok, () => { const a = document.createElement("textarea"); a.value = t; document.body.appendChild(a); a.select(); document.execCommand("copy"); a.remove(); ok() }); return }
    if (e.target.closest("[data-thm]")) { root.dataset.theme = theme() === "dark" ? "light" : "dark"; lsSet("dna-theme", theme()); document.querySelectorAll("[data-thm]").forEach(b => b.textContent = theme() === "dark" ? "☀" : "☾"); const m = document.querySelector('meta[name=theme-color]'); m && (m.content = theme() === "dark" ? "#050505" : "#F4F3EF"); return }
    const q = e.target.closest("[data-kq]");
    if (q) { const box = q.closest(".kq"), i = +box.dataset.ki; const A = ls("dna-kurs-check-" + KURS.id, {}); A[i] = +q.dataset.kq; lsSet("dna-kurs-check-" + KURS.id, A); box.outerHTML = checkHtml(KURS.lektionen[i], i); KA.onCheck && KA.onCheck(i) }
  });
})();
