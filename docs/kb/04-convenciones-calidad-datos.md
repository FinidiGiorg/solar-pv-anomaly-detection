# Convenciones de calidad de datos (caso 2)

Hallazgos ya validados en el análisis. **Aplicar siempre** antes de comparar plantas o concluir anomalías de producción.

## Reglas de oro

1. **No rellenar gaps** a ciegas (interpolación masiva). Los huecos pueden ser la señal operativa.
2. **Corregir DC de P1:** `potencia_dc_kw / 10` (corrimiento decimal ~12× vs P2 en carga).
3. **Irradiación en agregados:** usar capa meteo (1 registro por planta y timestamp).
4. **Eficiencia:** calcular solo con `DC > 0`; si `DC = 0`, la fórmula del caso devuelve 100% (artefacto).

## Cobertura conocida

### Planta 1

- Huecos fuertes **20, 21 y 29 mayo 2020** (generación **y** sensores).
- Inversores con cobertura homogénea (~95–96%): fallo de **logging de planta**, no de un solo inversor.

### Planta 2

- Sensores: casi completos (~96 slots/día).
- Generación: **4 inversores ~72%** cobertura (resto ~99%):
  - `mqwcsP2rE7J0TFp`
  - `IQ2d7wF4YD8zU1Q`
  - `xMbIugepa2P7lBB`
  - `NgDl19wMapZy17u`

## Integridad

- Nulos y duplicados de clave: **0** en CSV brutos revisados.
- Irradiación nocturna ≈ **0**; temperaturas en rango físico.
- Sensores térmicos: patrón coherente (ΔT positivo con sol, negativo sin sol) → **no descartar termómetros** sin prueba fuerte.

## Notebooks de referencia

- Calidad: `Notebooks/05_Calidad_datos/`
- Informe: `entregables/informes/02_Conclusion_calidad_datos.md`
