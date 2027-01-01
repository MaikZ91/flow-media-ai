"""Alle geposteten Reels als kompaktes JSON für das Flow Board (perf.reels).
Aufruf aus dem Repo-Root: python3 tools/ig/reels_snapshot.py > datei.json (nie committen, nur ins Board)
Format je Reel: [Datum, Name, Aufrufe, nach 3 s noch da in %, Sekunden im Schnitt]
"""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
import ig

NAMEN = [("Wenn KI ein Bauwerk", "Kölner Dom"), ("Alles ausgedruckt. Und", "Tür-Szene"), ("Maik: Mitten in der W", "Wüste mit Bertrand"),
         ("Keiner dieser 7.777", "Dominosteine"), ("🚀 Seedance 2.5", "Seedance"), ("KI zieht ins All", "KI zieht ins All"),
         ("Dieses Video war vorher", "Plakat wird Video"), ("Bertrand hat ein neues Lieb", "Bertrands KI-Modell"),
         ("Du hast eine Idee. Und dann", "Idee und KI-Tools"), ("Kleberoboter", "Kleberoboter"), ("Alle laufen los", "Kind und Scheibe")]


def name(cap):
    for a, b in NAMEN:
        if cap.startswith(a):
            return b
    c = re.sub(r"\s+", " ", cap).strip()
    return (c[:34].rsplit(" ", 1)[0] + " …") if len(c) > 34 else c or "ohne Text"


def alle():
    out, p = [], {"fields": "id,timestamp,media_product_type,caption", "limit": 50}
    while True:
        d = ig.call(f"{ig.IG}/media", p)
        out += [m for m in d["data"] if m["media_product_type"] == "REELS"]
        pg = d.get("paging", {})
        if not pg.get("next"):
            return out
        p["after"] = pg["cursors"]["after"]


def zeile(m):
    v = {}
    for s in ("views,ig_reels_avg_watch_time", "reels_skip_rate"):
        try:
            v.update({x["name"]: x["values"][0]["value"] for x in ig.call(m["id"] + "/insights", {"metric": s})["data"]})
        except (Exception, SystemExit):
            pass
    sk = v.get("reels_skip_rate")
    return [ig.berlin(m["timestamp"]).strftime("%Y-%m-%d"), name(m.get("caption") or ""), v.get("views") or 0,
            None if sk is None else round(100 - sk, 1), round((v.get("ig_reels_avg_watch_time") or 0) / 1000, 1)]


if __name__ == "__main__":
    with ThreadPoolExecutor(8) as t:
        r = list(t.map(zeile, alle()))
    json.dump(r, sys.stdout, ensure_ascii=False, separators=(",", ":"))
