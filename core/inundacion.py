"""Inundación según el capítulo 10 de Teoría del buque. Estabilidad, varada e inundación.

Compartimentos en libre comunicación con la mar, por el método de pérdida de empuje (10.7), y la curva GZ
con el agua como peso añadido (10.9.9). Signos del libro: ⊗ positivo hacia popa y ℄ positivo hacia estribor.

Volumen y centro de gravedad de cada compartimento son los de las tablas A.2 y B.2. El libro no da sus
formas: se toman como cajones con la eslora y las alturas medidas en los planos y el volumen de la tabla.
"""
import math
from dataclasses import dataclass

from core.estabilidad import CurvaGZ

GAMMA = 1.025
MARGEN = 0.075  # la línea de margen va 75 mm por debajo de la cubierta de cierre (9.2.1)


@dataclass(frozen=True)
class Cajon:
    contorno: str  # nombre en core/contornos.py
    vol: float
    kg: float
    x: float
    y: float
    eslora: float
    z0: float
    z1: float
    manga: float  # tope de manga: la del buque o la media manga

    @property
    def area(self):
        return self.vol / (self.z1 - self.z0)

    @property
    def ancho(self):
        return min(self.area / self.eslora, self.manga)

    def lleno(self, calado):
        """Volumen, altura de su centro y superficie de flotación hasta un calado."""
        f = min(1.0, max(0.0, (calado - self.z0) / (self.z1 - self.z0)))
        return self.vol * f, self.z0 + (self.kg - self.z0) * f, self.area if 0 < f < 1 else 0.0

    @property
    def inercias(self):
        """Transversal y longitudinal de la superficie inundada, respecto a su propio centro."""
        return self.area * self.ancho ** 2 / 12, self.area * self.eslora ** 2 / 12


def _echo():
    b, m = 17.3, 8.65
    c = lambda *d: Cajon(*d)
    return {
        "Pique de popa": [c("Pique de popa", 40, 5.23, 51.5, 0, 5.1, 2.0, 8.4, b)],
        "Bodega 3 y entrepuente 3": [c("Bodega 3", 2210, 3.70, 12.7, 0, 25.0, 1.34, 6.3, b), c("Entrepuente 3", 1050, 7.70, 12.8, 0, 20.1, 6.3, 8.9, b)],
        "Deep tank central, babor": [c("Deep tank central, babor", 350, 3.65, -3.3, -4.0, 7.8, 1.34, 6.3, m)],
        "Deep tank central, estribor": [c("Deep tank central, estribor", 350, 3.65, -3.3, 4.0, 7.8, 1.34, 6.3, m)],
        "Bodega 2 y entrepuente 2": [c("Bodega 2", 1620, 3.70, -16.3, 0, 17.6, 1.34, 6.3, b), c("Entrepuente 2", 1340, 7.70, -13.0, 0, 25.4, 6.3, 9.1, b)],
        "Bodega 1 y entrepuente 1": [c("Bodega 1", 1390, 4.30, -32.0, 0, 16.6, 1.34, 6.7, b), c("Entrepuente 1", 920, 7.40, -35.0, 0, 23.5, 6.7, 9.7, b)],
        "Deep tank de proa": [c("Deep tank de proa", 360, 3.97, -44.7, 0, 6.9, 0.0, 7.56, b)],
        "Pique de proa": [c("Pique de proa", 100, 4.10, -50.0, 0, 6.0, 0.0, 8.14, b)],
        "Doble fondo 13, babor": [c("Tanque 13, babor", 105, 0.75, 34.4, -3.0, 24.6, 0.0, 1.85, m)],
        "Doble fondo 14, estribor": [c("Tanque 14, estribor", 105, 0.75, 34.4, 3.0, 24.6, 0.0, 1.85, m)],
        "Doble fondo 11, babor": [c("Tanque 11, babor", 70, 0.60, 20.7, -3.5, 11.8, 0.0, 1.34, m)],
        "Doble fondo 12, estribor": [c("Tanque 12, estribor", 70, 0.60, 20.7, 3.5, 11.8, 0.0, 1.34, m)],
        "Doble fondo 7, babor": [c("Tanque 7, babor", 100, 0.60, 7.8, -4.0, 13.0, 0.0, 1.34, m)],
        "Doble fondo 8, estribor": [c("Tanque 8, estribor", 100, 0.60, 7.8, 4.0, 13.0, 0.0, 1.34, m)],
        "Doble fondo 5, babor": [c("Tanque 5, babor", 60, 0.60, -3.3, -3.9, 7.8, 0.0, 1.34, m)],
        "Doble fondo 6, estribor": [c("Tanque 6, estribor", 60, 0.60, -3.3, 3.9, 7.8, 0.0, 1.34, m)],
        "Doble fondo 3, babor": [c("Tanque 3, babor", 130, 0.60, -16.4, -3.9, 17.6, 0.0, 1.34, m)],
        "Doble fondo 4, estribor": [c("Tanque 4, estribor", 130, 0.60, -16.4, 3.9, 17.6, 0.0, 1.34, m)],
        "Doble fondo 2, babor": [c("Tanque 2, babor", 90, 0.65, -32.1, -3.2, 16.6, 0.0, 1.34, m)],
        "Doble fondo 1, estribor": [c("Tanque 1, estribor", 90, 0.65, -32.1, 3.2, 16.6, 0.0, 1.34, m)],
    }


