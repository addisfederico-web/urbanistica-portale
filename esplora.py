"""Interroga i servizi WFS regionali e salva in esplora/ i livelli che sembrano zone urbanistiche (PRG, PUC, PGT, PI).

Per ogni livello trovato: nome, titolo, campi (DescribeFeatureType) e 3 oggetti di esempio.
"""
import json
import re
from pathlib import Path
from urllib.parse import urlencode, urlsplit, urlunsplit, parse_qsl

import requests
from lxml import etree

OUT = Path("esplora")
OUT.mkdir(exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (compatible; dati-aperti-urbanistica/1.0)"}
PAROLE = re.compile(r"prg|puc|pgt|pianif|urbanist|zonizz|azzonam|zone[_ ]?omog|zto|zonurb|tessuto|previsioni|piano.?regol|piano.?operativ|piano.?degli.?interventi|destinaz|ambiti", re.I)

fonti = json.loads(Path("fonti_wfs.json").read_text())
report = ["# Esplorazione servizi WFS urbanistici", ""]


def con_parametri(url, **par):
    p = urlsplit(url)
    q = {k: v for k, v in parse_qsl(p.query) if k.lower() not in {"request", "typename", "typenames", "maxfeatures", "count", "outputformat"}}
    q.update(par)
    return urlunsplit((p.scheme, p.netloc, p.path, urlencode(q), ""))


for nome, url in fonti.items():
    report.append(f"## {nome}")
    try:
        r = requests.get(url, headers=UA, timeout=90)
        r.raise_for_status()
    except Exception as e:  # noqa: BLE001
        report.append(f"- non raggiungibile: {str(e)[:200]}")
        report.append("")
        continue
    if "request=getfeature" in url.lower():
        # risposta grezza di una GetFeature (per livelli che non escono in GeoJSON)
        (OUT / f"{nome}_risposta.txt").write_text(r.text[:20000], encoding="utf-8")
        report.append(f"- GetFeature: {len(r.content)} byte, inizio: {r.text[:300]!r}")
        report.append("")
        continue
    if "f=json" in url:
        # catalogo ArcGIS REST: cartelle e servizi (MapServer/FeatureServer) da cercare
        try:
            cat = r.json()
        except ValueError:
            report.append(f"- risposta non JSON: {r.text[:200]!r}")
            report.append("")
            continue
        servizi = [f"{x.get('name')} ({x.get('type')})" for x in cat.get("services", [])]
        cartelle = cat.get("folders", [])
        (OUT / f"{nome}_catalogo.txt").write_text("\n".join(cartelle + servizi), encoding="utf-8")
        report.append(f"- cartelle: {', '.join(cartelle[:60])}")
        report.append(f"- servizi: {len(servizi)}; urbanistici: " + ", ".join(x for x in servizi if PAROLE.search(x))[:1500])
        report.append("")
        continue
    try:
        xml = etree.fromstring(r.content)
    except Exception as e:  # noqa: BLE001
        report.append(f"- risposta non XML: {str(e)[:120]} {r.text[:150]!r}")
        report.append("")
        continue
    if "service=WMS" in url.upper().replace("SERVICE=WMS", "service=WMS") or xml.tag.endswith("WMS_Capabilities") or xml.tag.endswith("WMT_MS_Capabilities"):
        nomi = [(l.findtext("{*}Name") or "", l.findtext("{*}Title") or "") for l in xml.iter("{*}Layer")]
        (OUT / f"{nome}_livelli_wms.txt").write_text("\n".join(f"{n}\t{t}" for n, t in nomi), encoding="utf-8")
        report.append(f"- WMS (solo immagini) con {len(nomi)} livelli: " + "; ".join(f"{n} {t}" for n, t in nomi[:30])[:1500])
        report.append("")
        continue
    livelli = []
    for ft in xml.iter("{*}FeatureType"):
        n = ft.findtext("{*}Name") or ""
        t = ft.findtext("{*}Title") or ""
        a = ft.findtext("{*}Abstract") or ""
        livelli.append((n, t, a))
    report.append(f"- livelli totali: {len(livelli)}")
    (OUT / f"{nome}_livelli.txt").write_text("\n".join(f"{n}\t{t}" for n, t, _ in livelli), encoding="utf-8")
    trovati = [l for l in livelli if PAROLE.search(" ".join(l))]
    report.append(f"- livelli urbanistici candidati: {len(trovati)}")
    for n, t, a in trovati[:25]:
        report.append(f"  - `{n}` — {t}")
        try:
            d = requests.get(con_parametri(url, request="DescribeFeatureType", typeName=n), headers=UA, timeout=60)
            campi = [e.get("name") for e in etree.fromstring(d.content).iter("{*}element") if e.get("name") and e.get("type")]
            report.append(f"    - campi: {', '.join(campi[:40])}")
        except Exception as e:  # noqa: BLE001
            report.append(f"    - campi non letti: {str(e)[:120]}")
        try:
            g = requests.get(con_parametri(url, request="GetFeature", typeName=n, maxFeatures="3", count="3",
                                           outputFormat="application/json"), headers=UA, timeout=90)
            testo = g.text
            if testo.lstrip().startswith("{"):
                feat = g.json().get("features", [])
                props = [f.get("properties", {}) for f in feat]
                report.append(f"    - esempio: {json.dumps(props, ensure_ascii=False)[:700]}")
            else:
                report.append(f"    - risposta non JSON: {testo[:200]!r}")
        except Exception as e:  # noqa: BLE001
            report.append(f"    - esempio non letto: {str(e)[:120]}")
    report.append("")

(OUT / "README.md").write_text("\n".join(report) + "\n", encoding="utf-8")
