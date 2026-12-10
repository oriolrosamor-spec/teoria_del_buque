import pandas as pd
import numpy as np
from scipy.interpolate import PchipInterpolator

def cargar_hidrostaticas(ruta_csv: str) -> pd.DataFrame:
    return pd.read_csv(ruta_csv)

def interpolar_ch(df: pd.DataFrame, calado: float) -> dict:
    """Interpola suavemente (PCHIP cúbico) todos los valores hidrostáticos para un calado medio."""
    resultados = {}
    calados_tabla = df["Cm"].values
    calado_clamped = float(np.clip(calado, calados_tabla.min(), calados_tabla.max()))
    
    for col in df.columns:
        if col != "Cm":
            f_interp = PchipInterpolator(calados_tabla, df[col].values)
            resultados[col] = float(f_interp(calado_clamped))
            
    resultados["fuera_de_rango"] = (calado < calados_tabla.min()) or (calado > calados_tabla.max())
    return resultados

def calcular_asiento_y_cm(cpp: float, cpr: float, epp: float, xf: float) -> dict:
    asiento = cpp - cpr
    cpm = (cpp + cpr) / 2.0
    ca = (asiento * xf) / epp
    cm = cpm + ca
    return {
        "Asiento": round(asiento, 3),
        "Cpm": round(cpm, 3),
        "CA": round(ca, 3),
        "Cm": round(cm, 3)
    }
