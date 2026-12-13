# urbanistica-portale

Zone dei piani urbanistici comunali (PRG, PUC, PGT, PI) e livelli collegati, scaricati dai servizi pubblici regionali e comunali. Ogni file riporta la fonte e la data di lettura.

## Copertura attuale

| Regione | Contenuto | Fonte |
|---|---|---|
| Veneto | Zone dei Piani degli Interventi (mosaico regionale), una cartella per comune (codice Istat) | Regione Veneto, `rv:zonizzazione_*` |
| Veneto | Tessuto urbanizzato, diviso in riquadri di 0,1 gradi (`<lon>_<lat>.geojson`, angolo sud-ovest) | Regione Veneto |
| Liguria | Zone omogenee di PRG e PUC dei comuni pubblicati dalla Regione | Regione Liguria |
| Sardegna | Strumento urbanistico vigente per comune (PRG/PUC, stato, data) | Regione Sardegna, monitoraggio strumenti urbanistici |
| Sardegna | Centri di antica e prima formazione (centri storici) | Regione Sardegna |

## File

- `dati/<regione>/<tipo>/...geojson` — geometrie in WGS84 (EPSG:4326)
- `dati/indice_fonti.csv` — elenco delle fonti lette, numero di oggetti, data ed eventuali errori
- `sorgenti.json` — servizi e livelli da scaricare; per aggiungere una fonte basta una riga

## Aggiornamento

Ogni mese il giorno 12 il workflow `urbanistica.yml` riscarica tutte le fonti. `esplora.yml` serve a cercare nuovi livelli nei servizi WFS elencati in `fonti_wfs.json`.

## Prossimi passi

Servizi regionali di Lombardia (PGT), Piemonte, Trentino-Alto Adige, poi i geoportali dei comuni capoluogo.
