import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq


def interpolar(x, y, v):
    """Interpolación cúbica monótona; fuera de la tabla sigue recta."""
    if x[0] <= v <= x[-1]:
        return float(PchipInterpolator(x, y)(v))
    a, b = (0, 1) if v < x[0] else (-2, -1)
    return float(y[a] + (y[b] - y[a]) * (v - x[a]) / (x[b] - x[a]))


def _calado(despl, calados, desplazamientos):
    if desplazamientos[0] < despl < desplazamientos[-1]:
        curva = PchipInterpolator(calados, desplazamientos)
        return float(brentq(lambda c: curva(c) - despl, calados[0], calados[-1]))
    return interpolar(desplazamientos, calados, despl)


def calcular_calados_desde_carga(despl: float, xg: float, df_ch: pd.DataFrame, epp: float) -> dict:
    calados, desplazamientos = df_ch["Cm"].values, df_ch["Despl"].values
    cm = _calado(despl, calados, desplazamientos)
    hidro = {col: interpolar(calados, df_ch[col].values, cm) for col in ("Tc", "Mu", "XF", "XC", "KC", "KMT")}

    # A = D (⊗G − ⊗C) / Mu, con Mu en Tm·m por centímetro
    asiento = despl * (xg - hidro["XC"]) / (100.0 * hidro["Mu"])
    cpp = cm + asiento * (0.5 - hidro["XF"] / epp)
    cpr = cm - asiento * (0.5 + hidro["XF"] / epp)

    return {
        "Cm": cm, "Asiento": asiento, "Cpp": cpp, "Cpr": cpr, **hidro,
        "fuera_de_rango": not (df_ch["Cm"].min() <= cm <= df_ch["Cm"].max()),
    }


class CurvaGZ:
    """GZ = KN − KG·sen θ − ℄G·cos θ, con KN de las curvas del libro para un desplazamiento.

    KN pasa por el origen con pendiente KM, que es la estabilidad inicial. ℄G se toma hacia la
    banda a la que escora el buque.
    """

    def __init__(self, despl, kg_corregido, df_kn, km, yg=0.0):
        columnas = sorted((c for c in df_kn.columns if c.startswith("KN_")), key=lambda c: int(c[3:]))
        d = df_kn["Despl"].values
        self.angulo_max = int(columnas[-1][3:])
        self.fuera_de_rango = not (d.min() <= despl <= d.max())
        d_ref = float(np.clip(despl, d.min(), d.max()))
        ang = np.radians([0] + [int(c[3:]) for c in columnas])
        kn = [0.0] + [float(np.interp(d_ref, d, df_kn[c].values)) for c in columnas]
        self._kn = CubicSpline(ang, kn, bc_type=((1, km), (2, 0.0)))
        self.kg, self.yg = kg_corregido, abs(yg) if abs(yg) > 5e-5 else 0.0
        self.inundacion = float(np.interp(d_ref, d, df_kn["Angulo_Inundacion"].values))
        self.equilibrio = self._equilibrio()

    def kn(self, grados):
        return self._kn(np.radians(grados))

    def gz(self, grados):
        r = np.radians(grados)
        return self._kn(r) - self.kg * np.sin(r) - self.yg * np.cos(r)

    def _equilibrio(self):
        """Escora en la que GZ pasa de negativo a positivo; None si no la hay."""
        t = np.linspace(0, self.angulo_max, self.angulo_max * 20 + 1)
        v = self.gz(t)
        if self.yg == 0 and v[1] >= 0:
            return 0.0
        i = np.where((v[:-1] < 0) & (v[1:] >= 0))[0]
        if not len(i):
            return None
        i = i[0]
        return float(t[i] - v[i] * (t[i + 1] - t[i]) / (v[i + 1] - v[i]))

    def tabla(self, paso=5):
        t = np.arange(0, self.angulo_max + 1, paso)
        return pd.DataFrame({"Escora_deg": t, "KN_m": self.kn(t).round(3), "GZ_m": self.gz(t).round(3)})

    def area(self, desde, hasta):
        if hasta <= desde:
            return 0.0
        t = np.linspace(desde, hasta, 401)
        trap = getattr(np, "trapezoid", getattr(np, "trapz", None))
        return float(trap(np.maximum(0, self.gz(t)), np.radians(t)))


def evaluar_criterio_imo(curva: CurvaGZ, gm_corregido: float) -> dict:
    """Las áreas llegan a 40° o al ángulo de inundación, lo que venga antes."""
    limite = min(40.0, curva.inundacion)
    a_30, a_lim, a_30_lim = curva.area(0, 30), curva.area(0, limite), curva.area(30, limite)
    t = np.linspace(0, curva.angulo_max, curva.angulo_max * 10 + 1)
    v = curva.gz(t)
    gz_max, ang_max = float(v.max()), float(t[v.argmax()])
    gz_30 = float(v[t >= 30].max())
    return {
        "Limite": limite,
        "Area_0_30": a_30, "Cumple_0_30": a_30 >= 0.055,
        "Area_0_40": a_lim, "Cumple_0_40": a_lim >= 0.090,
        "Area_30_40": a_30_lim, "Cumple_30_40": a_30_lim >= 0.030,
        "GZ_max": gz_max, "Ang_GZ_max": ang_max, "GZ_30": gz_30,
        "Cumple_GZ_30": gz_30 >= 0.20, "Cumple_Ang": ang_max >= 25.0,
        "GM_corr": gm_corregido, "Cumple_GM": gm_corregido >= 0.15,
    }
