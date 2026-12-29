"""Informe del buque en PDF: flotación, estabilidad y pesos de la condición de carga actual."""
import io
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

from core.buque_svg import LAMINA
from core.contornos import ECHO_PERFIL, ECHO_PLANTA, SIRIUS_PERFIL, SIRIUS_PLANTA
from core.tanques_svg import COLORES_TIPO, _color

AZUL, AGUA, TINTA, GRIS, LINEA = (0, 134, 195), (3, 105, 161), (15, 23, 42), (71, 85, 105), (203, 213, 225)
VERDE, ROJO, CARENA = (21, 128, 61), (185, 28, 28), (15, 118, 110)
M, ANCHO = 15, 180  # margen y ancho útil, en mm


def _n(valor, decimales=3, signo=False):
    """Número a la española: 1.485,9"""
    t = f"{valor:{'+' if signo else ''},.{decimales}f}"
    if float(t.replace(",", "")) == 0:
        t = t.lstrip("+-")
    return t.replace(",", "_").replace(".", ",").replace("_", ".")


@lru_cache(maxsize=2)
def _perfil(nombre):
    """El perfil del libro, sin el título ni las cotas."""
    alto, _, _, y_q, _, _, y_sup = LAMINA[nombre]
    im = Image.open(Path(__file__).parent.parent / "assets" / f"{nombre}_perfil.png").convert("L")
    k = im.width / 1400, im.height / alto
    im = im.crop((0, round(y_sup * k[1]), im.width, round((y_q + 4) * k[1])))
    salida = io.BytesIO()
    im.save(salida, "PNG", optimize=True)
    return salida.getvalue()


# Planta con las mismas medidas que los contornos: imagen y alto para 1.400 de ancho
PLANTA = {"echo": ("echo-planta.webp", 457), "sirius": ("sirius-planta.webp", 362)}
CONTORNOS = {"echo": (ECHO_PERFIL, ECHO_PLANTA), "sirius": (SIRIUS_PERFIL, SIRIUS_PLANTA)}


@lru_cache(maxsize=2)
def _planta(nombre):
    im = Image.open(Path(__file__).parent / "simulador" / PLANTA[nombre][0]).convert("L")
    salida = io.BytesIO()
    im.save(salida, "PNG", optimize=True)
    return salida.getvalue()


def _bajo(puntos, nivel):
    """La parte de un contorno que queda por debajo de un nivel (y crece hacia abajo)."""
    salida = []
    for (x1, y1), (x2, y2) in zip(puntos, puntos[1:] + puntos[:1]):
        if y1 >= nivel:
            salida.append((x1, y1))
        if (y1 >= nivel) != (y2 >= nivel):
            salida.append((x1 + (x2 - x1) * (nivel - y1) / (y2 - y1), nivel))
    return salida


def _hex(color):
    return tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))


