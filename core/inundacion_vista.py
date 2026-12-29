import math

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from core.buque_svg import LAMINA
from core.contornos import ECHO_PERFIL, ECHO_PLANTA, SIRIUS_PERFIL, SIRIUS_PLANTA
from core.estabilidad import CurvaGZ
from core.escora_svg import renderizar_vista_frontal_svg
from core.inundacion import CIERRE, COMPARTIMENTOS, GAMMA, MARGEN, Hundido, intacto, inundar, peso_anadido
from core.marco import AJUSTE, imagen, incrusta, titulo
from core.varada_vista import AZUL, GRIS, ROJO, _buque, _grafica, cambio, num

# Calados, KG y avería de partida
PARTIDA = {
    "Buque Sirius": (3.40, 3.20, 3.40, "Bodega 2 y entrepuente 2"),
    "Buque Echo": (5.00, 4.60, 6.20, "Bodega 1 y entrepuente 1"),
}
CONTORNOS = {"echo": (ECHO_PERFIL, ECHO_PLANTA), "sirius": (SIRIUS_PERFIL, SIRIUS_PLANTA)}
PLANTA = {"echo": 457, "sirius": 362}
AGUA = "#0369A1"


def _dibujo(b, antes, ahora, cajones):
    """Perfil con el agua dentro y fuera, y planta con lo que se ha inundado."""
    nombre = b.nombre.split()[-1].lower()
    alto, x_pp, x_pr, y_q, y_cub, puntal, y_sup = LAMINA[nombre]
    px_m = (y_q - y_cub) / puntal
    agua = lambda c, x: y_q - (c[0] + (c[1] - c[0]) * (x - x_pp) / (x_pr - x_pp)) * px_m
    (i0, d0), (i1, d1) = ((agua(c, 0), agua(c, 1400)) for c in (antes, ahora))
    fondo = y_q + 26
    perfil, planta = CONTORNOS[nombre]
    poli = lambda forma, estilo: f'<polygon points="{" ".join(f"{x},{y}" for x, y in forma)}" {estilo}/>'
    dentro = "".join(poli(perfil[k.contorno], f'fill="{AGUA}" fill-opacity=".62"') for k in cajones)
    borde = "".join(poli(perfil[k.contorno], f'fill="none" stroke="{ROJO}" stroke-width="3"') for k in cajones)
    # Los compartimentos que no salen en la planta se ven solo en el perfil
    arriba = "".join(poli(planta[k.contorno], f'fill="{AGUA}" fill-opacity=".5" stroke="{ROJO}" stroke-width="3"') for k in cajones if k.contorno in planta)
    dy, hp = fondo + 60, PLANTA[nombre]
    vista = f'<g transform="translate(0,{dy})"><image href="{imagen(f"core/simulador/{nombre}-planta.webp")}" width="1400" height="{hp}" preserveAspectRatio="none"/>{arriba}</g>' if arriba else ""
    total = dy + hp + 6 if arriba else fondo + 48
    incrusta(f"""<div style="font-family:Maestra,sans-serif;background:#F7F9FA;border:1px solid #DCE4E8;border-radius:8px;padding:10px;">
<svg viewBox="0 {y_sup - 8} 1400 {total - y_sup + 8:.0f}" style="display:block;width:100%;" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Perfil del buque con los compartimentos inundados">
<defs><clipPath id="s"><rect y="{y_sup}" width="1400" height="{y_q + 4 - y_sup:.0f}"/></clipPath>
<clipPath id="w"><polygon points="0,{i1:.1f} 1400,{d1:.1f} 1400,{fondo} 0,{fondo}"/></clipPath></defs>
<rect y="{y_sup - 8}" width="1400" height="{total - y_sup + 8:.0f}" fill="#FFF"/>
<image href="{imagen(f'assets/{nombre}_perfil.png')}" width="1400" height="{alto}" preserveAspectRatio="none" clip-path="url(#s)"/>
<polygon points="0,{i1:.1f} 1400,{d1:.1f} 1400,{fondo} 0,{fondo}" fill="{AZUL}" fill-opacity=".24"/>
<g clip-path="url(#w)">{dentro}</g>{borde}
<line x1="0" y1="{i0:.1f}" x2="1400" y2="{d0:.1f}" stroke="{GRIS}" stroke-width="2.5" stroke-dasharray="12,8"/>
<line x1="0" y1="{i1:.1f}" x2="1400" y2="{d1:.1f}" stroke="{AZUL}" stroke-width="3.5"/>
<g font-size="22" font-weight="bold" fill="{AGUA}"><text x="16" y="{fondo + 33}">Popa {num(ahora[0])} m</text><text x="1384" y="{fondo + 33}" text-anchor="end">Proa {num(ahora[1])} m</text></g>
<text x="700" y="{fondo + 33}" font-size="19" fill="{GRIS}" text-anchor="middle">- - -  flotación antes de la avería</text>
{vista}</svg></div>{AJUSTE}""", 420)


