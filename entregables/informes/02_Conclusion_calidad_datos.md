# Conclusión — Calidad de datos (análisis Auto)

**Fuentes:** CSV brutos de generación y sensores, P1 y P2.  
**Periodo:** 15/05/2020 → 17/06/2020 (34 días).  
**Notebook:** `Notebooks/05_Calidad_datos/01_Calidad_datos_ANALISIS.ipynb`

---

## Veredicto en una frase

Los datos **sirven para diagnosticar**, pero hay que tratar tres defectos antes de comparar plantas o mandar un equipo a campo: **huecos en P1**, **cuatro inversores incompletos en P2**, y **escala errónea de DC en P1**.

---

## Qué está bien

| Check | Resultado |
|---|---|
| Mismo periodo en los 4 ficheros | Sí, 34 días |
| Nulos | 0 |
| Duplicados de clave | 0 |
| Irradiación de noche | ≈ 0 (sensor OK) |
| Temperaturas imposibles | 0 |
| AC > 110% de DC | 0 casos |

---

## Problemas encontrados

### 1. Huecos temporales en Planta 1 (generación + sensores)
Días críticos: **20, 21 y 29 de mayo**.  
Ejemplo sensores: el 21-may solo ~68 de 96 slots.  
Patrón: fallo de **logging de planta**, no de un inversor concreto (todos los inversores de P1 tienen cobertura parecida ~95–96%).

### 2. Cuatro inversores “cojos” en Planta 2
Cobertura ~**72%** frente a ~99% del resto:
- `mqwcsP2rE7J0TFp`
- `IQ2d7wF4YD8zU1Q`
- `xMbIugepa2P7lBB`
- `NgDl19wMapZy17u`

Esto **puede ser la anomalía**, no solo un problema de calidad. No rellenar.

### 3. Escala de `potencia_dc_kw` en P1
Con AC > 1 kW, la mediana de DC en P1 es ~**12×** la de P2.  
Hipótesis: **corrimiento decimal** → dividir DC de P1 entre **10** antes de comparar.  
Sin esa corrección, cualquier “P1 genera mucho más DC” es un artefacto.

---

## Qué haría / no haría

**Hacer**
- Corregir DC de P1 (/10).
- Analizar por separado huecos de P1 (días) vs huecos de P2 (equipos).
- Usar los 4 inversores incompletos de P2 como candidatos prioritarios.

**No hacer**
- Rellenar gaps a ciegas (interpolación) y luego “descubrir” que todo está bien.
- Comparar totales de DC entre plantas sin corregir escala.
- Echar la culpa al piranómetro o al termómetro (ya descartados en el bloque de irradiación).

---

## Mensaje al cliente

> La instrumentación meteorológica es usable. La calidad general permite el diagnóstico. El foco operativo debe ir a: (1) por qué P1 pierde tramos enteros en tres días, (2) por qué cuatro inversores de P2 fallan en telemetría, y (3) corregir la escala de corriente continua de P1 antes de cualquier comparación de rendimiento.
