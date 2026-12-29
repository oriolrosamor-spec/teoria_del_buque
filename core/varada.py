"""Varada según el capítulo 8 de Teoría del buque. Estabilidad, varada e inundación.

La reacción del fondo se trata como una descarga virtual en el punto de varada, V. Los signos son los
del libro: ⊗ positivo hacia popa, ℄ positivo hacia estribor, la bajada de la marea y la descarga, negativas.
Longitudes en metros; Tc en t/cm y Mu en t·m/cm, así que inmersión y alteración salen en centímetros.
"""
import math
from functools import cached_property

import numpy as np
from scipy.interpolate import PchipInterpolator

from core.estabilidad import CurvaGZ


class Buque:
    def __init__(self, nombre, epp, manga, puntal, df_ch, df_kn):
        self.nombre, self.epp, self.manga, self.puntal, self.df_kn = nombre, epp, manga, puntal, df_kn
        self.cm = df_ch["Cm"].values
        self._curvas = {c: (df_ch[c].values, PchipInterpolator(self.cm, df_ch[c].values)) for c in ("Despl", "Vol", "Tc", "Mu", "XF", "XC", "KC", "KMT", "KML")}

    def h(self, curva, cm):
        """Valor hidrostático para un calado medio; fuera de la tabla sigue recto."""
        y, f = self._curvas[curva]
        if self.cm[0] <= cm <= self.cm[-1]:
            return float(f(cm))
        a, b = (0, 1) if cm < self.cm[0] else (-2, -1)
        return float(y[a] + (y[b] - y[a]) * (cm - self.cm[a]) / (self.cm[b] - self.cm[a]))

    def calado(self, despl):
        """Calado medio para un desplazamiento."""
        a, b = 0.0, 2 * self.puntal
        for _ in range(50):
            m = (a + b) / 2
            a, b = (m, b) if self.h("Despl", m) < despl else (a, m)
        return (a + b) / 2


