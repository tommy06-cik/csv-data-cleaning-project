# CSV Data Cleaning Project

Python/Pandas project for cleaning messy CSV data, handling duplicates, inconsistent dates, missing values, formatting issues, and generating a clear cleaning report.

> Progetto portfolio — Data Cleaning con Python e pandas.

---

## Descrizione

Questo progetto simula un caso realistico di pulizia dati per un piccolo e-commerce italiano.

Il dataset contiene ordini di vendita con problemi tipici dei dati reali: righe duplicate, valori mancanti, date in formati diversi, campi testuali non uniformi, prezzi scritti con formati misti e quantità non valide.

Lo script Python legge il file CSV grezzo, applica una pipeline di pulizia con `pandas` e genera:

- un file CSV pulito;
- un report testuale con le statistiche principali;
- una struttura di progetto ordinata e riutilizzabile.

L’obiettivo è trasformare un file dati disordinato in un dataset più coerente, leggibile e pronto per analisi, report o controlli operativi.

---

## Obiettivo del progetto

Il progetto mostra come automatizzare una pulizia dati di base su un file CSV.

In particolare, il workflow permette di:

- leggere un file CSV sporco;
- individuare e rimuovere duplicati;
- normalizzare campi testuali;
- convertire date e valori numerici;
- gestire valori mancanti o non validi;
- calcolare una colonna derivata;
- esportare un file pulito;
- generare un report finale.

Questo tipo di automazione può essere utile per piccoli business, e-commerce, professionisti o team che lavorano spesso con export CSV/Excel da gestionali, CRM, piattaforme e-commerce o strumenti interni.

---

## Dataset usato

- **File di input:** `input/vendite_sporche.csv`
- **Righe totali:** 32, inclusi duplicati
- **Colonne:** 10

### Colonne presenti

```text
id_ordine
nome_cliente
email
data_ordine
prodotto
categoria
quantita
prezzo_unitario
citta
metodo_pagamento
```

### Significato delle colonne

```text
id_ordine          Identificativo dell'ordine
nome_cliente       Nome e cognome del cliente
email              Indirizzo email del cliente
data_ordine        Data dell'ordine
prodotto           Prodotto acquistato
categoria          Categoria del prodotto
quantita           Numero di pezzi ordinati
prezzo_unitario    Prezzo unitario del prodotto
citta              Città di consegna
metodo_pagamento   Metodo di pagamento utilizzato
```

---

## Problemi presenti nei dati

Il dataset contiene problemi inseriti volutamente per simulare un caso reale di data cleaning.

Esempi di problemi gestiti:

- righe duplicate;
- email mancanti;
- date in formati diversi;
- date non valide, come `32/13/2024` o `data_sconosciuta`;
- città scritte con maiuscole/minuscole incoerenti;
- spazi extra nei campi testuali;
- prezzi con virgola decimale europea, come `22,50`;
- nomi clienti non uniformi;
- categorie scritte in modo incoerente;
- metodi di pagamento non normalizzati;
- quantità vuote, pari a zero, negative o non numeriche.

---

## Pipeline di pulizia

Lo script principale è:

```text
script/pulisci_vendite.py
```

La pipeline esegue queste operazioni:

```text
1. Lettura del file CSV come testo
2. Conteggio delle righe iniziali
3. Rimozione delle righe duplicate
4. Pulizia degli spazi extra
5. Normalizzazione dei nomi cliente
6. Normalizzazione delle città
7. Standardizzazione delle categorie
8. Standardizzazione dei metodi di pagamento
9. Conversione delle date in formato standard
10. Gestione delle date non valide
11. Conversione dei prezzi in valori numerici
12. Conversione delle quantità in valori numerici validi
13. Calcolo della colonna totale_riga
14. Esportazione del CSV pulito
15. Generazione del report finale
```

---

## Workflow

```text
Messy CSV file
      ↓
Python/Pandas cleaning script
      ↓
Clean CSV output + TXT cleaning report
```

---

## Struttura del progetto

