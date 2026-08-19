"""Análisis de calidad de datos — ejecutado como script y volcado al notebook."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

sys.stdout.reconfigure(encoding="utf-8")

CARPETA = Path(__file__).resolve().parent
OUT_DIR = CARPETA / "_salidas_calidad"
OUT_DIR.mkdir(exist_ok=True)


def localizar_brutos() -> Path:
    ruta = Path.cwd().resolve()
    for _ in range(8):
        for nombre in ("Datos", "datos"):
            candidato = ruta / nombre / "brutos"
            if candidato.exists():
                return candidato
        ruta = ruta.parent
    # fallback desde este archivo
    return CARPETA.parents[1] / "Datos" / "brutos"


def parse_fecha(serie: pd.Series) -> pd.Series:
    # P1 generación viene dayfirst; el resto ISO
    try:
        return pd.to_datetime(serie, dayfirst=True, format="%d-%m-%Y %H:%M")
    except Exception:
        return pd.to_datetime(serie)


def carga() -> dict[str, pd.DataFrame]:
    brutos = localizar_brutos()
    print("BRUTOS:", brutos)
    dfs = {
        "p1g": pd.read_csv(brutos / "Planta1_Generacion.csv"),
        "p2g": pd.read_csv(brutos / "Planta2_Generacion.csv"),
        "p1s": pd.read_csv(brutos / "Planta1_Sensores.csv"),
        "p2s": pd.read_csv(brutos / "Planta2_Sensores.csv"),
    }
    # fechas
    dfs["p1g"]["fecha_hora"] = pd.to_datetime(
        dfs["p1g"]["fecha_hora"], dayfirst=True, format="%d-%m-%Y %H:%M"
    )
    for k in ("p2g", "p1s", "p2s"):
        dfs[k]["fecha_hora"] = pd.to_datetime(dfs[k]["fecha_hora"])
    return dfs


def cobertura_slots(df: pd.DataFrame, id_cols: list[str], freq="15min") -> pd.DataFrame:
    tmin = df["fecha_hora"].min().normalize()
    tmax = df["fecha_hora"].max().normalize()
    fin = tmax + pd.Timedelta(days=1) - pd.Timedelta(minutes=15)
    esperado = pd.date_range(tmin, fin, freq=freq)
    filas = []
    for claves, g in df.groupby(id_cols):
        if not isinstance(claves, tuple):
            claves = (claves,)
        obs = pd.DatetimeIndex(g["fecha_hora"].unique())
        faltan = esperado.difference(obs)
        filas.append(
            {
                **dict(zip(id_cols, claves)),
                "n_esperados": len(esperado),
                "n_observados": len(obs),
                "n_faltan": len(faltan),
                "cobertura_pct": round(100 * len(obs) / len(esperado), 2),
            }
        )
    return pd.DataFrame(filas)


def main():
    sns.set_theme(style="whitegrid")
    dfs = carga()
    resumen = {}

    print("\n=== 1. ESTRUCTURA ===")
    for nombre, df in dfs.items():
        print(f"\n{nombre}: {df.shape}")
        print(df.dtypes.to_string())
        print("periodo", df["fecha_hora"].min(), "→", df["fecha_hora"].max())
        print("días únicos", df["fecha_hora"].dt.normalize().nunique())
        resumen[nombre] = {
            "filas": int(len(df)),
            "cols": list(df.columns),
            "inicio": str(df["fecha_hora"].min()),
            "fin": str(df["fecha_hora"].max()),
            "dias": int(df["fecha_hora"].dt.normalize().nunique()),
        }

    print("\n=== 2. NULOS Y DUPLICADOS ===")
    for nombre, df in dfs.items():
        nulos = df.isna().sum()
        dup_all = int(df.duplicated().sum())
        if "id_inversor" in df.columns:
            dup_key = int(df.duplicated(["fecha_hora", "id_inversor"]).sum())
            key = "fecha_hora+id_inversor"
        else:
            dup_key = int(df.duplicated(["fecha_hora"]).sum())
            key = "fecha_hora"
        print(f"\n{nombre}")
        print("nulos:\n", nulos[nulos > 0] if nulos.any() else "0")
        print(f"duplicados fila completa: {dup_all}")
        print(f"duplicados clave ({key}): {dup_key}")
        resumen[nombre]["nulos"] = {k: int(v) for k, v in nulos.items() if v > 0}
        resumen[nombre]["dup_filas"] = dup_all
        resumen[nombre]["dup_clave"] = dup_key

    print("\n=== 3. COBERTURA TEMPORAL ===")
    # sensores: 1 serie por planta
    cov_s = {}
    for nombre, label in [("p1s", "p1"), ("p2s", "p2")]:
        df = dfs[nombre].copy()
        df["fecha"] = df["fecha_hora"].dt.normalize()
        por_dia = df.groupby("fecha").size()
        faltan_dias = (96 - por_dia).clip(lower=0)
        print(f"\nSensor {label}: media slots/día={por_dia.mean():.1f}")
        peores = faltan_dias.sort_values(ascending=False).head(8)
        print("días con más huecos:\n", peores[peores > 0].to_string())
        cov_s[label] = {
            "media_slots": float(por_dia.mean()),
            "dias_incompletos": int((por_dia < 96).sum()),
            "peores": {str(k.date()): int(v) for k, v in peores[peores > 0].items()},
        }

    # generación: cobertura por inversor
    print("\n=== 4. COBERTURA POR INVERSOR ===")
    inv_stats = {}
    for nombre, label in [("p1g", "p1"), ("p2g", "p2")]:
        df = dfs[nombre]
        n_inv = df["id_inversor"].nunique()
        cov = cobertura_slots(df, ["id_inversor"])
        print(f"\n{label}: {n_inv} inversores")
        print(cov["cobertura_pct"].describe().round(2).to_string())
        peores = cov.sort_values("cobertura_pct").head(6)
        print("peores inversores:\n", peores.to_string(index=False))
        # slots por día (agregado planta: media de registros / n_inv)
        tmp = df.copy()
        tmp["fecha"] = tmp["fecha_hora"].dt.normalize()
        # timestamps únicos por día
        ts_dia = tmp.groupby("fecha")["fecha_hora"].nunique()
        print("timestamps únicos/día (media)", round(ts_dia.mean(), 1))
        print("días con <90 timestamps:\n", ts_dia[ts_dia < 90].sort_values().to_string())
        inv_stats[label] = {
            "n_inversores": int(n_inv),
            "cobertura_media": float(cov["cobertura_pct"].mean()),
            "cobertura_min": float(cov["cobertura_pct"].min()),
            "peores_inv": peores[["id_inversor", "cobertura_pct", "n_faltan"]].to_dict(
                "records"
            ),
            "dias_ts_bajos": {str(k.date()): int(v) for k, v in ts_dia[ts_dia < 90].items()},
        }

    print("\n=== 5. RANGOS Y COHERENCIA ===")
    # DC escala P1 vs P2
    print("\nDC describe p1 vs p2 (bruto, sin /10):")
    print(dfs["p1g"]["potencia_dc_kw"].describe().round(2).to_string())
    print(dfs["p2g"]["potencia_dc_kw"].describe().round(2).to_string())
    ratio_p50 = (
        dfs["p1g"]["potencia_dc_kw"].median() / dfs["p2g"]["potencia_dc_kw"].median()
        if dfs["p2g"]["potencia_dc_kw"].median() > 0
        else np.nan
    )
    # solo con generación
    p1_on = dfs["p1g"].loc[dfs["p1g"]["potencia_ac_kw"] > 1, "potencia_dc_kw"]
    p2_on = dfs["p2g"].loc[dfs["p2g"]["potencia_ac_kw"] > 1, "potencia_dc_kw"]
    print("mediana DC con AC>1 | p1", round(p1_on.median(), 2), "p2", round(p2_on.median(), 2))
    print("ratio mediana p1/p2 (AC>1)", round(p1_on.median() / p2_on.median(), 2))

    # AC > DC
    for nombre, label in [("p1g", "p1"), ("p2g", "p2")]:
        df = dfs[nombre]
        mask = (df["potencia_dc_kw"] > 1) & (df["potencia_ac_kw"] > df["potencia_dc_kw"] * 1.1)
        print(f"{label} AC>110%DC (DC>1): {mask.sum()}")
        neg_dc = (df["potencia_dc_kw"] < 0).sum()
        neg_ac = (df["potencia_ac_kw"] < 0).sum()
        print(f"{label} DC/AC negativos: {neg_dc}/{neg_ac}")

    # irradiación nocturna
    for nombre, label in [("p1s", "p1"), ("p2s", "p2")]:
        df = dfs[nombre]
        noche = df["fecha_hora"].dt.hour.isin([0, 1, 2, 3, 4, 21, 22, 23])
        print(
            f"{label} irr noche mean/max",
            round(df.loc[noche, "irradiacion_wh_m2"].mean(), 5),
            round(df.loc[noche, "irradiacion_wh_m2"].max(), 5),
        )
        temps = ["temperatura_ambiente_c", "temperatura_modulo_c"]
        imposs = ((df[temps] < -20) | (df[temps] > 90)).any(axis=1).sum()
        print(f"{label} temps imposibles: {imposs}")
        print(df[temps].describe().round(2).to_string())

    escala = {
        "dc_mediana_p1_acgt1": float(p1_on.median()),
        "dc_mediana_p2_acgt1": float(p2_on.median()),
        "ratio_p1_p2": float(p1_on.median() / p2_on.median()),
        "hipotesis_decimal": bool(8 < (p1_on.median() / p2_on.median()) < 12),
    }

    # Gráficos
    fig, axes = plt.subplots(1, 2, figsize=(14, 4))
    for ax, (nombre, label) in zip(axes, [("p1s", "P1 sensores"), ("p2s", "P2 sensores")]):
        df = dfs[nombre].copy()
        df["fecha"] = df["fecha_hora"].dt.normalize()
        por_dia = df.groupby("fecha").size()
        ax.bar(por_dia.index.astype(str), por_dia.values, color="#264653")
        ax.axhline(96, color="crimson", ls="--", label="96 slots")
        ax.set_title(f"Registros/día — {label}")
        ax.tick_params(axis="x", rotation=90, labelsize=6)
        ax.legend()
    plt.tight_layout()
    fig.savefig(OUT_DIR / "cobertura_sensores.png", dpi=120)
    plt.close()

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    for ax, (nombre, label) in zip(axes, [("p1g", "P1"), ("p2g", "P2")]):
        cov = cobertura_slots(dfs[nombre], ["id_inversor"]).sort_values("cobertura_pct")
        ax.barh(cov["id_inversor"].astype(str), cov["cobertura_pct"], color="#2a9d8f")
        ax.set_title(f"Cobertura % por inversor — {label}")
        ax.set_xlabel("% cobertura (slots 15 min)")
        ax.set_xlim(0, 105)
    plt.tight_layout()
    fig.savefig(OUT_DIR / "cobertura_inversores.png", dpi=120)
    plt.close()

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].hist(np.log10(dfs["p1g"]["potencia_dc_kw"].clip(lower=1e-3)), bins=40, alpha=0.7, label="P1")
    axes[0].hist(np.log10(dfs["p2g"]["potencia_dc_kw"].clip(lower=1e-3)), bins=40, alpha=0.7, label="P2")
    axes[0].set_title("log10(DC) — escala bruta")
    axes[0].legend()
    axes[1].boxplot(
        [p1_on.dropna(), p2_on.dropna()],
        tick_labels=["P1 DC|AC>1", "P2 DC|AC>1"],
        showfliers=False,
    )
    axes[1].set_title("DC en carga (sin /10)")
    plt.tight_layout()
    fig.savefig(OUT_DIR / "escala_dc.png", dpi=120)
    plt.close()

    # Conclusión estructurada
    conclusion = {
        "periodo_comun": True,
        "cobertura_sensores": cov_s,
        "cobertura_inversores": inv_stats,
        "escala_dc": escala,
        "veredicto": (
            "Los datos SON USABLES para detectar anomalías, "
            "pero con tres limitaciones claras: "
            "(1) huecos temporales en P1 (20/21/29-may) en generación y sensores; "
            "(2) en P2 la generación tiene peor cobertura en inversores concretos; "
            "(3) potencia_dc_kw de P1 está ~10x respecto a P2 (corrimiento decimal) "
            "y debe dividirse por 10 antes de comparar. "
            "No hay nulos relevantes ni temperaturas/irradiación imposibles. "
            "Los gaps NO deben rellenarse a ciegas: pueden ser señal operativa."
        ),
    }

    out = {
        "resumen_datasets": resumen,
        "conclusion": conclusion,
    }
    (OUT_DIR / "resumen_calidad.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False, default=str), encoding="utf-8"
    )

    print("\n" + "=" * 70)
    print("CONCLUSIÓN")
    print("=" * 70)
    print(conclusion["veredicto"])
    print("\nHipótesis decimal DC P1:", escala["hipotesis_decimal"], "| ratio", round(escala["ratio_p1_p2"], 2))
    print("Salidas en", OUT_DIR)
    return out


if __name__ == "__main__":
    main()