def _sirius():
    b, m = 9.5, 4.75
    c = lambda *d: Cajon(*d)
    return {
        "Tanque 11, popa": [c("Tanque 11, popa", 10.2, 3.48, 23.32, 0, 4.4, 1.87, 4.52, b)],
        "Bodega 2 y entrepuente 2": [c("Bodega 2, refrigerada", 108.6, 1.70, 7.734, 0, 7.0, 1.0, 3.40, b), c("Entrepuente 2, refrigerado", 97.74, 4.49, 10.15, 0, 7.0, 3.40, 5.42, b)],
        "Bodega 1 y entrepuente 1": [c("Bodega 1", 632, 1.96, -3.153, 0, 26.0, 1.0, 3.40, b), c("Entrepuente 1", 583, 4.26, -5.465, 0, 26.0, 3.40, 6.0, b)],
        "Tanque 1, central": [c("Tanque 1, central", 49.3, 3.45, -20.73, 0, 2.8, 0.0, 6.35, b)],
        "Tanque 0, rasel de proa": [c("Tanque 0, rasel de proa", 32, 4.80, -23.65, 0, 4.0, 0.0, 6.87, b)],
        "Tanque 10, babor": [c("Tanque 10, babor", 3.63, 1.72, 20.38, -2.35, 3.3, 1.35, 4.35, m)],
        "Tanque 10, estribor": [c("Tanque 10, estribor", 3.63, 1.72, 20.38, 2.35, 3.3, 1.35, 4.35, m)],
        "Tanque 6, babor": [c("Tanque 6, babor", 8.8, 0.59, 15.8, -1.4, 3.5, 0.09, 1.13, m)],
        "Tanque 6, estribor": [c("Tanque 6, estribor", 8.8, 0.59, 15.8, 1.4, 3.5, 0.09, 1.13, m)],
        "Tanque 5, babor": [c("Tanque 5, babor", 12.7, 0.42, 9.13, -2.6, 8.2, 0.0, 0.96, m)],
        "Tanque 5, central": [c("Tanque 5, central", 20.4, 0.40, 9.5, 0, 8.2, 0.0, 0.96, b)],
        "Tanque 5, estribor": [c("Tanque 5, estribor", 12.7, 0.42, 9.13, 2.6, 8.2, 0.0, 0.96, m)],
        "Tanque 4, babor": [c("Tanque 4, babor", 18.75, 0.41, 0.94, -2.6, 7.8, 0.0, 0.96, m)],
        "Tanque 4, central": [c("Tanque 4, central", 21.0, 0.40, 1.42, 0, 7.8, 0.0, 0.96, b)],
        "Tanque 4, estribor": [c("Tanque 4, estribor", 18.75, 0.41, 0.94, 2.6, 7.8, 0.0, 0.96, m)],
        "Tanque 3, babor": [c("Tanque 3, babor", 17.9, 0.42, -5.93, -2.6, 8.3, 0.0, 0.96, m)],
        "Tanque 3, central": [c("Tanque 3, central", 21.0, 0.40, -6.65, 0, 8.3, 0.0, 0.96, b)],
        "Tanque 3, estribor": [c("Tanque 3, estribor", 17.9, 0.42, -5.93, 2.6, 8.3, 0.0, 0.96, m)],
        "Tanque 2, babor": [c("Tanque 2, babor", 17.15, 0.41, -14.35, -0.95, 8.7, 0.0, 0.96, m)],
        "Tanque 2, estribor": [c("Tanque 2, estribor", 17.15, 0.41, -14.35, 0.95, 8.7, 0.0, 0.96, m)],
    }


COMPARTIMENTOS = {"Buque Echo": _echo(), "Buque Sirius": _sirius()}
# Cubierta hasta la que se mide la línea de margen: puntal de las tablas A.1 (cubierta superior) y B.1
CIERRE = {"Buque Echo": 6.15, "Buque Sirius": 5.35}


class Hundido(Exception):
    """El empuje que queda no basta: el agua llega a la cubierta antes del equilibrio."""


def intacto(b, cpp, cpr, kg):
    asiento, medio = cpp - cpr, (cpp + cpr) / 2
    cm = medio + asiento * b.h("XF", medio) / b.epp
    cm = medio + asiento * b.h("XF", cm) / b.epp
    d, vol, kc, km = (b.h(k, cm) for k in ("Despl", "Vol", "KC", "KMT"))
    il = b.h("KML", cm) * vol
    mu = d * (kc + b.h("KML", cm) - kg) / (100 * b.epp)
    return {"Cm": cm, "D": d, "Vol": vol, "KC": kc, "KM": km, "KG": kg, "GM": km - kg, "Mu": mu, "IL": il, "Cpp": cpp, "Cpr": cpr,
            "XG": b.h("XC", cm) + asiento * 100 * mu / d}