def render_inundacion():
    titulo("Simulador de inundación")
    c1, c2 = st.columns([1, 2])
    nombre = c1.selectbox("Embarcación", list(PARTIDA), key="inun_buque")
    b, comp = _buque(nombre), COMPARTIMENTOS[nombre]
    cpp0, cpr0, kg0, averia = PARTIDA[nombre]
    elegidos = c2.multiselect("Compartimentos inundados", list(comp), [averia], key=f"inun_{nombre}_c", placeholder="Elige uno o varios")
    st.markdown("**El buque antes de la avería**")
    a, d, e_ = st.columns(3)
    cpp = a.number_input("Calado de popa, Cpp (m)", 0.5, b.puntal, cpp0, 0.05, format="%.2f", key=f"inun_{nombre}_pp")
    cpr = d.number_input("Calado de proa, Cpr (m)", 0.5, b.puntal, cpr0, 0.05, format="%.2f", key=f"inun_{nombre}_pr")
    kg = e_.number_input("KG corregido por superficies libres (m)", 0.5, b.puntal * 1.5, kg0, 0.05, format="%.2f", key=f"inun_{nombre}_kg")
    p1, p2 = st.columns(2)
    mu_c = p1.slider("Permeabilidad de las bodegas (%)", 0, 100, 60, 5, key=f"inun_{nombre}_mc", help="La parte del volumen que puede ocupar el agua. El libro orienta (p. 244): 60 % en espacios de carga. Una bodega vacía se acerca al 100 %.")
    mu_t = p2.slider("Permeabilidad de los tanques (%)", 0, 100, 95, 5, key=f"inun_{nombre}_mt", help="El libro orienta (p. 244): de 0 a 95 %. Un tanque que ya estaba lleno no admite más agua: 0 %.")

    ini = intacto(b, cpp, cpr, kg)
    if not b.cm[0] <= ini["Cm"] <= b.cm[-1]:
        st.warning(f"El calado medio, {num(ini['Cm'])} m, se sale de las tablas del {b.nombre}: de {num(b.cm[0])} a {num(b.cm[-1])} m.")
        return
    if ini["GM"] <= 0:
        st.error("El buque ya tiene GM negativo antes de la avería. Revisa el KG.")
        return
    cajones = [(k, (mu_c if c.startswith("Bodega") else mu_t) / 100) for c in elegidos for k in comp[c]]
    formas = [k for k, _ in cajones]
    try:
        e = inundar(b, cpp, cpr, kg, cajones)
    except Hundido:
        e = None
    if e is None or max(e["Cpp"], e["Cpr"]) > b.puntal:
        _dibujo(b, (cpp, cpr), (cpp, cpr), formas)
        if e is None:
            st.error("**El buque se hunde.** Con esa inundación, el empuje que queda no iguala el peso ni con el agua en la cubierta.")
        else:
            st.error(f"**La cubierta de {'proa' if e['Cpr'] > e['Cpp'] else 'popa'} queda bajo el agua** antes de llegar al equilibrio. A partir de ahí el agua entra por arriba y la inundación sigue: el buque se pierde.")
        st.caption("Prueba con menos compartimentos, menos permeabilidad o menos calado de partida.")
        _nota()
        return

    agua = peso_anadido(b, e)
    _dibujo(b, (cpp, cpr), (e["Cpp"], e["Cpr"]), formas)
    escora, curva = e["escora"], agua["curva"]
    grande = escora is None or abs(escora) > 10
    if grande and curva is not None:
        escora = None if curva.equilibrio is None else math.copysign(curva.equilibrio, agua["YG"] or 1.0)
    m = st.columns(5)
    m[0].metric("Agua embarcada", f"{num(agua['p'], 0)} t")
    m[1].metric("Calado de popa", f"{num(e['Cpp'])} m", cambio((e["Cpp"] - cpp) * 100, 0, "cm"), delta_color="off")
    m[2].metric("Calado de proa", f"{num(e['Cpr'])} m", cambio((e["Cpr"] - cpr) * 100, 0, "cm"), delta_color="off")
    m[3].metric("GM con avería", f"{num(e['GM'])} m", cambio(e["GM"] - e["ini"]["GM"], 2, "m"), delta_color="off")
    m[4].metric("Escora", "—" if escora is None else "adrizado" if abs(escora) < 0.05 else f"{num(abs(escora), 1)}° a Er o Br" if abs(agua["YG"]) < 1e-6 else f"{num(abs(escora), 1)}° a {'Er' if escora > 0 else 'Br'}")

    # Línea de margen: en las perpendiculares, donde el casco es estrecho, y en la maestra, con lo que baja el costado por la escora
    baja = b.manga / 2 * math.tan(math.radians(abs(escora or 0)))
    libre = CIERRE[nombre] - MARGEN - max(e["Cpp"], e["Cpr"], (e["Cpp"] + e["Cpr"]) / 2 + baja)
    if e["GM"] <= 0:
        st.error("GM negativo con la avería: el buque no se sostiene adrizado." + (" Según la curva GZ no hay ángulo de equilibrio: se tumba." if curva is not None and curva.equilibrio is None else ""))
    elif escora is None:
        st.error("Según la curva GZ no hay ángulo de equilibrio: el buque se tumba.")
    elif not elegidos or agua["p"] < 0.05:
        st.info("Sin agua embarcada. Elige un compartimento o sube la permeabilidad.")
    elif libre < 0:
        st.warning(f"El buque flota, pero la **línea de margen queda sumergida** {num(-libre * 100, 0)} cm: pasa del límite admisible tras una inundación.")
    elif abs(escora) > 10:
        st.warning(f"El buque sigue a flote, pero con {num(abs(escora), 1)}° de escora y {num(e['GM'])} m de GM. Quedan {num(libre * 100, 0)} cm hasta la línea de margen.")
    else:
        st.success(f"El buque aguanta: quedan {num(libre * 100, 0)} cm hasta la línea de margen, con {num(e['GM'])} m de GM.")
    if e["Cm"] > b.cm[-1]:
        st.caption(f"El calado medio final, {num(e['Cm'])} m, pasa del último de las tablas, {num(b.cm[-1])} m: los resultados están extrapolados y son orientativos.")
    if grande and e["escora"] is not None and curva is not None:
        st.caption(f"Escora según la curva GZ. La fórmula de la estabilidad inicial (10.34) daría {num(abs(e['escora']), 1)}°, pero solo vale para escoras pequeñas.")
    elif grande and curva is None:
        st.caption("Con más de 10° la fórmula de la estabilidad inicial ya no es exacta: toma esa escora como orientativa.")

    g1, g2 = st.columns(2)
    with g1:
        st.markdown("**Curva GZ, antes y después**")
        if curva is None:
            st.info("Con el agua embarcada, el desplazamiento se sale de las curvas KN del libro y no se puede trazar la curva.")
        else:
            sana = CurvaGZ(ini["D"], kg, b.df_kn, ini["KM"])
            fig = go.Figure()
            for q, texto, color, raya in ((sana, "Sin avería", GRIS, "dash"), (curva, "Con avería", AZUL, "solid")):
                x = list(range(0, q.angulo_max + 1))
                fig.add_trace(go.Scatter(x=x, y=q.gz(x), name=texto, line=dict(color=color, width=3, dash=raya), hovertemplate="%{x}°: %{y:.2f} m"))
            fig.add_hline(y=0, line_color="#2C3539", line_width=1.5)
            _grafica(fig, "Escora [grados]", "GZ [m]")
    with g2:
        st.markdown("**La escora**")
        if escora is None:
            st.info("No hay escora de equilibrio que dibujar.")
        else:
            renderizar_vista_frontal_svg(nombre, escora, e["GM"], agua["YG"])

    with st.expander("El cálculo, paso a paso"):
        st.dataframe(pd.DataFrame([
            ("Desplazamiento, que no varía", "D", f"{num(e['D'], 1)} t", ""),
            ("Volumen inundado hasta la flotación inicial", "v", f"{num(e['v'], 1)} m³", ""),
            ("Superficie de flotación final, sin avería", "S", f"{num(e['S'], 1)} m²", ""),
            ("Superficie de flotación inundada", "s", f"{num(e['s'], 1)} m²", ""),
            ("Inmersión paralela", "IP", f"{num(e['IP'], 1)} cm", "10.11"),
            ("Calado medio final", "Cm", f"{num(e['Cm'], 3)} m", "(10.39)"),
            ("Centro de la flotación intacta", "⊗F₁", f"{num(e['XF1'], 3, True)} m", "(10.43)"),
            ("Centro de carena, longitudinal", "⊗C′", f"{num(e['XC'], 3, True)} m", "(10.6)"),
            ("Centro de carena, transversal", "℄C′", f"{num(e['YC'], 3, True)} m", "(10.21)"),
            ("Altura del centro de carena", "KC′", f"{num(e['KC'], 3)} m", "(10.6)"),
            ("Radio metacéntrico transversal", "r′", f"{num(e['r'], 3)} m", "(10.57) y (10.58)"),
            ("Altura metacéntrica con avería", "GM′", f"{num(e['GM'], 3)} m", "(10.68)"),
            ("Momento unitario con avería", "Mu′", f"{num(e['Mu'])} t·m/cm", "(10.81)"),
            ("Asiento final", "A", f"{num(e['Asiento'], 3, True)} m", "(10.82)"),
            ("Agua embarcada, con la de libre comunicación", "p", f"{num(agua['p'], 1)} t", "(10.90)"),
        ], columns=["Dato", "Símbolo", "Valor", "En el libro"]), hide_index=True, width="stretch", height=562)
        st.caption(f"Densidad del agua, {num(GAMMA, 3)} t/m³. ⊗ positivo a popa y ℄ positivo a estribor.")
    _nota()


def _nota():
    st.caption("El libro da el volumen y el centro de gravedad de cada compartimento, pero no sus formas: aquí son cajones con las medidas de los planos y ese volumen. "
               "La bodega y su entrepuente se inundan juntos, como si la escotilla no fuera estanca. No está la cámara de máquinas, porque el libro no da su volumen.")
    st.caption("Método del capítulo 10 y datos de los apéndices de Joan Olivella Puig, *Teoría del buque. Estabilidad, varada e inundación*. Herramienta para estudiar: no sirve para decidir a bordo.")
