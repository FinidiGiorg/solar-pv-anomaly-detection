# Solar PV Plants — Anomaly Detection

**Business analytics case:** detect operational anomalies in two solar photovoltaic plants and decide whether to dispatch field engineers.

---

## 📊 Dashboard — Start here

> Open **[`entregables/cuadro_mando_fv.html`](entregables/cuadro_mando_fv.html)** in your browser for the full interactive results: KPIs, findings per analysis block, inverter ranking and recommended action plan.

---

## Problem

The maintenance subcontractor cannot identify the cause of abnormal behaviour in Plants P1 and P2. The data science team analyses sensor and meter data to locate the problem and decide whether an on-site visit is justified.

## Verdict (summary)

| Question | Answer |
|----------|--------|
| Sufficient irradiation? | ✔ P1: 21.4, P2: 22.3 Wh/m²/day — resource OK |
| DC responds to sun? | P1 ✔ (r=0.99) · **P2 ✘ — 3,758 zero-DC events during daylight** |
| AC follows DC? | ✔ Both plants · efficiency ~97.7% · r(DC,AC)=1.00 |
| Reliable data? | Usable — P1 logging gaps 20/21/29-May; 4 P2 inverters at 72% coverage |

**→ Dispatch engineers to Plant P2 only.** The problem is on the DC side (panels, strings or MPPT). The DC→AC conversion is healthy in both plants.

**Top inverters to inspect (P2):** `LYwnQax7tkwH5Cb` (26.2%), `Et9kgGMDl729KT4` (25.7%), `Quc1TzYxW2pYoWX` (23.5%), `rrq4fwE8jgrTyWY` (22.0%) — percentage of daylight slots with DC=0.

## Dataset

| File | Description |
|------|-------------|
| `Datos/brutos/Planta1_Generacion.csv` | 15-min generation data (DC, AC, daily energy) — 22 inverters |
| `Datos/brutos/Planta2_Generacion.csv` | Same for Plant 2 |
| `Datos/brutos/Planta1_Sensores.csv` | Weather sensor data (irradiation, ambient & module temp.) |
| `Datos/brutos/Planta2_Sensores.csv` | Same for Plant 2 |

Period: **15 May 2020 → 17 June 2020 (34 days)**, 15-min intervals · 136,472 rows.  
Source: [Kaggle — Solar Power Generation Data](https://www.kaggle.com/datasets/anikannal/solar-power-generation-data).

## Notebooks

```
Notebooks/
├── 00_Diseño del proyecto.ipynb          # Business design: KPIs, entities, seed questions
├── 01_ImportacionDatos.ipynb             # Load, clean, merge, export tablón
├── 02_PreparacionVariables.ipynb         # Feature engineering (efficiency, time vars)
├── 03_AnalisisInsights.ipynb             # EDA: captación, inverter failures
└── 04_Preguntas_semilla/
    ├── 01_Irradiacion.ipynb              # Solar resource & sensor validation
    ├── 02_Plantas.ipynb                  # Plant-level comparison
    ├── 03_Generacion_DC.ipynb            # DC generation — correlation & failures
    ├── 04_Generacion_AC.ipynb            # AC generation — inverter efficiency
    ├── 05_Medidores_y_sensores.ipynb     # Data quality & sensor reliability
    └── 06_Sintesis_agregada.ipynb        # Executive decision: deploy engineers?

05_Calidad_datos/
    ├── 00_Calidad_datos_EN_BLANCO.ipynb  # Template for the student
    └── 01_Calidad_datos_ANALISIS.ipynb   # Filled analysis

entregables/
└── cuadro_mando_fv.html                  # ← Interactive dashboard (open this first)
```

## Stack

Python · pandas · NumPy · Matplotlib · Seaborn · Jupyter

## Setup

```bash
pip install pandas numpy matplotlib seaborn jupyter
# CSVs are already in Datos/brutos/
# Run notebooks starting from 01_ImportacionDatos.ipynb
```