class Varada:
    """El buque en el momento de tocar fondo."""

    def __init__(self, buque, cpp, cpr, kg, xv, yv=0.0):
        self.b, self.cpp, self.cpr, self.kg, self.xv, self.yv = buque, cpp, cpr, kg, xv, yv
        self.asiento, medio = cpp - cpr, (cpp + cpr) / 2
        self.cm = medio + self.asiento * buque.h("XF", medio) / buque.epp
        self.cm = medio + self.asiento * buque.h("XF", self.cm) / buque.epp
        self.d, self.km = buque.h("Despl", self.cm), buque.h("KMT", self.cm)
        self.gm = self.km - kg

    def calado_en(self, x, cpp=None, cpr=None):
        cpp, cpr = (self.cpp, self.cpr) if cpp is None else (cpp, cpr)
        return (cpp + cpr) / 2 + (cpp - cpr) * x / self.b.epp

    def peso(self, marea, x):
        """Peso en ⊗x que cambia el calado en V en `marea` cm (Ecs. 8.12, 8.33 y 8.46). Negativo, descarga.

        Tc es el del calado promedio entre el inicial y el final, y ⊗F y Mu los del final, repitiendo
        hasta que coinciden. Devuelve None si ahí no hay peso razonable que lo consiga.
        """
        e, cm1 = self.b.epp, self.cm
        for _ in range(60):
            tc, mu, xf = self.b.h("Tc", (self.cm + cm1) / 2), self.b.h("Mu", cm1), self.b.h("XF", cm1)
            divisor = e * mu + tc * (x - xf) * (self.xv - xf)
            if abs(divisor) < 1e-6 * e * mu:
                return None
            p = marea * tc * e * mu / divisor
            if abs(p) > 0.6 * self.d:
                return None
            nuevo = self.cm + p / tc / 100
            if abs(nuevo - cm1) < 1e-7:
                return {"p": p, "Tc": tc, "Mu": mu, "XF": xf, "Cm": nuevo, "I": p / tc}
            cm1 = nuevo
        return None

    def baja(self, marea):
        """Estado del buque cuando la marea ha bajado `marea` cm (número positivo)."""
        s = self.peso(-marea, self.xv)
        if s is None or s["Cm"] < self.b.cm[0]:
            return None
        e, r = self.b.epp, -s["p"]
        a = -r * (self.xv - s["XF"]) / s["Mu"]                                   # (8.9)
        cpp = self.cpp + (s["I"] + a / e * (e / 2 - s["XF"])) / 100              # (8.14)
        cpr = self.cpr + (s["I"] + a / e * (-e / 2 - s["XF"])) / 100             # (8.15)
        if min(cpp, cpr) < 0 or max(cpp, cpr) > self.b.puntal + 0.005:  # sin calado, o con la cubierta en el agua
            return None
        d1, km = self.d - r, self.b.h("KMT", s["Cm"])
        kg = self.kg + r * self.kg / d1                                          # (8.16) y (8.17)
        yg = -r * self.yv / d1
        return {**s, "marea": marea, "R": r, "a": a, "Cpp": cpp, "Cpr": cpr, "D": d1, "KM": km, "KG": kg, "GM": km - kg, "YG": yg}

    def escora(self, e):
        """Escora por estabilidad inicial (8.19), en grados: positiva a estribor. None si GM no es positivo."""
        if abs(e["YG"]) < 1e-9:
            return 0.0 if e["GM"] > 0 else None
        return math.degrees(math.atan(e["YG"] / e["GM"])) if e["GM"] > 0 else None

    def curva_gz(self, e):
        return CurvaGZ(e["D"], e["KG"], self.b.df_kn, e["KM"], e["YG"])          # (8.20)

    @cached_property
    def recorrido(self):
        """Estados cada 5 cm de marea, hasta donde llegan las tablas, el calado o el puntal (4 m como mucho)."""
        estados = [self.baja(0)]
        for m in range(5, 401, 5):
            e = self.baja(m)
            if e is None:
                break
            estados.append(e)
        return estados

    @cached_property
    def marea_critica(self):
        """Bajada de la marea con la que GM se anula; None si no llega a anularse."""
        for a, b in zip(self.recorrido, self.recorrido[1:]):
            if a["GM"] > 0 >= b["GM"]:
                return a["marea"] + (b["marea"] - a["marea"]) * a["GM"] / (a["GM"] - b["GM"])
        return None

    def traslado(self, marea, distancia):
        """Peso a trasladar `distancia` m para librar la varada (8.41); el sentido, contrario al de V respecto de F."""
        cm1 = self.baja(marea)["Cm"]
        dv = self.xv - self.b.h("XF", cm1)
        if abs(dv) < 0.02 * self.b.epp:
            return None
        p = marea * self.b.epp * self.b.h("Mu", cm1) / (distancia * abs(dv))
        return {"p": p, "hacia": "popa" if dv < 0 else "proa", "dv": dv} if p <= 0.6 * self.d else None


def en_dique(buque, cpp, cpr, kg, pendiente=0.0):
    """Instante anterior a asentar toda la quilla sobre los picaderos (8.8).

    `pendiente` en mm por metro de eslora, positiva si los picaderos bajan de proa hacia popa. Con Mu del
    calado inicial, como indica el libro. None si el buque no llega con más asiento apopante que los picaderos.
    """
    v = Varada(buque, cpp, cpr, kg, buque.epp / 2)
    a = pendiente * buque.epp / 10 - v.asiento * 100                             # (8.48) y (8.50)
    if a > 0:
        return None
    xf, mu, tc = (buque.h(c, v.cm) for c in ("XF", "Mu", "Tc"))
    dpp = buque.epp / 2 - xf
    r = -a * mu / dpp                                                            # (8.49) y (8.51)
    inm, d1 = -r / tc, v.d - r
    km, kg1 = buque.h("KMT", v.cm + inm / 100), kg + r * kg / d1
    return {"R": r, "a": a, "marea": -(inm + a / buque.epp * dpp), "D": d1, "KM": km, "KG": kg1, "GM": km - kg1,
            "Cpp": cpp + (inm + a / buque.epp * dpp) / 100, "Cpr": cpr + (inm + a / buque.epp * (-buque.epp / 2 - xf)) / 100, "v": v}
