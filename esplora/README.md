# Esplorazione servizi WFS urbanistici

## lombardia_rest_territorio
- cartelle: 
- servizi: 0; urbanistici: 

## lombardia_rest_root2
- cartelle: agricoltura, ambiente, ARPA, BaseMap, casa, commercio, cultura, CustomPrint, E015, finlombarda, formazione, geogp, inquadramento, ortofoto, presidenza, protciv, sistemiverdi, tributi, Utilities, viewer33
- servizi: 1; urbanistici: 

## lombardia_rest_expo_gpt
- cartelle: 
- servizi: 105; urbanistici: gpt/cambi_destinazione_boschi (MapServer), gpt/pgt_com_art13 (MapServer), gpt/studi_componente_geo_PGT (MapServer), gpt/VillanuovasulClisi_GeoPGT (MapServer), gpt/zonizzazione_aria (MapServer)

## lombardia_rest_arcgish
- cartelle: agricoltura, ambiente, BENI, cgr, cruscottoemergenza, DynamicRender, gestcom, getra, infrastrutture, PPC, PPC_GP, rlregisExtract, sistemiverdi, SIV, trasversali, Utilities
- servizi: 0; urbanistici: 

## emilia_romagna_psc_wfs
- non raggiungibile: 401 Client Error: UNAUTHORIZED for url: https://servizigis.regione.emilia-romagna.it/wfs/piani_strutturali_comunali?service=WFS&request=GetCapabilities

## emilia_romagna_psc_wms
- WMS (solo immagini) con 13 livelli:  Banca_Dati_Regionale_PSC;  Assetto; S_ASS_PL S_ASS_PL;  Mobilita; S_MOB_PL S_MOB_PL; S_MOB_LI S_MOB_LI; S_MOB_PT S_MOB_PT;  Dotazioni; S_DOT_PL S_DOT_PL; S_DOT_LI S_DOT_LI; S_DOT_PT S_DOT_PT;  Macro_classificazione; S_TER_PL S_TER_PL

## emilia_romagna_sintesi_prg_wfs
- non raggiungibile: 404 Client Error: NOT FOUND for url: https://servizigis.regione.emilia-romagna.it/wfs/sintesi_prg?service=WFS&request=GetCapabilities

