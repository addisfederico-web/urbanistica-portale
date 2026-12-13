# urbanistica-portale

Zone dei piani urbanistici comunali (PRG, PUC, PGT, PI) normalizzate per tutta Italia: per ogni area la zona territoriale omogenea (A–F, D.M. 1444/1968), la destinazione originale del piano, il comune e la fonte con la data.

## Stato

In costruzione. Non esiste una fonte nazionale: ogni regione pubblica i piani in modo diverso. Il workflow `esplora.yml` interroga i servizi WFS regionali elencati in `fonti_wfs.json` e salva in `esplora/` i livelli urbanistici trovati, con campi ed esempi.
