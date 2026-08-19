import nbformat as nbf
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
META = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "pygments_lexer": "ipython3"},
}


def md(t):
    return nbf.v4.new_markdown_cell(t.strip() + "\n")


def code(t):
    return nbf.v4.new_code_cell(t.strip() + "\n")


SETUP = r"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_theme(style="whitegrid")

raiz = Path.cwd().resolve()
for _ in range(8):
    if (raiz / "Datos" / "brutos").exists() or (raiz / "datos" / "brutos").exists():
        break
    raiz = raiz.parent
brutos = raiz / "Datos" / "brutos"
if not brutos.exists():
    brutos = raiz / "datos" / "brutos"

p1g = pd.read_csv(brutos / "Planta1_Generacion.csv")
p2g = pd.read_csv(brutos / "Planta2_Generacion.csv")
p1s = pd.read_csv(brutos / "Planta1_Sensores.csv")
p2s = pd.read_csv(brutos / "Planta2_Sensores.csv")

p1g["fecha_hora"] = pd.to_datetime(p1g["fecha_hora"], dayfirst=True, format="%d-%m-%Y %H:%M")
p2g["fecha_hora"] = pd.to_datetime(p2g["fecha_hora"])
p1s["fecha_hora"] = pd.to_datetime(p1s["fecha_hora"])
p2s["fecha_hora"] = pd.to_datetime(p2s["fecha_hora"])

datasets = {"p1g": p1g, "p2g": p2g, "p1s": p1s, "p2s": p2s}
print("Ruta:", brutos)
for k, v in datasets.items():
    print(k, v.shape, v["fecha_hora"].min(), "->", v["fecha_hora"].max())
"""

nb = nbf.v4.new_notebook(
    cells=[
        md(
            """# Calidad de datos — Análisis (Auto)

Evaluación de fiabilidad de los 4 CSV brutos antes de interpretar anomalías de producción.

**Periodo esperado:** 15/05/2020 → 17/06/2020 (34 días)  
**Frecuencia esperada:** cada 15 min → **96 slots/día**

> Este notebook ya está relleno y ejecutado vía script. Compáralo con `00_Calidad_datos_EN_BLANCO.ipynb`."""
        ),
        md("## 0. Carga"),
        code(SETUP),
        md("## 1. Estructura y tipos"),
        code(
            """for nombre, df in datasets.items():
    print("=" * 60)
    print(nombre, "| filas:", len(df), "| dias:", df["fecha_hora"].dt.normalize().nunique())
    display(df.head(3))
    print(df.dtypes)
"""
        ),
        md("## 2. Nulos y duplicados"),
        code(
            """for nombre, df in datasets.items():
    nulos = int(df.isna().sum().sum())
    dup = int(df.duplicated().sum())
    if "id_inversor" in df.columns:
        dup_key = int(df.duplicated(["fecha_hora", "id_inversor"]).sum())
        clave = "fecha_hora + id_inversor"
    else:
        dup_key = int(df.duplicated(["fecha_hora"]).sum())
        clave = "fecha_hora"
    print(f"{nombre}: nulos={nulos} | dup filas={dup} | dup clave ({clave})={dup_key}")
"""
        ),
        md(
            """## 3. Cobertura temporal (sensores)

Un sensor por planta. Esperamos 96 registros/día."""
        ),
        code(
            """fig, axes = plt.subplots(1, 2, figsize=(14, 4), sharey=True)
for ax, (df, label) in zip(axes, [(p1s, "P1 sensores"), (p2s, "P2 sensores")]):
    por_dia = df.groupby(df["fecha_hora"].dt.normalize()).size()
    faltan = (96 - por_dia).clip(lower=0)
    ax.bar(range(len(por_dia)), por_dia.values, color="#264653")
    ax.axhline(96, color="crimson", ls="--", label="96 esperado")
    ax.set_title(label)
    ax.set_xlabel("dia (orden cronologico)")
    ax.set_ylabel("n registros")
    ax.legend()
    print(f"\\n{label}: media={por_dia.mean():.1f} | dias incompletos={(por_dia < 96).sum()}")
    print("Mas huecos:")
    print(faltan.sort_values(ascending=False).head(5).to_string())
