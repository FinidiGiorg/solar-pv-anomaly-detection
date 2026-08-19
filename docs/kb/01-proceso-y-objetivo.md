# Proceso y objetivo de negocio

> **Pega aquí** el contenido exportado desde Hermes sobre el negocio, las plantas y el proceso FV.  
> Mientras tanto, resumen mínimo del caso (alineado con `proyecto-objetivos.md`).

## Contexto

Compañía de generación solar fotovoltaica. Comportamientos anómalos en **2 plantas**. La subcontrata no identifica la causa. El equipo de data science debe analizar sensores y medidores **antes** de decidir si desplazar ingenieros.

## Objetivo

Intuir **dónde** pueden estar los problemas y si hace falta desplazamiento a campo.

## Palancas (orden causal)

1. **Irradiación** — recurso solar que llega a la planta.
2. **Estado de paneles** — convierten irradiación en **DC**.
3. **Eficiencia de inversores** — convierten **DC → AC** (lo que se vende).
4. **Medidores y sensores** — si fallan, perdemos trazabilidad y podemos confundir fallo real con fallo de dato.

## KPIs

| KPI | Unidad | Notas |
|---|---|---|
| Irradiación | Wh/m² | Energía en intervalo de 15 min (no confundir con W/m² instantáneo) |
| Temperatura ambiente / módulo | °C | Un sensor de cada tipo por planta |
| Potencia DC | kW | Instantánea por inversor |
| Potencia AC | kW | Instantánea por inversor |
| Eficiencia inversor | % | `AC / DC * 100` (crear en preparación) |

## Entidades en los datos

- Ventanas de **15 minutos**, ~**34 días** (may–jun 2020).
- **2 plantas**, **22 inversores** por planta.
- **1** sensor de irradiación, **1** de T ambiente y **1** de T módulo **por planta** (la irradiación se replica en cada fila de inversor en el tablón).

## Límite de granularidad

Sabemos si un **inversor** rinde mal; **no** sabemos qué array, panel o módulo lo causa.

---

## Espacio para Hermes

<!-- Copia debajo definiciones, glosario de negocio, criterios de desplazamiento, etc. -->