```text
csv-data-cleaning-project/
│
├── input/
│   └── vendite_sporche.csv
│
├── output/
│   ├── vendite_pulite.csv
│   └── report_pulizia.txt
│
├── script/
│   └── pulisci_vendite.py
│
├── README.md
├── requirements.txt
├── descrizione_servizio_freelance.md
└── fiverr_gig_english.md
```

---

## Installazione

Assicurati di avere Python installato.

Installa le dipendenze con:

```bash
pip install -r requirements.txt
```

La dipendenza principale è:

```text
pandas
```

---

## Esecuzione

Esegui lo script dalla cartella principale del progetto:

```bash
python script/pulisci_vendite.py
```

Importante: lo script usa percorsi relativi, quindi va eseguito dalla root del repository, non dalla cartella `script/`.

---

## Output generati

### File pulito

```text
output/vendite_pulite.csv
```

Il file pulito contiene:

- duplicati rimossi;
- campi testuali normalizzati;
- date convertite in formato standard;
- prezzi convertiti in numeri decimali;
- quantità convertite in numeri validi;
- colonna derivata `totale_riga`.

---

### Report di pulizia

```text
output/report_pulizia.txt
```

Il report contiene:

- numero di righe nel file originale;
- numero di duplicati rimossi;
- numero di righe nel file pulito;
- numero di email mancanti;
- numero di date non valide;
- numero di righe con totale non calcolabile;
- totale vendite calcolato.

---

## Esempio di report

```text
========================================
  REPORT PULIZIA DATI - vendite_sporche
========================================

RIGHE
  - Righe nel file originale : 32
  - Duplicati rimossi        : 2
  - Righe nel file pulito    : 30

PROBLEMI TROVATI
  - Email mancanti           : 6
  - Date non valide          : 2
  - Righe con totale_riga
    non calcolabile          : 6

RISULTATO
  - Totale vendite calcolato : € 1910.21

========================================
```

---

## Funzionalità principali

- Lettura file CSV con pandas
- Rimozione duplicati
- Pulizia spazi extra
- Normalizzazione testo
- Standardizzazione categorie
- Standardizzazione metodi di pagamento
- Parsing date
- Gestione date non valide
- Conversione prezzi con virgola europea
- Conversione quantità
- Calcolo `totale_riga`
- Esportazione CSV pulito
- Generazione report TXT

---

## Tecnologie usate

```text
Python
pandas
CSV
VS Code
```

---

## Competenze dimostrate

Questo progetto dimostra competenze pratiche in:

- Python data processing;
- data cleaning con pandas;
- gestione file CSV;
- normalizzazione di campi testuali;
- parsing di date;
- conversione numerica;
- gestione valori mancanti;
- generazione di report automatici;
- organizzazione di un progetto Python;
- creazione di workflow ripetibili per dati sporchi.

---

## Casi d'uso reali

Un progetto di questo tipo può essere utile per:

- pulire export da e-commerce;
- sistemare liste clienti;
- preparare CSV per analisi;
- rimuovere duplicati da dataset operativi;
- controllare dati prima dell’importazione in un gestionale;
- preparare report interni;
- automatizzare controlli ripetitivi su file Excel/CSV.

---

## Possibili miglioramenti futuri

- Aggiungere parametri da riga di comando;
- supportare file Excel `.xlsx`;
- esportare report in JSON o HTML;
- aggiungere grafici riepilogativi;
- gestire file più grandi con lettura a blocchi;
- aggiungere test automatici con `pytest`;
- usare fuzzy matching per categorie scritte in modo simile;
- creare una versione più configurabile per più tipi di dataset.

---

## Freelance Service

This project is an example of the type of Excel/CSV data cleaning work I can provide as a freelance service.

I can help with:

- messy Excel or CSV files;
- duplicate removal;
- inconsistent formatting;
- missing values;
- date and number conversion;
- simple cleaning reports.

Fiverr:

```text
https://www.fiverr.com/s/2K3r6gk
```

LinkedIn:

```text
www.linkedin.com/in/tommaso-virgilio-52383b410

```

---

## Status

Portfolio project completed and available as a working example.

---

Autore: Tommaso Data — progetto portfolio / template freelance.
