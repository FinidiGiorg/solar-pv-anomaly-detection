# Diccionario y unidades

> Complementa `diccionario.md` (raíz del repo). Pega aquí ampliaciones desde Hermes.

## Ficheros brutos

| Fichero | Contenido |
|---|---|
| `Datos/brutos/Planta1_Generacion.csv` | DC, AC, energía por inversor |
| `Datos/brutos/Planta2_Generacion.csv` | Idem P2 |
| `Datos/brutos/Planta1_Sensores.csv` | Irradiación, temperaturas |
| `Datos/brutos/Planta2_Sensores.csv` | Idem P2 |

## Columnas clave

| Campo | Significado |
|---|---|
| `fecha_hora` | Timestamp; muestreo cada **15 min** |
| `id_planta` | En brutos numérico; en tablón `p1` / `p2` |
| `id_inversor` | Medidor de generación |
| `irradiacion_wh_m2` | **Irradiación** acumulada en el intervalo (Wh/m²) |
| `potencia_dc_kw` / `potencia_ac_kw` | Potencia **instantánea** (kW) |
| `energia_diaria_kwh` | Acumulado del día (se reinicia) |
| `energia_total_kwh` | Acumulado histórico del inversor |

## Trampas habituales

- **Irradiación vs irradiancia:** este dataset trae **irradiación** (Wh/m² en 15 min).
- **Potencia vs energía:** kW instantáneo ≠ kWh acumulado.
- **Capa meteo:** para totales de irradiación, deduplicar por `(id_planta, fecha_hora)` — no sumar por inversor.
- **DC planta 1:** en bruto puede ir ~10× respecto a P2 → **dividir `potencia_dc_kw` entre 10** antes de comparar.

---

## Espacio para Hermes

<!-- Umbrales, NOCT, criterios de alarma, etc. -->
