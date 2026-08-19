# Índice de conocimiento — Caso 2 FV

**Objetivo de negocio:** detectar si hay que desplazar ingenieros a las plantas, usando datos de sensores y medidores.

**Cadena del proceso (orden de análisis):**

`Irradiación → DC (paneles) → AC (inversores) → fiabilidad del dato`

---

## KB interna (`docs/kb/`)

1. [01-proceso-y-objetivo.md](./01-proceso-y-objetivo.md)
2. [02-diccionario-y-unidades.md](./02-diccionario-y-unidades.md)
3. [03-preguntas-semilla.md](./03-preguntas-semilla.md)
4. [04-convenciones-calidad-datos.md](./04-convenciones-calidad-datos.md)
5. [hermes/](./hermes/) — material importado desde Hermes

---

## Repo (referencia)

| Ruta | Uso |
|---|---|
| `proyecto-objetivos.md` | Diseño del proyecto y preguntas semilla (fuente oficial del caso) |
| `diccionario.md` | Definición de columnas CSV |
| `informe_calidad_datos.md` | Calidad de datos (versión previa) |
| `Notebooks/00_Diseño del proyecto.ipynb` | Diseño en notebook |
| `Notebooks/04_Preguntas_semilla/` | Un notebook por bloque de preguntas |
| `Notebooks/05_Calidad_datos/` | Calidad de datos (blanco + análisis) |
| `entregables/informes/` | Informes para cliente |

---

## Notebooks por bloque

| Bloque | Notebook |
|---|---|
| Irradiación | `Notebooks/04_Preguntas_semilla/01_Irradiacion.ipynb` |
| Plantas | `02_Plantas.ipynb` |
| Generación DC | `03_Generacion_DC.ipynb` |
| Generación AC | `04_Generacion_AC.ipynb` |
| Medidores y sensores | `05_Medidores_y_sensores.ipynb` |
| Síntesis | `06_Sintesis_agregada.ipynb` |

---

## Antes de analizar

Leer siempre:

1. Este índice
2. `04-convenciones-calidad-datos.md`
3. El bloque de preguntas que corresponda