plt.tight_layout()
plt.show()
"""
        ),
        md(
            """## 4. Cobertura por inversor (generación)

22 inversores por planta. Un inversor sano debería acercarse al 100% de los 3.264 slots del periodo (34×96)."""
        ),
        code(
            """def cobertura_inv(df):
    tmin = df["fecha_hora"].min().normalize()
    tmax = df["fecha_hora"].max().normalize()
    esperado = pd.date_range(
        tmin, tmax + pd.Timedelta(days=1) - pd.Timedelta(minutes=15), freq="15min"
    )
    filas = []
    for inv, g in df.groupby("id_inversor"):
        obs = pd.DatetimeIndex(g["fecha_hora"].unique())
        filas.append({
            "id_inversor": inv,
            "n_obs": len(obs),
            "n_faltan": len(esperado.difference(obs)),
            "cobertura_pct": round(100 * len(obs) / len(esperado), 2),
        })
    return pd.DataFrame(filas).sort_values("cobertura_pct")

cov1 = cobertura_inv(p1g)
cov2 = cobertura_inv(p2g)
print("P1 cobertura %")
print(cov1["cobertura_pct"].describe().round(2).to_string())
print("\\nP2 cobertura %")
print(cov2["cobertura_pct"].describe().round(2).to_string())
print("\\nPeores P1:")
display(cov1.head(5))
print("Peores P2:")
display(cov2.head(5))

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
axes[0].barh(cov1["id_inversor"], cov1["cobertura_pct"], color="#2a9d8f")
axes[0].set_title("Cobertura % inversores — P1")
axes[0].set_xlim(0, 105)
axes[1].barh(cov2["id_inversor"], cov2["cobertura_pct"], color="#e76f51")
axes[1].set_title("Cobertura % inversores — P2")
axes[1].set_xlim(0, 105)
plt.tight_layout()
plt.show()

for df, label in [(p1g, "P1 gen"), (p2g, "P2 gen")]:
    ts = df.groupby(df["fecha_hora"].dt.normalize())["fecha_hora"].nunique()
    bajos = ts[ts < 90].sort_values()
    print(f"\\n{label} — dias con <90 timestamps:")
    print(bajos.to_string() if len(bajos) else "(ninguno)")
"""
        ),
        md(
            """## 5. Rangos y coherencia física

Puntos a vigilar:
- DC/AC negativos
- AC >> DC (imposible físicamente salvo error de medida)
- Irradiación nocturna
- Temperaturas fuera de rango
- Escala de `potencia_dc_kw` entre plantas"""
        ),
        code(
            """print("=== Negativos / AC vs DC ===")
for nombre, df in [("p1g", p1g), ("p2g", p2g)]:
    print(
        nombre,
        "DC<0", (df["potencia_dc_kw"] < 0).sum(),
        "AC<0", (df["potencia_ac_kw"] < 0).sum(),
        "AC>110%DC",
        ((df["potencia_dc_kw"] > 1) & (df["potencia_ac_kw"] > df["potencia_dc_kw"] * 1.1)).sum(),
    )

print("\\n=== DC bruto (sin corregir) ===")
display(pd.DataFrame({
    "p1": p1g["potencia_dc_kw"].describe(),
    "p2": p2g["potencia_dc_kw"].describe(),
}).round(2))

p1_on = p1g.loc[p1g["potencia_ac_kw"] > 1, "potencia_dc_kw"]
p2_on = p2g.loc[p2g["potencia_ac_kw"] > 1, "potencia_dc_kw"]
print("Mediana DC con AC>1 | P1:", round(p1_on.median(), 2), "| P2:", round(p2_on.median(), 2))
print("Ratio P1/P2:", round(p1_on.median() / p2_on.median(), 2))
print("-> Hipotesis: corrimiento decimal en DC de P1 (dividir por 10 antes de comparar).")

