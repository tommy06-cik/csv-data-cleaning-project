import pandas as pd
import os
from datetime import datetime

# ─────────────────────────────────────────────
# 0. CONFIGURAZIONE PERCORSI
# ─────────────────────────────────────────────

FILE_INPUT  = "input/vendite_sporche.csv"
FILE_OUTPUT = "output/vendite_pulite.csv"
FILE_REPORT = "output/report_pulizia.txt"

# Crea la cartella output se non esiste
os.makedirs("output", exist_ok=True)


# ─────────────────────────────────────────────
# 1. LETTURA DEL FILE
# ─────────────────────────────────────────────

df = pd.read_csv(FILE_INPUT, dtype=str)  # legge tutto come testo per gestire i dati sporchi

righe_iniziali = len(df)
print(f"Righe lette: {righe_iniziali}")


# ─────────────────────────────────────────────
# 2. RIMOZIONE DUPLICATI
# ─────────────────────────────────────────────

df = df.drop_duplicates()

righe_dopo_duplicati = len(df)
duplicati_rimossi = righe_iniziali - righe_dopo_duplicati
print(f"Duplicati rimossi: {duplicati_rimossi}")


# ─────────────────────────────────────────────
# 3. PULIZIA SPAZI EXTRA (tutte le colonne testo)
# ─────────────────────────────────────────────

colonne_testo = ["nome_cliente", "email", "prodotto", "categoria",
                 "citta", "metodo_pagamento", "data_ordine",
                 "quantita", "prezzo_unitario"]

for col in colonne_testo:
    df[col] = df[col].str.strip()


# ─────────────────────────────────────────────
# 4. UNIFORMARE NOME CLIENTE E CITTÀ
# ─────────────────────────────────────────────

# .str.title() mette la prima lettera di ogni parola in maiuscolo
df["nome_cliente"] = df["nome_cliente"].str.title()
df["citta"]        = df["citta"].str.title()


# ─────────────────────────────────────────────
# 5. UNIFORMARE CATEGORIA
# ─────────────────────────────────────────────

# Mappa: tutto in minuscolo → valore corretto
mappa_categoria = {
    "elettronica": "Elettronica",
    "sport":       "Sport",
    "libri":       "Libri",
    "abbigliamento": "Abbigliamento",
}

df["categoria"] = df["categoria"].str.lower().map(mappa_categoria)


# ─────────────────────────────────────────────
# 6. UNIFORMARE METODO DI PAGAMENTO
# ─────────────────────────────────────────────

def normalizza_pagamento(valore):
    if pd.isna(valore):
        return None
    v = valore.lower().strip()
    if "paypal" in v:
        return "PayPal"
    if "bonifico" in v:
        return "Bonifico Bancario"
    if "carta" in v:
        return "Carta di Credito"
    return valore  # lascia invariato se non riconosciuto

df["metodo_pagamento"] = df["metodo_pagamento"].apply(normalizza_pagamento)


# ─────────────────────────────────────────────
# 7. CONVERTIRE DATE IN FORMATO YYYY-MM-DD
# ─────────────────────────────────────────────

def converti_data(valore):
    if pd.isna(valore) or str(valore).strip() == "":
        return None
    # Prova i formati più comuni presenti nel dataset
    formati = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d"]
    for fmt in formati:
        try:
            return datetime.strptime(str(valore).strip(), fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None  # data non riconosciuta → valore mancante

df["data_ordine_convertita"] = df["data_ordine"].apply(converti_data)

date_non_valide = df["data_ordine_convertita"].isna().sum()
df["data_ordine"] = df["data_ordine_convertita"]
df = df.drop(columns=["data_ordine_convertita"])

print(f"Date non valide: {date_non_valide}")


# ─────────────────────────────────────────────
# 8. CONVERTIRE PREZZO UNITARIO IN NUMERO
# ─────────────────────────────────────────────

def converti_prezzo(valore):
    if pd.isna(valore) or str(valore).strip() == "":
        return None
    # Sostituisce la virgola con il punto (formato europeo → decimale Python)
    v = str(valore).strip().replace(",", ".")
    try:
        return float(v)
    except ValueError:
        return None

df["prezzo_unitario"] = df["prezzo_unitario"].apply(converti_prezzo)


# ─────────────────────────────────────────────
# 9. CONVERTIRE QUANTITÀ IN NUMERO INTERO
# ─────────────────────────────────────────────

def converti_quantita(valore):
    if pd.isna(valore) or str(valore).strip() == "":
        return None
    try:
        n = int(float(str(valore).strip()))
        # Quantità zero o negativa non ha senso per una vendita
        return n if n > 0 else None
    except ValueError:
        return None  # testo non convertibile (es. "abc") → valore mancante

df["quantita"] = df["quantita"].apply(converti_quantita)


# ─────────────────────────────────────────────
# 10. NUOVA COLONNA: TOTALE RIGA
# ─────────────────────────────────────────────

df["totale_riga"] = df["quantita"] * df["prezzo_unitario"]


# ─────────────────────────────────────────────
# 11. STATISTICHE FINALI PER IL REPORT
# ─────────────────────────────────────────────

righe_finali     = len(df)
email_mancanti   = df["email"].isna().sum() + (df["email"] == "").sum()
totale_vendite   = df["totale_riga"].sum()
righe_incomplete = df[["quantita", "prezzo_unitario"]].isna().any(axis=1).sum()


# ─────────────────────────────────────────────
# 12. SALVATAGGIO CSV PULITO
# ─────────────────────────────────────────────

df.to_csv(FILE_OUTPUT, index=False)
print(f"File pulito salvato in: {FILE_OUTPUT}")


# ─────────────────────────────────────────────
# 13. SCRITTURA REPORT TESTUALE
# ─────────────────────────────────────────────

report = f"""
========================================
  REPORT PULIZIA DATI - vendite_sporche
  Generato il: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
========================================

RIGHE
  - Righe nel file originale : {righe_iniziali}
  - Duplicati rimossi        : {duplicati_rimossi}
  - Righe nel file pulito    : {righe_finali}

PROBLEMI TROVATI
  - Email mancanti           : {email_mancanti}
  - Date non valide          : {date_non_valide}
  - Righe con quantità/prezzo
    non validi (totale_riga
    non calcolabile)         : {righe_incomplete}

RISULTATO
  - Totale vendite calcolato : € {totale_vendite:.2f}

========================================
"""

with open(FILE_REPORT, "w", encoding="utf-8") as f:
    f.write(report)

print(report)
print(f"Report salvato in: {FILE_REPORT}")