def inundar(b, cpp, cpr, kg, cajones):
    """Equilibrio con avería. `cajones` es una lista de (Cajon, permeabilidad)."""
    ini = intacto(b, cpp, cpr, kg)
    d, vol = ini["D"], ini["D"] / GAMMA

    def perdido(c):
        return sum(mu * k.lleno(c)[0] for k, mu in cajones)

    # Inmersión paralela: calado en el que el empuje sin la zona inundada iguala al desplazamiento (10.11)
    resto = lambda c: b.h("Despl", c) - GAMMA * perdido(c) - d
    bajo, alto = ini["Cm"], b.puntal
    if resto(alto) < 0:
        raise Hundido
    for _ in range(60):
        medio = (bajo + alto) / 2
        bajo, alto = (medio, alto) if resto(medio) < 0 else (bajo, medio)
    cm = (bajo + alto) / 2

    partes = [(k, mu, *k.lleno(cm)) for k, mu in cajones]
    v = sum(mu * q for _, mu, q, _, _ in partes)
    total = vol + v
    momento = lambda f: sum(mu * q * f(k, z) for k, mu, q, z, _ in partes)
    kc = (total * b.h("KC", cm) - momento(lambda k, z: z)) / vol                 # (10.6), en vertical
    xc = (total * b.h("XC", cm) - momento(lambda k, z: k.x)) / vol               # (10.6)
    yc = -momento(lambda k, z: k.y) / vol                                        # (10.21)

    sup, xf = b.h("Tc", cm) * 100 / GAMMA, b.h("XF", cm)
    s = sum(mu * a for _, mu, _, _, a in partes)
    intacta = sup - s
    if intacta <= 0:
        raise Hundido
    xf1 = (sup * xf - sum(mu * a * k.x for k, mu, _, _, a in partes)) / intacta  # (10.43)
    yf1 = -sum(mu * a * k.y for k, mu, _, _, a in partes) / intacta              # (10.46)
    it = (b.h("KMT", cm) - b.h("KC", cm)) * total - sum(mu * (k.inercias[0] + a * k.y ** 2) for k, mu, _, _, a in partes if a) - intacta * yf1 ** 2          # (10.57)
    il = b.h("KML", cm) * total - sum(mu * (k.inercias[1] + a * (k.x - xf) ** 2) for k, mu, _, _, a in partes if a) - intacta * (xf1 - xf) ** 2   # (10.60)
    gm = kc + it / vol - kg                                                      # (10.68)
    mu1 = d * (kc + il / vol - kg) / (100 * b.epp)                               # (10.81)
    if mu1 <= 0:
        raise Hundido
    asiento = d * (ini["XG"] - xc) / (100 * mu1)
    pp = cm + asiento * (0.5 - xf1 / b.epp)
    pr = cm - asiento * (0.5 + xf1 / b.epp)
    if abs(yc) < 1e-9:
        escora = 0.0 if gm > 0 else None
    else:
        escora = math.degrees(math.atan(-yc / gm)) if gm > 0 else None           # (10.34): hacia la banda inundada
    return {"ini": ini, "Cm": cm, "IP": (cm - ini["Cm"]) * 100, "v": sum(mu * k.lleno(ini["Cm"])[0] for k, mu in cajones), "Cpp": pp, "Cpr": pr, "Asiento": asiento,
            "KC": kc, "r": it / vol, "GM": gm, "Mu": mu1, "S": sup, "s": s, "XF1": xf1, "YF1": yf1, "XC": xc, "YC": yc, "D": d, "KG": kg, "escora": escora, "partes": partes}


def peso_anadido(b, e):
    """El agua embarcada como peso, con la de libre comunicación, y su curva GZ (10.9). None fuera de las curvas KN."""
    tan = math.tan(math.radians(e["escora"])) if e["escora"] is not None else 0.0
    p = mz = my = sl = 0.0
    for k, mu, q, z, a in e["partes"]:
        sube = e["Asiento"] * (k.x - e["XF1"]) / b.epp + tan * (k.y - e["YF1"]) if a else 0.0
        extra = max(-q, min(a * sube, k.vol - q))
        w = GAMMA * mu * (q + extra)
        p, my = p + w, my + w * k.y
        mz += GAMMA * mu * (q * z + extra * (e["Cm"] + sube / 2))
        sl += GAMMA * mu * k.inercias[0] if a else 0.0
    d = e["D"] + p
    t = {"p": p, "D": d, "KG": (e["D"] * e["KG"] + mz + sl) / d, "YG": my / d, "curva": None}
    tabla = b.df_kn["Despl"]
    if tabla.min() <= d <= tabla.max() * 1.005:
        cm = b.calado(d)
        t["curva"] = CurvaGZ(d, t["KG"], b.df_kn, b.h("KMT", cm), t["YG"])
    return t
