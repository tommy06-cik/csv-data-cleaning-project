# Pulizia dati vendite e-commerce con Python

Progetto portfolio — Data Cleaning con pandas

---

## 1. Descrizione del progetto

Questo progetto simula un caso reale di pulizia dati per un piccolo e-commerce italiano.
Il dataset contiene 30 righe di ordini di vendita con numerosi problemi tipici dei dati reali:
duplicati, formati inconsistenti, valori mancanti e dati non validi.

Lo script Python legge il file grezzo, applica una serie di operazioni di pulizia e produce
un dataset corretto insieme a un report testuale con le statistiche dell'intervento.

---

## 2. Obiettivo

Trasformare un file CSV "sporco" e non affidabile in un dataset pulito, coerente e
pronto per essere analizzato o caricato in un database.

---

## 3. Dataset usato

- **File di input:** `input/vendite_sporche.csv`
- **Righe totali:** 32 (inclusi duplicati)
- **Colonne:** 10

| Colonna | Descrizione |
| --- | --- |
| `id_ordine` | Identificativo univoco dell'ordine |
| `nome_cliente` | Nome e cognome del cliente |
| `email` | Indirizzo email (alcuni mancanti) |
| `data_ordine` | Data dell'ordine (formati misti) |
| `prodotto` | Nome del prodotto acquistato |
| `categoria` | Categoria merceologica |
| `quantita` | Numero di pezzi ordinati |
| `prezzo_unitario` | Prezzo per singolo pezzo |
| `citta` | Città di consegna |
| `metodo_pagamento` | Metodo di pagamento usato |

---

## 4. Problemi presenti nei dati

I problemi sono stati inseriti volutamente per simulare un dataset reale:

- **Righe duplicate** — stessi ordini ripetuti più volte
- **Email mancanti** — campo vuoto in alcune righe
- **Date in formati diversi** — `2024-01-15`, `15/01/2024`, `15-01-2024`, `2024/01/15`
- **Date non valide** — valori come `32/13/2024` o `data_sconosciuta`
- **Città non uniformi** — maiuscolo, minuscolo, spazi extra (`TORINO`, `torino`, ` torino `)
- **Prezzi con virgola decimale** — `22,50` invece di `22.50`
- **Nomi clienti non uniformi** — `giulia bianchi`, `GIULIA BIANCHI`
- **Categorie incoerenti** — `Sport`, `sport`, `SPORT`
- **Metodi di pagamento incoerenti** — `paypal`, `PayPal`, `Paypal`
- **Quantità non valide** — valori zero, vuoti o testo (`abc`)

---

## 5. Operazioni di pulizia eseguite

Lo script `script/pulisci_vendite.py` esegue nell'ordine:

1. Lettura del CSV con tutti i campi come testo
2. Conteggio righe iniziali
3. Rimozione righe completamente duplicate
4. Rimozione spazi extra da tutte le colonne testuali
5. Uniformazione di `nome_cliente` e `citta` con iniziali maiuscole
6. Standardizzazione di `categoria` tramite dizionario di mapping
7. Standardizzazione di `metodo_pagamento` tramite funzione di normalizzazione
8. Conversione di `data_ordine` in formato `YYYY-MM-DD` (date non riconosciute → valore mancante)
9. Conversione di `prezzo_unitario` in numero decimale (gestione virgola europea)
10. Conversione di `quantita` in numero intero (valori zero, negativi o non numerici → valore mancante)
11. Calcolo colonna derivata `totale_riga = quantita × prezzo_unitario`
12. Raccolta statistiche finali e scrittura del report

---

## 6. Struttura delle cartelle

```text
progetto_1_pulizia_csv/
│
├── input/
│   └── vendite_sporche.csv       # Dataset originale con i dati sporchi
│
├── output/
│   ├── vendite_pulite.csv        # Dataset pulito e pronto all'uso
│   └── report_pulizia.txt        # Report testuale con le statistiche
│
├── script/
│   └── pulisci_vendite.py        # Script Python di pulizia
│
├── README.md                     # Questo file
└── requirements.txt              # Dipendenze Python
```

---

## 7. Come installare le dipendenze

Assicurati di avere Python installato, poi esegui:

```bash
pip install -r requirements.txt
```

La sola dipendenza esterna è `pandas`.

---

## 8. Come eseguire lo script

Apri il terminale, entra nella cartella del progetto ed esegui lo script:

```bash
cd progetto_1_pulizia_csv
python script/pulisci_vendite.py
```

> Lo script usa percorsi relativi: va eseguito **dalla cartella** `progetto_1_pulizia_csv/`,
> non dalla cartella superiore.

La cartella `output/` viene creata automaticamente se non esiste.

---

## 9. Output generati

### `output/vendite_pulite.csv`

Dataset ripulito con:

- nessun duplicato
- colonne testuali uniformate
- date in formato standard `YYYY-MM-DD`
- prezzi come numeri decimali
- quantità come numeri interi
- colonna aggiuntiva `totale_riga`

### `output/report_pulizia.txt`

Report testuale con:

- numero di righe nel file originale
- numero di duplicati rimossi
- numero di righe nel file pulito
- numero di email mancanti
- numero di date non valide
- numero di righe con `totale_riga` non calcolabile
- totale vendite complessivo in euro

---

## 10. Risultati del report

Esempio di output ottenuto eseguendo lo script sul dataset fornito:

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

## 11. Competenze dimostrate

| Area | Dettaglio |
| --- | --- |
| **Python base** | Funzioni, cicli, condizioni, gestione file |
| **pandas** | Lettura CSV, pulizia colonne, apply, mapping, conversioni di tipo |
| **Data cleaning** | Gestione duplicati, valori mancanti, formati inconsistenti |
| **Gestione CSV** | Parsing robusto, gestione separatori e virgola decimale europea |
| **Report automatico** | Generazione di un file di testo con statistiche a fine elaborazione |
| **Organizzazione progetto** | Struttura cartelle input/output/script, percorsi relativi, requirements |

---

## 12. Possibili miglioramenti futuri

- Aggiungere un'interfaccia a riga di comando per passare file di input diversi
- Esportare il report anche in formato `.json` o `.html`
- Aggiungere grafici con `matplotlib` o `seaborn` per visualizzare i dati puliti
- Gestire file di grandi dimensioni con lettura a blocchi (`chunksize`)
- Integrare test automatici con `pytest` per verificare ogni fase della pulizia
- Sostituire il mapping manuale delle categorie con un algoritmo di fuzzy matching

---

Progetto realizzato come parte di un portfolio di data analysis — ITS Big Data Analyst
