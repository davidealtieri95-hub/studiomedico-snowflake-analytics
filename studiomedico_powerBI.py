"""
Nome Script: studiomedico_powerBI.py
Descrizione: Questo script popola il database studiomedico.

Autore: Davide Altieri
Versione: 1.0
Data: 23/06/2026
Copyright: © Davide Altieri 2026
Licenza:  MIT
"""
import mysql.connector
import random

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Altieri3807"
)

cursor = conn.cursor()

# =========================
# RESET DATABASE (IMPORTANTE)
# =========================
cursor.execute("DROP DATABASE IF EXISTS snowflake_dw")
cursor.execute("CREATE DATABASE snowflake_dw")
cursor.execute("USE snowflake_dw")

# =========================
# DIM CITTA
# =========================
cursor.execute("""
CREATE TABLE dim_citta (
    id_citta INT AUTO_INCREMENT PRIMARY KEY,
    citta VARCHAR(50),
    regione VARCHAR(50)
)
""")

citta = [
    ("Roma","Lazio"),("Milano","Lombardia"),("Napoli","Campania"),
    ("Torino","Piemonte"),("Firenze","Toscana"),("Bologna","Emilia-Romagna"),
    ("Palermo","Sicilia"),("Genova","Liguria"),("Bari","Puglia"),
    ("Verona","Veneto")
]

cursor.executemany(
    "INSERT INTO dim_citta (citta, regione) VALUES (%s, %s)",
    citta
)

# =========================
# PAZIENTI REALI (NO DUPLICATI)
# =========================
cursor.execute("""
CREATE TABLE dim_paziente (
    id_paziente INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50),
    cognome VARCHAR(50),
    id_citta INT
)
""")

nomi = [
"Alessandro","Luca","Marco","Giovanni","Matteo","Andrea","Francesco","Davide",
"Simone","Gabriele","Federico","Paolo","Riccardo","Antonio","Stefano","Nicola",
"Giulia","Francesca","Martina","Chiara","Sara","Laura","Elena","Valentina",
"Anna","Sofia","Ilaria","Claudia","Roberta","Serena"
]

cognomi = [
"Rossi","Bianchi","Verdi","Ferrari","Esposito","Romano","Ricci","Gallo",
"Conti","De Luca","Costa","Bruno","Mancini","Lombardi","Moretti","Greco",
"Barbieri","Fontana","Marino","Rizzo"
]

pazienti_set = set()

while len(pazienti_set) < 200:
    nome = random.choice(nomi)
    cognome = random.choice(cognomi)
    citta_id = random.randint(1, 10)

    pazienti_set.add((nome, cognome, citta_id))

pazienti = list(pazienti_set)

cursor.executemany(
    "INSERT INTO dim_paziente (nome, cognome, id_citta) VALUES (%s, %s, %s)",
    pazienti
)

# =========================
# SPECIALIZZAZIONI
# =========================
cursor.execute("""
CREATE TABLE dim_specializzazione (
    id_specializzazione INT AUTO_INCREMENT PRIMARY KEY,
    nome_specializzazione VARCHAR(50)
)
""")

spec = [
    ("Cardiologia",),("Dermatologia",),("Ortopedia",),
    ("Neurologia",),("Pediatria",),("Oculistica",),
    ("Odontoiatria",),("Psichiatria",)
]

cursor.executemany(
    "INSERT INTO dim_specializzazione (nome_specializzazione) VALUES (%s)",
    spec
)

# =========================
# MEDICI REALI
# =========================
cursor.execute("""
CREATE TABLE dim_medico (
    id_medico INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50),
    id_specializzazione INT
)
""")

medici = [
    ("Dr. Marco Rossi",1),("Dott.ssa Laura Bianchi",2),
    ("Dr. Giovanni Verdi",3),("Dr.ssa Anna Ferrari",4),
    ("Dr. Luca Esposito",5),("Dott.ssa Chiara Romano",6),
    ("Dr. Paolo Gallo",7),("Dr.ssa Martina Conti",8),
    ("Dr. Andrea De Luca",1),("Dr.ssa Francesca Moretti",2),
    ("Dr. Simone Ricci",3),("Dr.ssa Elena Russo",4),
    ("Dr. Matteo Romano",5),("Dr.ssa Sara Greco",6),
    ("Dr. Davide Conti",7),("Dr.ssa Giulia Marino",8)
]

cursor.executemany(
    "INSERT INTO dim_medico (nome, id_specializzazione) VALUES (%s, %s)",
    medici
)

# =========================
# TEMPO (1 ANNO)
# =========================
cursor.execute("""
CREATE TABLE dim_tempo (
    id_tempo INT AUTO_INCREMENT PRIMARY KEY,
    giorno INT,
    mese INT,
    anno INT
)
""")

tempo = []
for mese in range(1, 13):
    for giorno in range(1, 29):
        tempo.append((giorno, mese, 2024))

cursor.executemany(
    "INSERT INTO dim_tempo (giorno, mese, anno) VALUES (%s, %s, %s)",
    tempo
)

# =========================
# FACT FATTURE (3000 RECORD)
# =========================
cursor.execute("""
CREATE TABLE fact_fatture (
    id_fattura INT AUTO_INCREMENT PRIMARY KEY,
    id_paziente INT,
    id_medico INT,
    id_tempo INT,
    importo DECIMAL(10,2)
)
""")

fatture = [
    (
        random.randint(1, 200),
        random.randint(1, 16),
        random.randint(1, len(tempo)),
        round(random.uniform(50, 500), 2)
    )
    for _ in range(3000)
]

cursor.executemany(
    "INSERT INTO fact_fatture (id_paziente, id_medico, id_tempo, importo) VALUES (%s, %s, %s, %s)",
    fatture
)

conn.commit()
cursor.close()
conn.close()

print("✅ DATA WAREHOUSE SNOWFLAKE COMPLETO CREATO!")