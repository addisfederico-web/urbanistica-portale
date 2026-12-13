"""Scarica dai servizi WFS regionali le zone dei piani urbanistici e i livelli collegati (sorgenti.json).

Uscite in dati/<regione>/<tipo>/: GeoJSON in WGS84, diviso per comune quando la fonte ha il codice Istat.
In dati/indice_fonti.csv: per ogni fonte quanti oggetti, data di lettura ed eventuale errore.
"""
import csv
import datetime as dt
import json
import re
from collections import defaultdict
from pathlib import Path

import requests

DATI = Path("dati")
UA = {"User-Agent": "Mozilla/5.0 (compatible; dati-aperti-urbanistica/1.0)"}
PAGINA = 5000
OGGI = dt.date.today().isoformat()


def arrotonda(coord):
    if isinstance(coord, (int, float)):
        return round(coord, 6)
    return [arrotonda(c) for c in coord]


def scarica_livello(wfs, layer):
    oggetti, start = [], 0
    while True:
        par = {"service": "WFS", "version": "2.0.0", "request": "GetFeature", "typeNames": layer,
               "outputFormat": "application/json", "srsName": "EPSG:4326", "count": PAGINA, "startIndex": start}
        r = requests.get(wfs, params=par, headers=UA, timeout=300)
        r.raise_for_status()
        blocco = r.json().get("features", [])
        oggetti.extend(blocco)
        if len(blocco) < PAGINA:
            return oggetti
        start += PAGINA


def nome_file(testo):
    return re.sub(r"[^A-Za-z0-9_-]+", "_", str(testo)).strip("_") or "senza_codice"


def scrivi_geojson(percorso, oggetti, fonte):
    percorso.parent.mkdir(parents=True, exist_ok=True)
    for o in oggetti:
        if o.get("geometry"):
            o["geometry"]["coordinates"] = arrotonda(o["geometry"]["coordinates"])
        o.pop("id", None)
        o.get("properties", {}).pop("bbox", None)
    fc = {"type": "FeatureCollection", "fonte": fonte, "letto_il": OGGI, "features": oggetti}
    percorso.write_text(json.dumps(fc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def main():
    sorgenti = json.loads(Path("sorgenti.json").read_text(encoding="utf-8"))
    indice = []
    for s in sorgenti:
        cartella = DATI / nome_file(s["regione"].lower()) / s["tipo"]
        fonte = {"ente": f"Regione {s['regione']}", "servizio": s["wfs"], "livello": s["layer"]}
        try:
            oggetti = scarica_livello(s["wfs"], s["layer"])
        except Exception as e:  # noqa: BLE001
            print(f"{s['id']}: errore {e}")
            indice.append({**s, "oggetti": 0, "letto_il": OGGI, "errore": str(e)[:200]})
            continue
        if s.get("senza_geometria"):
            cartella.mkdir(parents=True, exist_ok=True)
            righe = [o.get("properties", {}) for o in oggetti]
            for r in righe:
                r.pop("bbox", None)
            campi = sorted({k for r in righe for k in r})
            with open(cartella / f"{nome_file(s['id'])}.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=campi)
                w.writeheader()
                w.writerows(righe)
        elif s.get("campo_comune"):
            gruppi = defaultdict(list)
            for o in oggetti:
                gruppi[o.get("properties", {}).get(s["campo_comune"])].append(o)
            for cod, gruppo in gruppi.items():
                scrivi_geojson(cartella / nome_file(s["id"]) / f"{nome_file(cod)}.geojson", gruppo, fonte)
        else:
            scrivi_geojson(cartella / f"{nome_file(s['id'])}.geojson", oggetti, fonte)
        print(f"{s['id']}: {len(oggetti)} oggetti")
        indice.append({**s, "oggetti": len(oggetti), "letto_il": OGGI, "errore": ""})
    DATI.mkdir(exist_ok=True)
    campi = ["id", "regione", "tipo", "wfs", "layer", "campo_comune", "senza_geometria", "oggetti", "letto_il", "errore"]
    with open(DATI / "indice_fonti.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campi, extrasaction="ignore")
        w.writeheader()
        w.writerows(indice)


if __name__ == "__main__":
    main()
