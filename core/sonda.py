"""Tanques 2, 6, 10 y 11 del Sirius a medio llenar, con las curvas de sonda del libro (pp. 289 y 290).

Es el mismo cálculo del simulador (tanque() en core/simulador/calc.js) con los mismos datos.
"""
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

_CURVAS = {str(n): g.reset_index(drop=True) for n, g in
           pd.read_csv(Path(__file__).parent.parent / "data" / "sirius_sonda.csv").groupby("Tanque")}


def _curva(compartimento):
    m = re.fullmatch(r"Tanque (\d+), (babor|estribor|popa)", compartimento)
    return _CURVAS.get(m[1]) if m else None


def aplicar_sonda(df):
    """Cambia KG, ⊗G, ℄G y el momento de superficie libre de los tanques a medio llenar que tienen curvas.

    Añade Sonda_m, la altura de líquido, solo en esas filas.
    """
    df = df.copy()
    df["Sonda_m"] = np.nan
    for i, r in df.iterrows():
        c = _curva(r["Compartimento"])
        if c is None or not 0 < r["Peso_Actual_Tm"] < r["Peso_Max_Tm"]:
            continue
        h, v = c["Sonda_m"].values, c["Volumen_m3"].values
        densidad = r["Peso_Max_Tm"] / v[-1]
        volumen = PchipInterpolator(h, v)
        sonda = brentq(lambda x: float(volumen(x)) - r["Peso_Actual_Tm"] / densidad, h[0], h[-1])

        def lee(columna):
            return float(PchipInterpolator(h, c[columna].values)(sonda))

        df.loc[i, ["Sonda_m", "KG_m", "XG_m", "FSM_max"]] = [
            sonda, lee("KG_m"), np.sign(r["XG_m"]) * lee("XG_m"), lee("Inercia_m4") * densidad]
        if c["YG_m"].notna().all():
            df.loc[i, "YG_m"] = np.sign(r["YG_m"]) * lee("YG_m")
    return df
