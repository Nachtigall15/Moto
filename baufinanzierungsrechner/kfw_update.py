#!/usr/bin/env python3
"""Aktualisiert die eingebetteten KfW-Konditionen in index.html.

Quelle: offizieller KfW-Konditionenanzeiger (Konditionenübersicht für Endkreditnehmer).
Der Anzeiger erlaubt keine Abfragen direkt aus dem Browser (kein CORS), daher werden die
Konditionen hier abgerufen und als JSON-Block in die Seite geschrieben.

Aufruf:  python3 kfw_update.py            (lädt live von kfw-formularsammlung.de)
         python3 kfw_update.py datei.html (liest eine gespeicherte Seite)
"""
import html
import json
import pathlib
import re
import sys
import urllib.request

URL = "https://www.kfw-formularsammlung.de/KonditionenanzeigerINet/KonditionenAnzeiger"
HERE = pathlib.Path(__file__).resolve().parent
PAGE = HERE / "index.html"


def load(src=None):
    if src:
        return pathlib.Path(src).read_text(encoding="utf-8", errors="replace")
    with urllib.request.urlopen(URL, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def text(x):
    x = re.sub(r"<br\s*/?>", "|", x)
    x = re.sub(r"<[^>]+>", "", x)
    return re.sub(r"\s+", " ", html.unescape(x)).strip()


def num(x):
    x = x.strip()
    return float(x.replace(".", "").replace(",", ".")) if re.fullmatch(r"[\d.,]+", x) else None


def parse(s):
    stand = re.search(r"Stand:\s*([\d.]+)", s).group(1)
    progs = {}
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S):
        cells = {}
        for attrs, c in re.findall(r"<td([^>]*)>(.*?)</td>", tr, re.S):
            t = re.search(r'title="([^"]*)"', attrs)
            if t:
                cells.setdefault(t.group(1), []).append(text(c))
        if "Programmnummer" not in cells:
            continue
        nr = cells["Programmnummer"][0].strip()
        parts = cells.get("Name/Zinsbindung", [""])[0].split("|")
        name = re.sub(r"(\w)- (\w)", r"\1-\2", parts[0].strip())
        ltz = [int(v) for v in re.findall(r"\d+", parts[1] if len(parts) > 1 else "")][:3]
        if len(ltz) != 3:
            continue
        rates = []
        for k, vals in cells.items():
            if k.startswith("Sollzins"):
                for v in vals:
                    m = re.match(r"\s*([\d,]+)\s*\|?\s*\(([\d,]+)\)", v)
                    rates.append([num(m.group(1)), num(m.group(2))] if m else None)
        note = cells.get("Anmerkung", [""])[0].replace("\xa0", " ").strip()
        kurs = num(cells.get("Auszahlungskurs", ["100"])[0]) or 100
        ab = cells.get("gültig ab", [""])[0]
        p = progs.setdefault(nr, {"n": name, "v": []})
        p["v"].append([note, *ltz, rates, ab, kurs])
    return {"stand": stand, "p": progs}


def main():
    data = parse(load(sys.argv[1] if len(sys.argv) > 1 else None))
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = PAGE.read_text(encoding="utf-8")
    new, n = re.subn(
        r'(<script type="application/json" id="kfwdata">).*?(</script>)',
        lambda m: m.group(1) + blob + m.group(2),
        page,
        flags=re.S,
    )
    if n != 1:
        sys.exit("Block <script id=kfwdata> nicht gefunden")
    PAGE.write_text(new, encoding="utf-8")
    print(f"KfW-Konditionen Stand {data['stand']}: {len(data['p'])} Programme geschrieben.")


if __name__ == "__main__":
    main()
