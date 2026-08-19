---
name: caso2-analisis-fv
description: Analiza el Caso 2 de plantas fotovoltaicas (irradiación, DC, AC, calidad de datos, informes cliente). Usa la base de conocimiento en docs/kb/, los notebooks 04_Preguntas_semilla y 05_Calidad_datos, y las convenciones del proyecto. Invocar cuando el usuario trabaje en este caso, preguntas semilla, sensores, inversores, o informes para negocio.
---

# Caso 2 — Análisis plantas fotovoltaicas

## Antes de actuar

1. Leer `docs/kb/00-indice.md`.
2. Leer `docs/kb/04-convenciones-calidad-datos.md`.
3. Si hay material en `docs/kb/hermes/`, leer el fichero relevante.
4. Abrir el notebook del bloque correspondiente (ver `docs/kb/03-preguntas-semilla.md`).

## Cadena de análisis

`Irradiación → DC → AC → fiabilidad del dato`

No concluir fallo de producción si el problema es solo meteorología o sensor térmico incoherente.

## Convenciones obligatorias

- Responder en **español de España**.
- **DC planta 1:** dividir `potencia_dc_kw` entre **10** antes de comparar con P2.
- **Irradiación agregada:** deduplicar capa meteo (1 sensor/planta/timestamp).
- **No rellenar** huecos temporales sin criterio; los gaps pueden ser la anomalía.
- Informes cliente: lenguaje claro, conclusión primero, sin jerga innecesaria.

## Notebooks

| Tarea | Ruta |
|---|---|
| Preguntas por bloque | `Notebooks/04_Preguntas_semilla/` |
| Utilidades carga | `Notebooks/04_Preguntas_semilla/_utilidades.py` |
| Calidad datos | `Notebooks/05_Calidad_datos/` |
| Importación / tablón | `Notebooks/01_ImportacionDatos.ipynb`, `02_PreparacionVariables.ipynb` |

## Entregables

- Informes Markdown en `entregables/informes/`.
- Conclusión ejecutiva: ¿desplazar ingenieros? ¿dónde (planta/inversor)?

## Flujo típico por bloque

1. Cargar datos (`cargar_datos()` o CSV brutos si es calidad).
2. Responder **cada pregunta semilla** del bloque con gráfico + número.
3. Redactar hallazgos en celda markdown del notebook.
4. Si el usuario pide informe cliente, crear/actualizar en `entregables/informes/`.

## Inversores P2 con baja cobertura (prioridad)

`mqwcsP2rE7J0TFp`, `IQ2d7wF4YD8zU1Q`, `xMbIugepa2P7lBB`, `NgDl19wMapZy17u`

## Días P1 con huecos fuertes

20, 21 y 29 de mayo de 2020
