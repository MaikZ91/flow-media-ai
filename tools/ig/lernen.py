#!/usr/bin/env python3
"""Wertet Reels nach Thema, Machart und Hook aus (liest insights.json und reel-tags.json)."""
import json, os, statistics as st
from datetime import datetime, timedelta

A = os.path.join(os.path.dirname(__file__), "..", "..", "content", "autopilot")
snap = json.load(open(os.path.join(A, "insights.json")))
tags = json.load(open(os.path.join(A, "reel-tags.json")))
code = lambda u: u.rstrip("/").split("/")[-1]
stand = datetime.strptime(snap["abgerufen"], "%Y-%m-%d %H:%M")
reels = [p for p in snap["posts"] if p["typ"] == "REELS" and code(p["permalink"]) in tags]
alt = [p for p in reels if stand - datetime.strptime(p["zeit"], "%Y-%m-%d %H:%M") >= timedelta(hours=48)]
print(f"Stand {snap['abgerufen']} · {len(alt)} Reels ab 48 h, {len(reels) - len(alt)} noch zu jung")
if not alt:
    raise SystemExit("Noch keine auswertbaren Reels.")
gesamt = st.median(p.get("reach", 0) for p in alt)
print(f"Median Reichweite gesamt: {gesamt:g}")
for feld in ("thema", "machart", "hook"):
    g = {}
    for p in alt:
        g.setdefault(tags[code(p["permalink"])].get(feld, "?"), []).append(p)
    print(f"\n{feld.upper():14} {'n':>3} {'Median':>7} {'beste':>6} {'Likes+Saves+Shares':>19}")
    for k, ps in sorted(g.items(), key=lambda x: -st.median(p.get("reach", 0) for p in x[1])):
        r = [p.get("reach", 0) for p in ps]
        i = sum(p.get(f, 0) for p in ps for f in ("likes", "saved", "shares"))
        print(f"{k:14} {len(r):>3} {st.median(r):>7g} {max(r):>6} {i:>19}{'' if len(r) >= 3 else '   (nur Tendenz)'}")
letzte = sorted(reels, key=lambda p: p["zeit"])[-3:]
print("\nZuletzt:", " | ".join(f"{t['thema']}/{t['machart']}/{t['hook']}" for t in (tags[code(p['permalink'])] for p in letzte)))