def generar_pdf(buque, fecha, medidas, res, curva, criterio, df, kg, ggv, gm, xg, yg, escora, avisos):
    """Devuelve los bytes del PDF. `medidas` son eslora, manga, puntal y calado de verano."""
    from fpdf import FPDF

    epp, manga, puntal, c_verano = medidas
    nombre = "echo" if "Echo" in buque else "sirius"

    class Informe(FPDF):
        def footer(self):
            self.set_y(-15)
            self.set_font("helvetica", "", 7.5)
            self.set_text_color(*GRIS)
            self.multi_cell(0, 3.6, "Según Joan Olivella Puig, Teoría del buque. Flotabilidad y estabilidad, Edicions UPC. "
                            f"Herramienta para estudiar: no sirve para decidir a bordo.\nPágina {self.page_no()} de {{nb}}", align="C")

    p = Informe(format="A4")
    p.set_margins(M, 14, M)
    p.set_auto_page_break(False)
    p.set_title(f"Informe del {buque}")
    p.set_lang("es")
    p.add_page()

    def texto(x, y, t, tam=9, color=TINTA, estilo="", ancho=0, lado="L"):
        p.set_font("helvetica", estilo, tam)
        p.set_text_color(*color)
        p.set_xy(x, y)
        p.cell(ancho, tam * 0.45, t, align=lado)

    def apartado(x, y, t, ancho):
        texto(x, y, t, 11, TINTA, "B")
        p.set_draw_color(*AZUL)
        p.set_line_width(0.5)
        p.line(x, y + 6.2, x + ancho, y + 6.2)
        return y + 8

    def lista(x, y, filas, ancho):
        p.set_line_width(0.15)
        for fila in filas:
            etiqueta, valor, color = (*fila, TINTA)[:3]
            texto(x, y, etiqueta, 9, GRIS)
            texto(x, y, valor, 9, color, "B", ancho, "R")
            p.set_draw_color(*LINEA)
            p.line(x, y + 5, x + ancho, y + 5)
            y += 6
        return y

    # Cabecera
    texto(M, 13, "INFORME DE FLOTABILIDAD Y ESTABILIDAD", 16, TINTA, "B", ANCHO, "C")
    texto(M, 21.5, buque.upper(), 12, AZUL, "B", ANCHO, "C")
    texto(M, 27.5, f"Condición de carga actual. {fecha}", 9, GRIS, "", ANCHO, "C")

    # El buque a flote
    alto, x_pp, x_pr, y_q, y_cub, pun, y_sup = LAMINA[nombre]
    k, y0 = ANCHO / 1400, 35
    fin = y0 + (y_q + 26 - y_sup) * k
    px_m = (y_q - y_cub) / pun

    def agua(x):
        y = y_q - (res["Cpp"] + (res["Cpr"] - res["Cpp"]) * (x - x_pp) / (x_pr - x_pp)) * px_m
        return min(fin, max(y0, y0 + (y - y_sup) * k))

    a, b = agua(0), agua(1400)
    with p.local_context(fill_opacity=0.26):
        p.set_fill_color(*AZUL)
        p.polygon([(M, a), (M + ANCHO, b), (M + ANCHO, fin), (M, fin)], style="F")

    def pinta(puntos, color, x0, arriba, escala, y_ini=0.0, opacidad=1.0):
        if len(puntos) > 2:
            with p.local_context(fill_opacity=opacidad):
                p.set_fill_color(*color)
                p.polygon([(x0 + x * escala, arriba + (y - y_ini) * escala) for x, y in puntos], style="F")

    # Cada tanque con su color y su nivel; en el perfil, babor y estribor comparten contorno
    tanques = {r["Compartimento"]: {"nombre": r["Compartimento"], "tipo": r["Tipo"], "act": r["Peso_Actual_Tm"], "max": r["Peso_Max_Tm"]}
               for _, r in df.iterrows()}
    de_perfil, de_planta = CONTORNOS[nombre]
    grupos = {}
    for n, puntos in de_perfil.items():
        if n in tanques:
            grupos.setdefault(tuple(puntos), []).append(tanques[n])
    for puntos, grupo in grupos.items():
        puntos, maximo = list(puntos), sum(t["max"] for t in grupo)
        alto_t, suelo = max(y for _, y in puntos) - min(y for _, y in puntos), max(y for _, y in puntos)
        pinta(puntos, (255, 255, 255), M, y0, k, y_sup)
        franjas = []
        for color in dict.fromkeys(_color(t) for t in grupo):
            h = alto_t * sum(t["act"] for t in grupo if _color(t) == color) / maximo
            if h > 0:
                franjas.append((suelo - h, color))
                suelo -= h
        # De arriba abajo: cada franja tapa con blanco lo que hay debajo antes de pintar la suya
        for nivel, color in reversed(franjas):
            pinta(_bajo(puntos, nivel), (255, 255, 255), M, y0, k, y_sup)
            pinta(_bajo(puntos, nivel), _hex(color), M, y0, k, y_sup, 0.62)
    with p.local_context(blend_mode="Multiply"):
        p.image(io.BytesIO(_perfil(nombre)), M, y0, ANCHO, (y_q + 4 - y_sup) * k)
    p.set_draw_color(*AGUA)
    p.set_line_width(0.4)
    p.line(M, a, M + ANCHO, b)
    texto(M, fin + 1.5, f"Popa {_n(res['Cpp'])} m", 10, AGUA, "B")
    texto(M, fin + 1.5, f"Medio {_n(res['Cm'])} m", 10, AGUA, "B", ANCHO, "C")
    texto(M, fin + 1.5, f"Proa {_n(res['Cpr'])} m", 10, AGUA, "B", ANCHO, "R")
    y = fin + 8.5

    # Leyenda de los tanques
    p.set_font("helvetica", "", 8)
    ancho_l = sum(p.get_string_width(t) + 8 for t in COLORES_TIPO)
    x = M + (ANCHO - ancho_l) / 2
    for t, color in COLORES_TIPO.items():
        with p.local_context(fill_opacity=0.62):
            p.set_fill_color(*_hex(color))
            p.rect(x, y + 0.3, 3, 3, style="F")
        texto(x + 3.2, y, t, 8, GRIS)
        x += p.get_string_width(t) + 8
    y += 6

    for aviso in avisos:
        p.set_xy(M, y)
        p.set_font("helvetica", "B", 9)
        p.set_text_color(*ROJO)
        p.multi_cell(ANCHO, 4.5, re.sub(r"(\d)\.(\d)", r"\1,\2", aviso))
        y = p.get_y() + 1.5

    # Dos columnas de datos
    col, x2 = 86, M + 94
    total = df["Peso_Actual_Tm"].sum()
    y1 = lista(M, apartado(M, y, "Flotación", col), [
        ("Desplazamiento", f"{_n(total, 1)} t", CARENA), ("Asiento", f"{_n(res['Asiento'], 3, True)} m", AGUA),
        ("Toneladas por centímetro, Tc", f"{_n(res['Tc'], 2)} t/cm"), ("Momento unitario, Mu", f"{_n(res['Mu'], 2)} t·m/cm"),
        ("G desde la maestra (+ a popa)", f"{_n(xg, 3, True)} m"), ("Eslora entre perpendiculares", f"{_n(epp, 2)} m"),
        ("Manga y puntal", f"{_n(manga, 2)} m y {_n(puntal, 2)} m"), ("Calado de verano", f"{_n(c_verano, 2)} m")], col)
    y2 = lista(x2, apartado(x2, y, "Estabilidad", col), [
        ("KM", f"{_n(res['KMT'])} m"), ("KG de los pesos", f"{_n(kg)} m"), ("Corrección por superficies libres", f"{_n(ggv)} m"),
        ("GM corregido", f"{_n(gm)} m", TINTA if gm > 0 else ROJO), ("G desde crujía (+ a estribor)", f"{_n(yg, 3, True)} m"),
        ("Escora", escora), ("GZ máximo", f"{_n(criterio['GZ_max'])} m a {_n(criterio['Ang_GZ_max'], 1)}°"),
        ("Ángulo de inundación", f"{_n(curva.inundacion, 1)}°")], col)

    # Curva GZ y criterio de la IMO
    y = max(y1, y2) + 5
    ini = apartado(M, y, "Curva de brazos adrizantes, GZ (m)", col)
    t = np.arange(0, curva.angulo_max + 0.5, 1.0)
    gz = curva.gz(t)
    sup, inf = max(0.25, gz.max() * 1.1), min(0.0, max(gz.min(), -gz.max() if gz.max() > 0.1 else -0.5) * 1.1)
    gx, gy, gw, gh = M + 9, ini + 2, col - 10, 48

    def ex(g):
        return gx + gw * g / curva.angulo_max

    def ey(v):
        return gy + gh * (sup - max(inf, v)) / (sup - inf)

    paso = next((s for s in (0.05, 0.1, 0.2, 0.25, 0.5, 1.0) if (sup - inf) / s <= 7), 2.0)
    p.set_line_width(0.15)
    for v in np.arange(np.ceil(inf / paso) * paso, sup, paso):
        p.set_draw_color(*(TINTA if abs(v) < 1e-9 else LINEA))
        p.line(gx, ey(v), gx + gw, ey(v))
        texto(M, ey(v) - 1.6, _n(v, 2), 7, GRIS, "", 8, "R")
    for g in range(0, curva.angulo_max + 1, 10):
        texto(ex(g) - 5, gy + gh + 1, f"{g}°", 7, GRIS, "", 10, "C")
    p.set_draw_color(*AGUA)
    p.set_dash_pattern(1, 1)
    if curva.inundacion <= curva.angulo_max:
        p.line(ex(curva.inundacion), gy, ex(curva.inundacion), gy + gh)
        texto(ex(curva.inundacion) + 1, gy, "inundación", 7, AGUA)
    p.set_dash_pattern()
    p.set_draw_color(*AZUL)
    p.set_line_width(0.6)
    for i in range(len(t) - 1):  # lo que se sale por abajo del gráfico no se dibuja
        if max(gz[i], gz[i + 1]) > inf:
            p.line(ex(t[i]), ey(gz[i]), ex(t[i + 1]), ey(gz[i + 1]))

    lim = _n(criterio["Limite"], 1).removesuffix(",0")
    filas = [
        ("Área de 0° a 30°, mín. 0,055", f"{_n(criterio['Area_0_30'])} m·rad", criterio["Cumple_0_30"]),
        (f"Área de 0° a {lim}°, mín. 0,090", f"{_n(criterio['Area_0_40'])} m·rad", criterio["Cumple_0_40"]),
        (f"Área de 30° a {lim}°, mín. 0,030", f"{_n(criterio['Area_30_40'])} m·rad", criterio["Cumple_30_40"]),
        ("GZ a 30° o más, mín. 0,200", f"{_n(criterio['GZ_30'])} m", criterio["Cumple_GZ_30"]),
        ("GZ máximo, a 25° o más", f"{_n(criterio['Ang_GZ_max'], 1)}°", criterio["Cumple_Ang"]),
        ("GM corregido, mín. 0,150", f"{_n(criterio['GM_corr'])} m", criterio["Cumple_GM"]),
    ]
    yi = lista(x2, apartado(x2, y, "Criterio de la IMO", col), [(e, v, VERDE if ok else ROJO) for e, v, ok in filas], col)
    cumple = all(f[2] for f in filas)
    texto(x2, yi + 3, "CUMPLE todos los puntos" if cumple else "NO CUMPLE: los puntos en rojo", 10, VERDE if cumple else ROJO, "B")

    # Planta, en lo que queda de página
    imagen, alto_p = PLANTA[nombre]
    y = max(ini + 57, yi + 9)
    texto(M, y, "Planta de los tanques: babor arriba, proa a la derecha", 8, GRIS, "", ANCHO, "C")
    y += 4.5
    kp = min(k, (279 - y) / alto_p)
    xp = M + (ANCHO - 1400 * kp) / 2
    for n, puntos in de_planta.items():
        if n in tanques and tanques[n]["act"] > 0:
            pinta(puntos, _hex(_color(tanques[n])), xp, y, kp, opacidad=0.2 + 0.45 * min(1.0, tanques[n]["act"] / tanques[n]["max"]))
    with p.local_context(blend_mode="Multiply"):
        p.image(io.BytesIO(_planta(nombre)), xp, y, 1400 * kp, alto_p * kp)

    # Pesos a bordo
    p.set_auto_page_break(True, 20)
    p.add_page()
    y = apartado(M, 14, "Pesos a bordo", ANCHO)
    p.set_xy(M, y)
    p.set_draw_color(*LINEA)
    p.set_line_width(0.15)
    cols = (("Compartimento", 52, "L"), ("Peso, t", 22, "R"), ("Llenado", 18, "R"), ("KG, m", 20, "R"),
            ("Maestra, m", 23, "R"), ("Crujía, m", 21, "R"), ("Sup. libre, t·m", 24, "R"))

    def fila(valores, estilo="", fondo=None):
        p.set_font("helvetica", estilo, 8.5)
        p.set_text_color(*TINTA)
        if fondo:
            p.set_fill_color(*fondo)
        for v, (_, w, lado) in zip(valores, cols):
            p.cell(w, 6, v, border="B", align=lado, fill=bool(fondo))
        p.ln(6)

    fila([c[0] for c in cols], "B", (226, 232, 240))
    for _, r in df[df["Peso_Actual_Tm"] > 0].iterrows():
        fila([r["Compartimento"], _n(r["Peso_Actual_Tm"], 2),
              "" if r["Tipo"] == "Fijo" else f"{_n(100 * r['Peso_Actual_Tm'] / r['Peso_Max_Tm'], 0)} %",
              _n(r["KG_m"]), _n(r["XG_m"], 3, True), _n(r["YG_m"], 3, True), _n(r["SL_Tm_m"], 2) if r["SL_Tm_m"] > 0 else ""])
    fila(["Total", _n(total, 2), "", _n(kg), _n(xg, 3, True), _n(yg, 3, True), _n(df["SL_Tm_m"].sum(), 2)], "B", (241, 245, 249))
    p.ln(2)
    p.set_font("helvetica", "", 8)
    p.set_text_color(*GRIS)
    nota = "Distancias a la cuaderna maestra, positivas a popa. Distancias a crujía, positivas a estribor."
    if nombre == "sirius":
        nota += (" Los tanques 2, 6, 10 y 11 a medio llenar van según las curvas de sonda del libro (pp. 289 y 290)."
                 " Los tanques 0, 6 a 11 y los laterales del 5 están exceptuados de la corrección por superficies libres (p. 287).")
    p.multi_cell(ANCHO, 4, nota)
    return bytes(p.output())