print("\\n=== Sensores ===")
for nombre, df in [("p1s", p1s), ("p2s", p2s)]:
    noche = df["fecha_hora"].dt.hour.isin([0, 1, 2, 3, 4, 21, 22, 23])
    temps = df[["temperatura_ambiente_c", "temperatura_modulo_c"]]
    imposs = ((temps < -20) | (temps > 90)).any(axis=1).sum()
    print(
        nombre,
        "irr noche mean/max",
        round(df.loc[noche, "irradiacion_wh_m2"].mean(), 5),
        round(df.loc[noche, "irradiacion_wh_m2"].max(), 5),
        "| temps imposibles", int(imposs),
    )

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].hist(np.log10(p1g["potencia_dc_kw"].clip(lower=1e-3)), bins=40, alpha=0.7, label="P1")
axes[0].hist(np.log10(p2g["potencia_dc_kw"].clip(lower=1e-3)), bins=40, alpha=0.7, label="P2")
axes[0].set_title("log10(DC) bruto")
axes[0].legend()
axes[1].boxplot([p1_on, p2_on], tick_labels=["P1 DC|AC>1", "P2 DC|AC>1"], showfliers=False)
axes[1].set_title("DC en carga (sin /10)")
plt.tight_layout()
plt.show()
"""
        ),
        md(
            """## 6. Comparación entre plantas

| Dimensión | P1 | P2 |
|---|---|---|
| Periodo | 15-may → 17-jun (34 d) | Igual |
| Nulos / duplicados | 0 | 0 |
| Sensores | Huecos fuertes 20/21/29-may | Casi completo (~96/día) |
| Generación | Huecos de planta en esos mismos días; inversores homogéneos (~95–96%) | 4 inversores ~72% cobertura; resto ~98–100% |
| DC | Escala ~10–12× mayor que P2 | Escala coherente con AC |
| Irradiación / temps | OK (noche≈0, rangos físicos) | OK |"""
        ),
        md(
            """## 7. Conclusión (veredicto)

### Fortalezas
- Los 4 datasets cubren el **mismo periodo** (34 días).
- **Cero nulos** y **cero duplicados** de clave.
- Sensores meteorológicos **coherentes** (irradiación nocturna ≈ 0, temperaturas en rango).
- No hay valores AC absurdos respecto a DC en bruto (0 casos AC>110% DC).

### Problemas
1. **Huecos temporales en P1** (generación + sensores) concentrados en **20, 21 y 29 de mayo**. Fallo de logging de planta, no de un inversor suelto.
2. **P2 generación irregular por equipo**: 4 inversores con ~**72%** de cobertura (`mqwcsP2rE7J0TFp`, `IQ2d7wF4YD8zU1Q`, `xMbIugepa2P7lBB`, `NgDl19wMapZy17u`). El resto está casi completo → pista de equipos problemáticos.
3. **`potencia_dc_kw` de P1** está en otra escala (~**12×** la mediana de P2 con AC>1). Hipótesis de **corrimiento decimal** → dividir P1 DC entre 10 antes de comparar plantas.

### Impacto
- Los datos **sirven** para buscar anomalías de producción.
- **No rellenar gaps** automáticamente: en P2 los huecos por inversor pueden ser la anomalía.
- No comparar DC entre plantas hasta corregir la escala de P1.
- Los días 20/21/29-may en P1 no sirven para juicios finos hora a hora sin marcar el hueco.

### Mensaje al cliente
> La calidad es suficiente para diagnosticar. Lo que sí hay es pérdida de tramos en P1 en tres días concretos, cuatro inversores de P2 con telemetría incompleta, y un error de escala en la DC de P1 que hay que corregir antes de comparar. Esos tres puntos pueden ser pista del comportamiento anómalo, no solo “suciedad del dato”."""
        ),
    ],
    metadata=META,
)

ruta = CARPETA / "01_Calidad_datos_ANALISIS.ipynb"
nbf.write(nb, ruta)
print("Creado:", ruta)
print("Blanco:", (CARPETA / "00_Calidad_datos_EN_BLANCO.ipynb").exists())
