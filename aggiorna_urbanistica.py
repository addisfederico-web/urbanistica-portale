"""Scarica dai servizi WFS regionali le zone dei piani urbanistici e i livelli collegati (sorgenti.json).

Uscite in dati/<regione>/<tipo>/: GeoJSON in WGS84, diviso per comune quando la fonte ha il codice Istat;
i livelli grandi senza codice del comune sono divisi in riquadri di 0,1 gradi (file <lon>_<lat>.geojson,
angolo sud-ovest del riquadro in cui cade il primo vertice dell'oggetto).
In dati/indice_fonti.csv: per ogni fonte quanti oggetti, data di lettura ed eventuale errore.
"""
import csv
import datetime as dt
import json
import math
import re
import time
from collections import defaultdict
from pathlib import Path

import requests

DATI = Path("dati")
UA = {"User-Agent": "Mozilla/5.0 (compatible; dati-aperti-urbanistica/1.0)"}
PAGINA = 5000
MAX_OGGETTI_FILE_UNICO = 20000
RIQUADRO = 0.1
OGGI = dt.date.today().isoformat()


def arrotonda(coord):
    if isinstance(coord, (int, float)):
        return round(coord, 6)
    return [arrotonda(c) for c in coord]


def richiesta(wfs, par, timeout):
    """GET con nuovi tentativi sugli errori di rete e del server (i geoserver regionali cadono spesso)."""
    for tentativo in range(5):
        try:
            r = requests.get(wfs, params=par, headers=UA, timeout=timeout)
            if r.status_code < 500:
                return r
        except requests.RequestException:
            if tentativo == 4:
                raise
        time.sleep(30 * (tentativo + 1))
    return r


def errore_wfs(r):
    m = re.search(r"<ows:ExceptionText>(.*?)</ows:ExceptionText>", r.text, flags=re.S)
    return f"{r.status_code}: {(m.group(1) if m else r.text)[:300].strip()}"


def scarica_livello(wfs, layer):
    oggetti, start = [], 0
    while True:
        par = {"service": "WFS", "version": "2.0.0", "request": "GetFeature", "typeNames": layer,
               "outputFormat": "application/json", "srsName": "EPSG:4326", "count": PAGINA, "startIndex": start}
        r = richiesta(wfs, par, 300)
        if r.status_code == 400 and start == 0:
            # livelli senza chiave primaria (viste): GeoServer non sa paginarli, si scaricano in una volta
            par.pop("count")
            par.pop("startIndex")
            r = richiesta(wfs, par, 600)
            if r.status_code != 200:
                raise RuntimeError(errore_wfs(r))
            return r.json().get("features", [])
        if r.status_code != 200:
            raise RuntimeError(errore_wfs(r))
        blocco = r.json().get("features", [])
        oggetti.extend(blocco)
        if len(blocco) < PAGINA:
            return oggetti
        start += PAGINA


def primo_vertice(coord):
    while coord and isinstance(coord[0], list):
        coord = coord[0]
    return coord


def riquadro(o):
    v = primo_vertice((o.get("geometry") or {}).get("coordinates") or [])
    if len(v) < 2:
        return "senza_geometria"
    lon = math.floor(round(v[0] / RIQUADRO, 6)) * RIQUADRO
    lat = math.floor(round(v[1] / RIQUADRO, 6)) * RIQUADRO
    return f"{lon:.1f}_{lat:.1f}"


def nome_file(testo):
    return re.sub(r"[^A-Za-z0-9_-]+", "_", str(testo)).strip("_") or "senza_codice"


def scrivi_geojson(percorso, oggetti, fonte):
    percorso.parent.mkdir(parents=True, exist_ok=True)
    for o in oggetti:
        if o.get("geometry"):
            o["geometry"]["coordinates"] = arrotonda(o["geometry"]["coordinates"])
        o.pop("id", None)
        o.get("properties", {}).pop("bbox", None)
    # niente data di lettura nel file (è in indice_fonti.csv): se i dati non cambiano il file resta identico e
    # l'aggiornamento mensile non aggiunge alla repo una nuova copia di centinaia di MB
    oggetti.sort(key=lambda o: json.dumps(o.get("properties", {}), sort_keys=True, ensure_ascii=False))
    fc = {"type": "FeatureCollection", "fonte": fonte, "features": oggetti}
    percorso.write_text(json.dumps(fc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def main():
    sorgenti = json.loads(Path("sorgenti.json").read_text(encoding="utf-8"))
    indice = []
    # lettura precedente: se una fonte non risponde i suoi file restano e l'indice conserva i conteggi
    precedente = {}
    if (DATI / "indice_fonti.csv").exists():
        with open(DATI / "indice_fonti.csv", encoding="utf-8") as f:
            precedente = {r["id"]: r for r in csv.DictReader(f)}
    for s in sorgenti:
        cartella = DATI / nome_file(s["regione"].lower()) / s["tipo"]
        fonte = {"ente": f"Regione {s['regione']}", "servizio": s["wfs"], "livello": s["layer"]}
        try:
            oggetti = scarica_livello(s["wfs"], s["layer"])
        except Exception as e:  # noqa: BLE001
            print(f"{s['id']}: errore {e}")
            prima = precedente.get(s["id"], {})
            indice.append({**s, "oggetti": prima.get("oggetti", 0), "letto_il": prima.get("letto_il", ""),
                           "errore": f"{OGGI}: {str(e)[:200]} (restano i dati letti il {prima.get('letto_il') or '-'})"})
            continue
        if not oggetti:
            print(f"{s['id']}: nessun oggetto restituito")
            prima = precedente.get(s["id"], {})
            indice.append({**s, "oggetti": prima.get("oggetti", 0), "letto_il": prima.get("letto_il", ""),
                           "errore": f"{OGGI}: nessun oggetto restituito"})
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
        elif len(oggetti) > MAX_OGGETTI_FILE_UNICO:
            gruppi = defaultdict(list)
            for o in oggetti:
                gruppi[riquadro(o)].append(o)
            for cod, gruppo in gruppi.items():
                scrivi_geojson(cartella / nome_file(s["id"]) / f"{cod}.geojson", gruppo, fonte)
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
