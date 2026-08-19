# Base de conocimiento — Caso 2 (plantas fotovoltaicas)

Carpeta para documentos que alimentan a los agentes de Cursor. Pega aquí lo que exportes desde Hermes u otras fuentes.

## Cómo usarla

1. Añade o actualiza Markdown en `docs/kb/` (o en `docs/kb/hermes/`).
2. En el chat de Cursor: `@docs/kb/00-indice.md` o el fichero concreto.
3. Pide explícitamente el skill: *"usa el skill caso2-analisis-fv"*.

## Estructura

| Fichero | Contenido |
|---|---|
| [00-indice.md](./00-indice.md) | Mapa de toda la KB y enlaces al repo |
| [01-proceso-y-objetivo.md](./01-proceso-y-objetivo.md) | Negocio, palancas, KPIs (rellenar desde Hermes) |
| [02-diccionario-y-unidades.md](./02-diccionario-y-unidades.md) | Variables, unidades, trampas (Wh/m² vs W/m²…) |
| [03-preguntas-semilla.md](./03-preguntas-semilla.md) | Bloques de análisis del diseño del proyecto |
| [04-convenciones-calidad-datos.md](./04-convenciones-calidad-datos.md) | Reglas ya descubiertas en el caso (DC P1, gaps…) |
| [hermes/](./hermes/) | Exports crudos desde Hermes (uno o varios `.md`) |

## Documentos del repo (fuera de kb/)

También son parte de la KB y están referenciados en el índice:

- `proyecto-objetivos.md` (raíz)
- `diccionario.md` (raíz)
- `informe_calidad_datos.md` (raíz)
- `entregables/informes/` (conclusiones por bloque)
