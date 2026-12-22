# 🏥 Studio Medico Analytics - End-to-End Snowflake Data Warehouse

Un progetto completo di Data Analytics che simula la gestione ingegneristica e l'analisi dei ricavi di uno Studio Medico multi-specialistico su scala nazionale. Il progetto copre l'intero ciclo del dato: dalla generazione ed ETL in Python, alla modellazione in uno schema a Fiocco di Neve (Snowflake Schema), fino alla visualizzazione di metriche di business avanzate in Power BI.

---

## 🏗️ Architettura del Progetto & Data Modeling

Il progetto implementa un'architettura di **Data Warehouse a Fiocco di Neve (Snowflake Schema)** per ridurre la ridondanza dei dati e ottimizzare la normalizzazione. 

L'infrastruttura è composta da una tabella dei fatti centrale e dimensioni collegate:
*   **Fact Table:** `fact_fatture` (3.000 record contenenti transazioni, importi e chiavi esterne).
*   **Dimensioni Normalizzate:**
    *   `dim_paziente` ➡️ collegata a `dim_citta` (Normalizzazione Geografica: Città e Regioni).
    *   `dim_medico` ➡️ collegata a `dim_specializzazione` (Normalizzazione Competenze).
    *   `dim_tempo` (Dimensione temporale per analisi storica).

---

## 🛠️ Stack Tecnologico Utilizzato

*   **Python (v3.x):** Utilizzato per l'architettura ETL e la simulazione avanzata dei dati. Implementato l'uso di strutture `set()` per garantire l'unicità dei record dei pazienti ed `executemany()` per ottimizzare le performance di inserimento (Bulk Insert).
*   **SQL (MySQL / Snowflake logic):** Progettazione del database relazionale, vincoli di integrità referenziale (Primary e Foreign Keys).
*   **Power BI Desktop:** Modellazione del data-model, implementazione delle metriche di business in DAX e design della dashboard.

---

## 📊 Dashboard & Business Insights

La dashboard di Power BI è strutturata su due livelli di analisi macro/micro:

### 1. Overview Ricavi & Performance Specializzazioni
Analisi approfondita dell'andamento dei ricavi distribuiti su base geografica (Regioni) e temporale (orizzonte di 3 anni: 2024, 2025, 2026).
*   **KPI Monitorati:** Media ricavi per regione, ricavo medio per specializzazione e picchi massimi di fatturazione.
*   **Evidenze di Business:** Monitoraggio delle specializzazioni leader (Cardiologia, Dermatologia, Oculistica, Ortopedia) per ottimizzare l'allocazione delle risorse mediche nelle diverse regioni.

![Overview Dashboard](dashboard_overview.jpg)

### 2. Deep Dive Pazienti & Segmentazione DAX
Analisi focalizzata sulla fidelizzazione dei pazienti e sul monitoraggio delle performance dei singoli medici tramite metriche DAX avanzate.
*   **Ranking Dinamico:** Classifica automatica dei pazienti più remunerativi (`RankPazienti`).
*   **Segmentazione Clientela:** Algoritmo DAX per la categorizzazione dei pazienti in fasce di spesa (`Fascia` e `StatoClienteTop`) per campagne di marketing sanitario mirate.

![Pazienti Dashboard](dashboard_pazienti.jpg)

---

## 🚀 Come Eseguire il Progetto

1.  Esegui lo script Python per resettare e popolare il Data Warehouse locale:
    ```bash
    python studiomedico_powerBI.py
    ```'
2.  Apri il file `snowflake_dw_esame.pbix` in Power BI Desktop per esplorare i grafici interattivi e il modello dati.
