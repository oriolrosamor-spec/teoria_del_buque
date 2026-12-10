import numpy as np
import pandas as pd
from scipy.interpolate import interp1d

def calcular_calados_desde_carga(despl: float, xg: float, df_ch: pd.DataFrame, epp: float) -> dict:
    f_cm = interp1d(df_ch["Despl"].values, df_ch["Cm"].values, kind="linear", fill_value="extrapolate")
    cm = float(f_cm(despl))
    
    hidro = {}
    for col in ("Tc", "Mu", "XF", "KC", "KMT"):
        f_col = interp1d(df_ch["Cm"].values, df_ch[col].values, kind="linear", fill_value="extrapolate")
        hidro[col] = float(f_col(cm))
    
    xc = hidro.get("XC", hidro["XF"])
    asiento = (despl * (xg - xc)) / (100.0 * hidro["Mu"])
    
    dist_f_pp = (epp / 2.0) - hidro["XF"]
    dist_f_pr = (epp / 2.0) + hidro["XF"]
    
    cpp = cm + asiento * (dist_f_pp / epp)
    cpr = cm - asiento * (dist_f_pr / epp)
    
    return {
        "Cm": cm, "Asiento": asiento, "Cpp": cpp, "Cpr": cpr,
        "Mu": hidro["Mu"], "Tc": hidro["Tc"], "XF": hidro["XF"],
        "KC": hidro["KC"], "KMT": hidro["KMT"]
    }

def calcular_curva_gz(despl: float, kg_corregido: float, df_kn: pd.DataFrame) -> pd.DataFrame:
    angulos = list((0, 10, 20, 30, 40, 50, 60, 75))
    kn_valores = list((0.0,))
    
    despl_tabla = df_kn["Despl"].values
    despl_clamped = np.clip(despl, despl_tabla.min(), despl_tabla.max())
    
    for ang in (10, 20, 30, 40, 50, 60, 75):
        col = f"KN_{ang}"
        f_kn = interp1d(despl_tabla, df_kn[col].values, kind="linear")
        kn_valores.append(float(f_kn(despl_clamped)))
        
    radianes = np.radians(angulos)
    gz_valores = list((kn - kg_corregido * np.sin(rad) for kn, rad in zip(kn_valores, radianes)))
    
    return pd.DataFrame({
        "Escora_deg": angulos,
        "Escora_rad": radianes,
        "KN_m": kn_valores,
        "GZ_m": gz_valores
    })

def evaluar_criterio_imo(df_gz: pd.DataFrame, gm_corregido: float) -> dict:
    ang_fino = np.linspace(0, 75, 751)
    rad_fino = np.radians(ang_fino)
    f_gz = interp1d(df_gz["Escora_deg"].values, df_gz["GZ_m"].values, kind="cubic")
    gz_fino = f_gz(ang_fino)
    
    idx_30 = np.where(ang_fino <= 30)
    idx_40 = np.where(ang_fino <= 40)
    idx_30_40 = np.where((ang_fino >= 30) & (ang_fino <= 40))
    
    trap = getattr(np, "trapezoid", getattr(np, "trapz", None))
    area_0_30 = float(trap(np.maximum(0, gz_fino[idx_30]), rad_fino[idx_30]))
    area_0_40 = float(trap(np.maximum(0, gz_fino[idx_40]), rad_fino[idx_40]))
    area_30_40 = float(trap(np.maximum(0, gz_fino[idx_30_40]), rad_fino[idx_30_40]))
    
    gz_max = float(np.max(gz_fino))
    ang_gz_max = float(ang_fino[np.argmax(gz_fino)])
    
    return {
        "Area_0_30": area_0_30, "Cumple_0_30": area_0_30 >= 0.055,
        "Area_0_40": area_0_40, "Cumple_0_40": area_0_40 >= 0.090,
        "Area_30_40": area_30_40, "Cumple_30_40": area_30_40 >= 0.030,
        "GZ_max": gz_max, "Ang_GZ_max": ang_gz_max,
        "Cumple_GZ_max": (gz_max >= 0.20) and (ang_gz_max >= 25.0),
        "GM_corr": gm_corregido, "Cumple_GM": gm_corregido >= 0.15
    }
