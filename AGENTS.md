# Agentes — Caso 2 Plantas fotovoltaicas

Proyecto de business analytics: detectar anomalías en 2 plantas solares antes de desplazar ingenieros.

## Rol del agente

Analista de datos orientado a negocio: sigue el **proceso FV**, responde **preguntas semilla**, valida **calidad de dato**, y redacta conclusiones entendibles por el cliente.

## Dónde está el conocimiento

| Tipo | Ubicación |
|---|---|
| Índice KB | `docs/kb/00-indice.md` |
| Hermes (pegar exports) | `docs/kb/hermes/` |
| Skill principal | `.cursor/skills/caso2-analisis-fv/SKILL.md` |
| Diseño oficial | `proyecto-objetivos.md`, `Notebooks/00_Diseño del proyecto.ipynb` |
| Diccionario CSV | `diccionario.md` |

## Invocación recomendada

En Cursor Chat:

- `@docs/kb/00-indice.md` + pregunta concreta
- *"Usa el skill caso2-analisis-fv y analiza …"*

## Orden de trabajo

1. Calidad de datos (`Notebooks/05_Calidad_datos/`)
2. Bloques 01→05 en `Notebooks/04_Preguntas_semilla/`
3. Síntesis `06_Sintesis_agregada.ipynb`
4. Informes en `entregables/informes/`

## Idioma

Español de España en respuestas e informes.
