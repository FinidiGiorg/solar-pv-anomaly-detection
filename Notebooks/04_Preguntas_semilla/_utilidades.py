"""Carga y preparación compartida para los notebooks de preguntas semilla.

Si existe el tablón preparado por 01+02, lo reutiliza. Si no, lo reconstruye
desde los CSV brutos con las mismas reglas del caso (DC planta 1 / 10, ids, merge).
"""

from __future__ import annotations

import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def localizar_proyecto() -> tuple[Path, Path]:
    """Devuelve (raiz_proyecto, carpeta_datos) subiendo desde el cwd."""
    ruta = Path(os.getcwd()).resolve()
    for _ in range(8):
        for nombre in ("Datos", "datos"):
            candidato = ruta / nombre
            if candidato.exists():
                return ruta, candidato
        ruta = ruta.parent
    raise FileNotFoundError(
        "No se encontró la carpeta Datos. Ejecuta el notebook desde el proyecto."
    )


def eficiencia_inverter(dc, ac):
    temp = np.where(dc > 0, ac / dc, 1.0) * 100
    return np.where(temp > 100, 100, temp)


def _construir_tablon(datos: Path) -> pd.DataFrame:
    brutos = datos / "brutos"
    p1g = pd.read_csv(brutos / "Planta1_Generacion.csv")
    p2g = pd.read_csv(brutos / "Planta2_Generacion.csv")
    p1s = pd.read_csv(brutos / "Planta1_Sensores.csv")
    p2s = pd.read_csv(brutos / "Planta2_Sensores.csv")

    p1g["fecha_hora"] = pd.to_datetime(
        p1g["fecha_hora"], dayfirst=True, format="%d-%m-%Y %H:%M"
    )
    p2g["fecha_hora"] = pd.to_datetime(p2g["fecha_hora"])
    p1s["fecha_hora"] = pd.to_datetime(p1s["fecha_hora"])
    p2s["fecha_hora"] = pd.to_datetime(p2s["fecha_hora"])

    p1g["id_planta"] = p1g["id_planta"].replace(4135001, "p1")
    p2g["id_planta"] = p2g["id_planta"].replace(4136001, "p2")
    p1s["id_planta"] = p1s["id_planta"].replace(4135001, "p1")
    p2s["id_planta"] = p2s["id_planta"].replace(4136001, "p2")
    p1s["id_sensor_meteorologico"] = p1s["id_sensor_meteorologico"].replace(
        "HmiyD2TTLFNqkNe", "sensor_p1"
    )
    p2s["id_sensor_meteorologico"] = p2s["id_sensor_meteorologico"].replace(
        "iq8k7ZNt4Mwm3w0", "sensor_p2"
    )
    # Corrección de calidad: corrimiento decimal en DC de planta 1
    p1g["potencia_dc_kw"] = p1g["potencia_dc_kw"] / 10

    gener = pd.concat([p1g, p2g], ignore_index=True)
    sensor = pd.concat([p1s, p2s], ignore_index=True)
    df = pd.merge(gener, sensor, on=["fecha_hora", "id_planta"], how="left").dropna()

    df["mes"] = df["fecha_hora"].dt.month
    df["dia"] = df["fecha_hora"].dt.day
    df["hora"] = df["fecha_hora"].dt.hour
    df["minuto"] = df["fecha_hora"].dt.minute
    df["time"] = df["fecha_hora"].dt.strftime("%H:%M:%S")
    df["fecha"] = df["fecha_hora"].dt.normalize()
    df = df.set_index("fecha_hora")
    df["eficiencia"] = eficiencia_inverter(df["potencia_dc_kw"], df["potencia_ac_kw"])

    orden = [
        "id_planta",
        "id_inversor",
        "id_sensor_meteorologico",
        "mes",
        "dia",
        "fecha",
        "time",
        "hora",
        "minuto",
        "irradiacion_wh_m2",
        "temperatura_ambiente_c",
        "temperatura_modulo_c",
        "potencia_dc_kw",
        "eficiencia",
        "potencia_ac_kw",
        "energia_diaria_kwh",
        "energia_total_kwh",
    ]
    return df[orden]


def cargar_datos() -> pd.DataFrame:
    """Carga el tablón analítico preparado (o lo reconstruye si no existe)."""
    _raiz, datos = localizar_proyecto()
    intermedios = datos / "intermedios"
    intermedios.mkdir(parents=True, exist_ok=True)
    ruta = intermedios / "tablon_analitico_preparado.pkl"
    ruta_local = intermedios / "tablon_analitico_preguntas_semilla.pkl"

    df = None
    for candidato in (ruta, ruta_local):
        if not candidato.exists():
            continue
        try:
            df = pd.read_pickle(candidato)
            break
        except Exception as exc:
            print(
                f"Aviso: no se pudo leer {candidato.name} ({type(exc).__name__})."
            )

    if df is None:
        print("Se reconstruye el tablón desde los CSV brutos.")
        df = _construir_tablon(datos)
        try:
            df.to_pickle(ruta_local)
        except Exception:
            pass

    if not isinstance(df.index, pd.DatetimeIndex):
        if "fecha_hora" in df.columns:
            df = df.set_index("fecha_hora")
        else:
            raise ValueError("El tablón no tiene índice temporal ni columna fecha_hora.")

    df = df.copy()
    if "fecha" not in df.columns:
        df["fecha"] = pd.to_datetime(df.index).normalize()
    if "hora" not in df.columns:
        df["hora"] = df.index.hour
    if "eficiencia" not in df.columns:
        df["eficiencia"] = eficiencia_inverter(
            df["potencia_dc_kw"], df["potencia_ac_kw"]
        )
    return df


def capa_meteo(df: pd.DataFrame) -> pd.DataFrame:
    """Una observación meteorológica por planta y timestamp.

    En el tablón la irradiación se repite en cada inversor. Agregar sin
    deduplicar inflaría los totales por el número de inversores.
    """
    tmp = df.reset_index()
    if "fecha_hora" not in tmp.columns:
        tmp = tmp.rename(columns={tmp.columns[0]: "fecha_hora"})
    cols = [
        "fecha_hora",
        "id_planta",
        "irradiacion_wh_m2",
        "temperatura_ambiente_c",
        "temperatura_modulo_c",
        "hora",
        "minuto",
        "dia",
        "mes",
        "fecha",
        "time",
        "id_sensor_meteorologico",
    ]
    cols = [c for c in cols if c in tmp.columns]
    return tmp.drop_duplicates(subset=["id_planta", "fecha_hora"])[cols].copy()


def configurar_estilo() -> None:
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams["figure.figsize"] = (12, 5)
    plt.rcParams["axes.titlesize"] = 13
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["figure.dpi"] = 110