## piemonte_cmto_mosaico_wms
- non raggiungibile: HTTPSConnectionPool(host='opengis.csi.it', port=443): Max retries exceeded with url: /ws/cmtogis/cmto-01/cmtowmsniger/wms_mosaico_prgc?service=WMS&request=GetCapabilities (Caused by ConnectTimeoutErro

## piemonte_cmto_mosaico_wfs
- non raggiungibile: HTTPSConnectionPool(host='opengis.csi.it', port=443): Max retries exceeded with url: /ws/cmtogis/cmto-01/cmtowfsniger/wfs_mosaico_prgc?service=WFS&request=GetCapabilities (Caused by ConnectTimeoutErro

## piemonte_arpa_rest
- cartelle: acqua, ambiente_salute, amianto, aria, campi_elettromagnetici, ecosistemi_biodiversita, energia, geologia, Hosted, industrie_edifici, meteorologia_clima, pianificazione, radioattivita, rifiuti, rischi_naturali, rumore_vibrazioni, sismologia, siti_contaminati, societa_demografia, suolo, test, topografia_dati_di_base, Utilities, valutazioni_ambientali, viabilita_infrastrutture
- servizi: 1; urbanistici: 

## torino_prg_wms
- WMS (solo immagini) con 11 livelli: PRGAzzonamento Citta' di Torino - PRG Azzonamento; PUSP Progetti unitari su suolo pubblico; AreeDiPiano Aree di piano; Servizi Servizi; ServiziLabel Servizi label; LimitiZP Limiti delle zone di piano; ZonediPiano Zone di piano; PertStor Pertinenze storiche; EdifTessSt Edifici caratterizzanti il tessuto storico; FrontiEdTessSt Fronti di edifici caratterizzanti il tessuto storico; EdIntStor Edifici di particolare interesse storico

## torino_prg_wfs
- livelli totali: 0
- livelli urbanistici candidati: 0

## fvg_wfs
- non raggiungibile: HTTPSConnectionPool(host='serviziogc.regione.fvg.it', port=443): Max retries exceeded with url: /geoserver/wfs?request=GetCapabilities&version=2.0.0 (Caused by ConnectTimeoutError(<HTTPSConnection(hos

## bolzano_inspire
- livelli totali: 67
- livelli urbanistici candidati: 0

## bolzano_planning8
- non raggiungibile: 404 Client Error: 404 for url: https://geoservices8.civis.bz.it/geoserver/p_bz-Planning/ows?service=WFS&request=GetCapabilities

## bolzano_tutti8
- livelli totali: 67
- livelli urbanistici candidati: 0

## marche
- livelli totali: 72
- livelli urbanistici candidati: 1
  - `it.regione.marche:destinazioni` — destinazioni
    - campi: nome, descrizione, geom, data_modifica, icona, destinazioni
    - esempio: [{"nome": "Porto Sant'Elpidio  - Teatro delle Api", "descrizione": "LOCALIZZAZIONE:&nbsp;Centro storico<br />Propriet&agrave;: Pubblica<br />Gestione: Comunale<br />SERVIZI:&nbsp;Accesso persone disabili, posti riservati a persone disabili: 10 posti<br />Posti n. 278", "data_modifica": "2024-11-11T08:23:05Z", "icona": "amenity_theatre.svg"}, {"nome": "Chiesa di S. Caterina", "descrizione": "La <strong>chiesa originaria di S. Caterina d&rsquo;Egitto</strong>, presente nell&rsquo;antico catasto ascolano del 1381 come <em>Ecclesia Sancta Catarina into Castrum</em>, fu demolita nel 1818 e riaperta al culto nel 1831. Il tempio, progettato dall&rsquo;architetto Pietro Magi, presenta uno stile neoc

## toscana_retore_style_pianificazione
- livelli totali: 0
- livelli urbanistici candidati: 0

## toscana_geoscopio_qg_pianificazione
- non raggiungibile: 500 Server Error: Internal Server Error for url: https://www502.regione.toscana.it/geoscopio_qg/cgi-bin/qgis_mapserv?map=pianificazione.qgs&service=WFS&request=GetCapabilities

## trento_siat
- livelli totali: 68
- livelli urbanistici candidati: 0

## lazio
- livelli totali: 253
- livelli urbanistici candidati: 28
  - `geonode:limiti_comunali` — DBGT v. 2014 - Classe "Comune" - Rev.
    - campi: fid, the_geom, classid, comune_bel, comune_ist, avdicm, comune_nom, limiti_comunali
    - esempio: [{"fid": 386, "classid": "058031", "comune_bel": "C702", "comune_ist": "058031", "avdicm": "058", "comune_nom": "Cineto Romano"}, {"fid": 389, "classid": "058035", "comune_bel": "C900", "comune_ist": "058035", "avdicm": "058", "comune_nom": "Colonna"}, {"fid": 409, "classid": "056051", "comune_bel": "L150", "comune_ist": "056051", "avdicm": "056", "comune_nom": "Tessennano"}]
  - `geonode:mammiferi0` — Mammiferi
    - campi: fid, the_geom, ID_nuovo, ordine, famiglia, Species, localita, Y, X, Anno, Tipo_di_da, Rilevatore, mammiferi0
    - esempio: [{"fid": 1, "ID_nuovo": 9683, "ordine": "roditori", "famiglia": "istricidi", "Species": "Hystrix cristata", "localita": "+bosco azienda palanzana", "Y": 4698343.00083, "X": 266922.000634, "Anno": 1988, "Tipo_di_da": "escrementi, impronte e altri segni di presenza", "Rilevatore": "Dario Capizzi"}, {"fid": 2, "ID_nuovo": 9684, "ordine": "roditori", "famiglia": "cricetidi", "Species": "Microtus savii", "localita": "+azienda palanzana", "Y": 4697913.00084, "X": 266424.000634, "Anno": 1988, "Tipo_di_da": "cattura", "Rilevatore": "Dario Capizzi"}, {"fid": 3, "ID_nuovo": 9685, "ordine": "roditori", "famiglia": "cricetidi", "Species": "Microtus savii", "localita": "+bosco azienda palanzana", "Y": 46
  - `geonode:orso_marsicano0` — Mappatura degli eventi di presenza dell'orso bruno marsicano
    - campi: fid, the_geom, ID, DATA_PUNTU, anno, Att_ARP, tipo_segno, Ente, orso_marsicano0
    - esempio: [{"fid": 2853, "ID": 2501, "DATA_PUNTU": "05/09/2014", "anno": 2014, "Att_ARP": "1", "tipo_segno": "Danno apiario + orma + peli", "Ente": "Rete Regionale Monitoraggio Regione Lazio"}, {"fid": 2854, "ID": 2602, "DATA_PUNTU": "07/09/2014", "anno": 2014, "Att_ARP": "1", "tipo_segno": "Orme", "Ente": "Rete Regionale Monitoraggio Regione Lazio"}, {"fid": 2855, "ID": 3247, "DATA_PUNTU": "05/09/2014", "anno": 2014, "Att_ARP": "1", "tipo_segno": "Peli", "Ente": "Rete Regionale Monitoraggio Regione Lazio"}]
  - `geonode:ptp_15_12_b76b34cb1b7b4ba747a253b5336beaa6` — PTP 15/12 - Zonizzazione
    - campi: fid, zona, sottozona, descriz, sottozona2, tavola, id, nta, geom, ptp_15_12_b76b34cb1b7b4ba747a253b5336beaa6
    - esempio: [{"fid": 1, "zona": "TP", "sottozona": "TPa", "descriz": "TPa - ricomposizione dei paesaggi agrari", "sottozona2": "TPa/116", "tavola": "g1", "id": 1, "nta": "PTP_art31"}, {"fid": 2, "zona": "TI", "sottozona": "TI/1", "descriz": "TI - grandi complessi archeologici e/o storico monumentali", "sottozona2": "TI/1", "tavola": "a1", "id": 2, "nta": "PTP_art27"}, {"fid": 3, "zona": "TO", "sottozona": "TOc", "descriz": "TOc - delocali indirizzi urbanistici, bonifica e riqualificazione", "sottozona2": "TOc/2", "tavola": "a1", "id": 3, "nta": "PTP_art36"}]
  - `geonode:PTP_15_12_ZTO_A_e_B` — PTP_15_12_ZTO_A_e_B
    - campi: fid_1, the_geom, fid, ID, TUTELA, PTP_15_12_ZTO_A_e_B
    - esempio: [{"fid_1": 1, "fid": 1, "ID": 0, "TUTELA": "Zone omogenee  A . B (D.M. 1444/68)"}, {"fid_1": 2, "fid": 2, "ID": 0, "TUTELA": "Zone omogenee  A . B (D.M. 1444/68)"}, {"fid_1": 3, "fid": 3, "ID": 0, "TUTELA": "Zone omogenee  A . B (D.M. 1444/68)"}]
  - `geonode:zonizzazione_aria2` — Qualità dell'aria
    - campi: fid_1, the_geom, fid, COMUNE_, AREA_HA_, Zonizz, cod_ista, classifica, zonizzazione_aria2
    - esempio: [{"fid_1": 1, "fid": 1, "COMUNE_": "Montalto di Castro", "AREA_HA_": 18951.83150139074, "Zonizz": "Zona Litoranea", "cod_ista": 12056035, "classifica": "4"}, {"fid_1": 2, "fid": 2, "COMUNE_": "Canino", "AREA_HA_": 12397.319381532898, "Zonizz": "Zona Litoranea", "cod_ista": 12056012, "classifica": "4"}, {"fid_1": 3, "fid": 3, "COMUNE_": "Tessennano", "AREA_HA_": 1464.2938437661605, "Zonizz": "Zona Litoranea", "cod_ista": 12056051, "classifica": "4"}]
  - `geonode:Rete_Ecologica_Regionale_Ambiti_di_connession1` — Rete Ecologica Regionale - ambiti di connessione
    - campi: fid, the_geom, ACC, ID_new, ACD, Rete_Ecologica_Regionale_Ambiti_di_connession1
    - esempio: [{"fid": 1, "ACC": "Monte Rufeno - Vulsini", "ID_new": "ACC_01", "ACD": ""}, {"fid": 2, "ACC": "Monte Rufeno - Vulsini", "ID_new": "ACC_01", "ACD": ""}, {"fid": 3, "ACC": "Monte Rufeno - Vulsini", "ID_new": "ACC_01", "ACD": ""}]
  - `geonode:geositi_areali` — Siti geologici areali di interesse regionale
    - campi: fid, the_geom, id_0, id, codice, nome, comune, provincia, fonte, pubblicazi, tipologia, tipo_geosi, classe_vis, geositi_areali
    - esempio: [{"fid": 202, "id_0": 21, "id": 33, "codice": "", "nome": "Cratere di Valle Ariccia", "comune": "Ariccia", "provincia": "Roma", "fonte": "Casto L. & Zarlenga F., 1996", "pubblicazi": "I beni culturali a carattere geologico nel Distretto Vulcanico Albano; Enea, Reg. Lazio", "tipologia": "Geomorfologia", "tipo_geosi": "areale", "classe_vis": "alto"}, {"fid": 224, "id_0": 137, "id": 722, "codice": "", "nome": "Alto strutturale della torre di Monticchio", "comune": "Sermoneta", "provincia": "Latina", "fonte": "Casto L., 2005", "pubblicazi": "I beni culturali a carattere geologico del Lazio - I Monti Lepini, Ausoni ed Aurunci. Reg. Lazio", "tipologia": "Geomorfologia", "tipo_geosi": "areale", "cl
  - `geonode:geositi_puntuali` — Siti geologici puntuali di interesse regionale
    - campi: fid, the_geom, id_0, id, codice, classe_vis, codice_1, nome, comune, provincia, fonte, tipologia, tipo_geosi, geositi_puntuali
    - esempio: [{"fid": 510, "id_0": 1, "id": 72, "codice": "", "classe_vis": "medio", "codice_1": "", "nome": "Livello argilloso fossilifero dislocato a Colle Tascione", "comune": "Magliano Sabina", "provincia": "Rieti", "fonte": "Casto L. & Zarlenga F., 1992", "tipologia": "Geologia strutturale", "tipo_geosi": "puntuale"}, {"fid": 511, "id_0": 2, "id": 73, "codice": "", "classe_vis": "basso", "codice_1": "", "nome": "Sorgente Madonna di Uliano", "comune": "Magliano Sabina", "provincia": "Rieti", "fonte": "Casto L. & Zarlenga F., 1992", "tipologia": "Idrologia", "tipo_geosi": "puntuale"}, {"fid": 512, "id_0": 3, "id": 74, "codice": "", "classe_vis": "alto", "codice_1": "", "nome": "Sabbie e limi fossilife
  - `geonode:zonizzazione_pnalm` — Zonizzazione P.N. Abruzzo Lazio e Molise
    - campi: fid, tipologia, denominazi, sottozona, geom, zonizzazione_pnalm
    - esempio: [{"fid": 1, "tipologia": "Zona A", "denominazi": null, "sottozona": null}, {"fid": 2, "tipologia": "Zona A", "denominazi": null, "sottozona": null}, {"fid": 3, "tipologia": "Zona A", "denominazi": null, "sottozona": null}]
  - `geonode:zoning_pngsl` — Zonizzazione P.N. Gran Sasso e Monti della Laga (versante laziale)
    - campi: fid, the_geom, area_prot, zona_piano, tipo_zona, layer, path, zoning_pngsl
    - esempio: [{"fid": 1, "area_prot": "PN Gran Sasso e Monti della Laga", "zona_piano": "D2", "tipo_zona": "patrimonio edilizio da recuperare e riqualificare", "layer": "D2stralcio", "path": "C:\\Users\\iiovino\\OneDrive - LAZIOcrea - Regione Lazio\\Documenti condivisi\\Zonizzazione\\Localizzazione zone di piano\\PNGSL\\D2stralcio.shp|layername=D2stralcio"}, {"fid": 2, "area_prot": "PN Gran Sasso e Monti della Laga", "zona_piano": "C", "tipo_zona": "aree di protezione", "layer": "zone_PNGSL_25833", "path": "C:\\Users\\iiovino\\OneDrive - LAZIOcrea - Regione Lazio\\Documenti condivisi\\Zonizzazione\\Localizzazione zone di piano\\PNGSL\\zone_PNGSL_25833.shp|layername=zone_PNGSL_25833"}, {"fid": 3, "area_pr
  - `geonode:zoning_appia_antica0` — Zonizzazione P.N.R. Appia Antica
    - campi: fid, the_geom, area, zona, desc, zoning_appia_antica0
    - esempio: [{"fid": 443, "area": 4963.354323580861, "zona": "2.3", "desc": "RISERVA GENERALE: Aree a prevalente valore insediativo"}, {"fid": 444, "area": 10027.267945777625, "zona": "2.1", "desc": "RISERVA GENERALE: Aree a prevalente valore ambientale"}, {"fid": 445, "area": 6066.678391410453, "zona": "4.2", "desc": "ZONA DI PROMOZIONE ECONOMICA E SOCIALE: Aree interessate da rilevanti processi di antropizzazione dove non è ammessa la demolizione o la parziale ricostruzione"}]
  - `geonode:zone_lucretili` — Zonizzazione P.N.R. Monti Lucretili
    - campi: fid, the_geom, Zona, Sottozona, Denominaz, zone_lucretili
    - esempio: [{"fid": 1, "Zona": "D", "Sottozona": "D1", "Denominaz": "Nuclei urbani consolidati e aree urbanizzate"}, {"fid": 2, "Zona": "D", "Sottozona": "D1", "Denominaz": "Nuclei urbani consolidati e aree urbanizzate"}, {"fid": 3, "Zona": "C", "Sottozona": "C3", "Denominaz": "Zona di protezione degli altipiani e dei prati e pascoli d'altura"}]
  - `geonode:zoning_simbruini` — Zonizzazione P.N.R. Monti Simbruini
    - campi: fid, the_geom, ZONA, AREA, PERIMETER, TIPOLOGIA, area_1, zoning_simbruini
    - esempio: [{"fid": 1, "ZONA": "L6", "AREA": 6.929, "PERIMETER": 1178.31, "TIPOLOGIA": "Tutela storico-archeologica", "area_1": 69294.87326}, {"fid": 2, "ZONA": "L1", "AREA": 505.495, "PERIMETER": 14242.573, "TIPOLOGIA": "Tutela geomorfologica e paesistica", "area_1": 5054954.584}, {"fid": 3, "ZONA": "L1", "AREA": 624.701, "PERIMETER": 16993.334, "TIPOLOGIA": "Tutela geomorfologica e paesistica", "area_1": 6247008.928}]
  - `geonode:zoning_veio1` — Zonizzazione P.N.R. Veio
    - campi: fid, the_geom, zona, descrizion, zoning_veio1
    - esempio: [{"fid": 1269, "zona": "D4", "descrizion": "promozione economica e sociale - aree a trasformazione consolidata"}, {"fid": 1270, "zona": "D3", "descrizion": "promozione economica e sociale - valorizzazione e recupero del patrimonio edilizio agricolo, infrastrutture per la fruizione, aree da sottoporre a progetti recupero ambientale"}, {"fid": 1271, "zona": "D3", "descrizion": "promozione economica e sociale - valorizzazione e recupero del patrimonio edilizio agricolo, infrastrutture per la fruizione, aree da sottoporre a progetti recupero ambientale"}]
  - `geonode:zoning_aguzzano` — Zonizzazione P.R.U. Aguzzano
    - campi: fid, the_geom, zone, area, zoning_aguzzano
    - esempio: [{"fid": 1, "zone": "fruizione pubblica", "area": 4.63509742}, {"fid": 2, "zone": "riserva orientata", "area": 21.58383913}, {"fid": 3, "zone": "fruizione pubblica", "area": 33.17905451}]
  - `geonode:zoning_pineto0` — Zonizzazione P.R.U. Pineto
    - campi: fid, the_geom, zona_id, zona, area, zoning_pineto0
    - esempio: [{"fid": 14, "zona_id": "C", "zona": "Zona di fruizione pubblica", "area": "7.194569664705172"}, {"fid": 15, "zona_id": "A", "zona": "Riserva integrale", "area": "12.819944506815974"}, {"fid": 16, "zona_id": "C", "zona": "Zona di fruizione pubblica", "area": "2.4435046978825934"}]
  - `geonode:zoning_monte_mario` — Zonizzazione R.N.R Monte Mario
    - campi: the_geom, OBJECTID_1, ZONA, RISERVA, Shape_Leng, Shape_Area, OBJECTID, Descrizion, layer, path, zoning_monte_mario
    - esempio: [{"OBJECTID_1": 132, "ZONA": "D7", "RISERVA": "Monte Mario", "Shape_Leng": 204.586611196, "Shape_Area": 1446.86688762, "OBJECTID": 19, "Descrizion": "D7 - Attrezzature e servizi ricreativi e sportivi", "layer": "stralcio_monte_ciocci", "path": "D:/OneDrive - LAZIOcrea - Regione Lazio/Documenti - File di lavoro/Zonizzazione/Monte Mario/definitivi/stralcio_monte_ciocci.shp"}, {"OBJECTID_1": 133, "ZONA": "D6", "RISERVA": "Monte Mario", "Shape_Leng": 453.509346656, "Shape_Area": 8297.13051492, "OBJECTID": 18, "Descrizion": "D6 - Valorizzazione e recupero del patrimonio edilizio esistente al fine di incentivare le utilizzazioni agricole o con esse compatibili nonchÃ¨ le attrezzature e i servizi p
  - `geonode:tenuta_acquafredda0` — Zonizzazione R.N.R Tenuta di Acquafredda
    - campi: fid, the_geom, ZONA, DESCRIZ, tenuta_acquafredda0
    - esempio: [{"fid": 1, "ZONA": "D1", "DESCRIZ": "D1 - Zona di promozione economica e sociale - Attrezzature della riserva"}, {"fid": 2, "ZONA": "D1", "DESCRIZ": "D1 - Zona di promozione economica e sociale - Attrezzature della riserva"}, {"fid": 3, "ZONA": "B1", "DESCRIZ": "B1 - Riserva generale"}]
  - `geonode:zoning_insugherata0` — Zonizzazione R.N.R. Insugherata
    - campi: fid, the_geom, ZONA, DESCRIZ, area, zoning_insugherata0
    - esempio: [{"fid": 1, "ZONA": "A1", "DESCRIZ": "A1 - Riserva  integrale controllata", "area": 0.6955}, {"fid": 2, "ZONA": "A1", "DESCRIZ": "A1 - Riserva  integrale controllata", "area": 0.6804}, {"fid": 3, "ZONA": "A1", "DESCRIZ": "A1 - Riserva  integrale controllata", "area": 0.9084}]
  - `geonode:zoning_laghi_lungo_ripasottile` — Zonizzazione R.N.R. Laghi Lungo Ripasottile
    - campi: fid, the_geom, id, zona_piano, Descriz, note, zoning_laghi_lungo_ripasottile
    - esempio: [{"fid": 1077, "id": 1, "zona_piano": "B3", "Descriz": "Aree boscate residue, cespuglieti", "note": ""}, {"fid": 1078, "id": 2, "zona_piano": "C5", "Descriz": "Paesaggio dei rilievi interni e pendici acclivi", "note": ""}, {"fid": 1079, "id": 3, "zona_piano": "C3", "Descriz": "Paesaggio dell'agricoltura di transizione", "note": ""}]
  - `geonode:zoning_lago_posta_fibreno0` — Zonizzazione R.N.R. Lago di Posta Fibreno
    - campi: fid, the_geom, Zona, Descrizion, Area, zoning_lago_posta_fibreno0
    - esempio: [{"fid": 37, "Zona": "B2", "Descrizion": "Riserva generale", "Area": 0.0143}, {"fid": 40, "Zona": "B2", "Descrizion": "", "Area": 0.3077}, {"fid": 1, "Zona": "B2", "Descrizion": "Riserva generale", "Area": 2.8391}]
  - `geonode:zoning_montagne_duchessa0` — Zonizzazione R.N.R. Montagne della Duchessa
    - campi: fid, the_geom, Zona, Descr_1, area, zoning_montagne_duchessa0
    - esempio: [{"fid": 1, "Zona": "D1", "Descr_1": "Attrezzature di interesse pubblico per la fruizione della Riserva", "area": 8125.469219607}, {"fid": 2, "Zona": "C3", "Descr_1": "Aree agricole dei pianori ad agricoltura estensiva di interesse panoramico", "area": 57482.3482035091}, {"fid": 3, "Zona": "A", "Descr_1": "zona di tutela integrale", "area": 465813.900454091}]
  - `geonode:zoning_monte_catillo0` — Zonizzazione R.N.R. Monte Catillo
    - campi: fid, the_geom, id, zona, area, descriz, zoning_monte_catillo0
    - esempio: [{"fid": 1, "id": "20", "zona": "B", "area": 1138.039024, "descriz": ""}, {"fid": 2, "id": "1", "zona": "C", "area": 25.6209931, "descriz": ""}, {"fid": 3, "id": "2", "zona": "C", "area": 8.832803449, "descriz": ""}]
  - `geonode:zoning_nazzano_tevere_farfa` — Zonizzazione R.N.R. Nazzano Tevere-Farfa
    - campi: fid, the_geom, Id, ZONA_, zoning_nazzano_tevere_farfa
    - esempio: [{"fid": 1, "Id": 0, "ZONA_": "D5"}, {"fid": 2, "Id": 0, "ZONA_": "C1"}, {"fid": 3, "Id": 0, "ZONA_": "D4"}]

## umbria
- non raggiungibile: HTTPSConnectionPool(host='siat.regione.umbria.it', port=443): Max retries exceeded with url: /arcgis/rest/services?f=json (Caused by SSLError(SSLCertVerificationError(1, '[SSL: CERTIFICATE_VERIFY_FAIL

## campania
- non raggiungibile: HTTPSConnectionPool(host='sit2.regione.campania.it', port=443): Max retries exceeded with url: /geoserver/ows?service=WFS&request=GetCapabilities (Caused by NameResolutionError("HTTPSConnection(host='

## puglia_rest
- cartelle: Background, BaseMaps, Editing, Geoprocessing, Network, Operationals, Operationals2, Operationals3, Print, ServicesArcIMS, Utilities
- servizi: 0; urbanistici: 

## abruzzo
- non raggiungibile: HTTPConnectionPool(host='geoportale.regione.abruzzo.it', port=80): Read timed out. (read timeout=90)

## sicilia
- non raggiungibile: 404 Client Error: Not Found for url: https://map.sitr.regione.sicilia.it/geoserver/ows?service=WFS&request=GetCapabilities

## roma_capitale
- livelli totali: 228
- livelli urbanistici candidati: 4
  - `DIRGEN:ZoneUrbanistiche` — Zone Urbanistiche
    - campi: ZONA_URBANISTICA, DENOMINAZIONE, AREA, PERIMETRO, GEOMETRIA, MUNICIPIO, ZoneUrbanistiche
    - risposta non JSON: '<?xml version="1.0" encoding="UTF-8"?><ows:ExceptionReport xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:ows="http://www.opengis.net/ows/1.1" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
  - `DIPCR:ZonizzazioneAcustica` — Zonizzazione Acustica Aprile 2002
    - campi: OBJECTID, CLASSEDPCM, CLASS_ACUSTICA, MAX_DIURNO, MAX_NOTTURNO, MAX_DIURNO_ABS, MAX_NOTTURNO_ABS, GEOMETRIA, ZonizzazioneAcustica
    - esempio: [{"OBJECTID": 331, "CLASSEDPCM": 4, "CLASS_ACUSTICA": "CLASSE IV", "MAX_DIURNO": 60, "MAX_NOTTURNO": 50, "MAX_DIURNO_ABS": 65, "MAX_NOTTURNO_ABS": 55}, {"OBJECTID": 328, "CLASSEDPCM": 4, "CLASS_ACUSTICA": "CLASSE IV", "MAX_DIURNO": 60, "MAX_NOTTURNO": 50, "MAX_DIURNO_ABS": 65, "MAX_NOTTURNO_ABS": 55}, {"OBJECTID": 244, "CLASSEDPCM": 4, "CLASS_ACUSTICA": "CLASSE IV", "MAX_DIURNO": 60, "MAX_NOTTURNO": 50, "MAX_DIURNO_ABS": 65, "MAX_NOTTURNO_ABS": 55}]
  - `DIPPC:rc_zone_urbanistiche` — rc_zone_urbanistiche
    - campi: geom, zone_urbanistiche, denominazione, area, perimetero, id_pec, code_zu, municipi, gra, sup_ha, rc_zone_urbanistiche
    - risposta non JSON: '<?xml version="1.0" encoding="UTF-8"?><ows:ExceptionReport xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:ows="http://www.opengis.net/ows/1.1" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
  - `DIPAU:zone_urbanistiche_piano_servizi` — zone_urbanistiche_piano_servizi
    - campi: geom, cod_zona_urbanistica, nome_zona_urbanistica, tipo_zona_urbanistica, cod_municipio, area_mq, area_kmq, popolazione2021, totale_verde_servizi_mq, totale_verde_servizi_attuati_mq, totale_verde_servizi_attuati_percent, verde_servizi_mq_ab, dotazioni_programmate_mq, dotazioni_in_trasformazione_mq, dotazioni_dismesse_mq, attrezzature_interesse_comune_mq, verde_attrezzato_mq, istruzione_mq, attr_livello_urbano_mq, parcheggi_mq, mobilita_mq, dashboard_dotazione_vsl, dashboard_dotazione_servizi, zone_urbanistiche_piano_servizi
    - esempio: [{"cod_zona_urbanistica": "13D", "nome_zona_urbanistica": "Palocco", "tipo_zona_urbanistica": null, "cod_municipio": 10, "area_mq": 10275787.72, "area_kmq": 10.2758, "popolazione2021": 26858, "totale_verde_servizi_mq": 947749.08, "totale_verde_servizi_attuati_mq": 721848.24, "totale_verde_servizi_attuati_percent": 76.16, "verde_servizi_mq_ab": "26,88", "dotazioni_programmate_mq": "217808,45", "dotazioni_in_trasformazione_mq": "8092,39", "dotazioni_dismesse_mq": "2182,52", "attrezzature_interesse_comune_mq": "74899,94", "verde_attrezzato_mq": "562234,38", "istruzione_mq": "40873,40", "attr_livello_urbano_mq": null, "parcheggi_mq": "41658,00", "mobilita_mq": null, "dashboard_dotazione_vsl": "<

## milano
- non raggiungibile: HTTPSConnectionPool(host='geoportale.comune.milano.it', port=443): Max retries exceeded with url: /arcgis/rest/services?f=json (Caused by NameResolutionError("HTTPSConnection(host='geoportale.comune.m

## napoli
- non raggiungibile: HTTPSConnectionPool(host='sit.comune.napoli.it', port=443): Max retries exceeded with url: /geoserver/ows?service=WFS&request=GetCapabilities (Caused by SSLError(SSLCertVerificationError(1, '[SSL: CER

## cagliari
- non raggiungibile: HTTPSConnectionPool(host='webgis.comune.cagliari.it', port=443): Max retries exceeded with url: /geoserver/ows?service=WFS&request=GetCapabilities (Caused by NameResolutionError("HTTPSConnection(host=

