import math

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from core.buque_svg import LAMINA
from core.marco import AJUSTE, imagen, incrusta, titulo
from core.varada import Buque, Varada, en_dique

# Nombre: eslora, manga, puntal, calados y KG de partida, ⊗V de partida
BUQUES = {
    "Buque Sirius": (50.90, 9.50, 5.35, 4.10, 3.90, 3.40, -18.0),
    "Buque Echo": (110.00, 17.30, 8.90, 5.60, 5.20, 6.20, -40.0),
}
AZUL, ROJO, GRIS = "#0086C3", "#B42318", "#5B676D"


def num(v, decimales=2, signo=False):
    t = f"{v:+,.{decimales}f}" if signo else f"{v:,.{decimales}f}"
    if float(f"{v:.{decimales}f}") == 0:
        t = t.lstrip("+-")
    return t.translate(str.maketrans(",.", ".,")).replace("-", "−")


def cambio(v, decimales, unidad):
    """Variación para st.metric, que solo reconoce el signo menos del teclado para girar la flecha."""
    t = num(v, decimales, True).replace("−", "-")
    return f"{t} {unidad}" if t[0] in "+-" else None


def lugar(x):
    return "en la maestra" if abs(x) < 0.05 else f"{num(abs(x), 1)} m a {'popa' if x > 0 else 'proa'}"


@st.cache_resource
def _buque(nombre):
    epp, manga, puntal = BUQUES[nombre][:3]
    corto = nombre.split()[-1].lower()
    return Buque(nombre, epp, manga, puntal, pd.read_csv(f"data/{corto}_ch.csv"), pd.read_csv(f"data/{corto}_kn.csv"))


def _perfil(b, antes, ahora, xv, reaccion, dique=False):
    """El buque quieto y el agua que baja, como en las figuras del libro."""
    nombre = b.nombre.split()[-1].lower()
    alto, x_pp, x_pr, y_q, y_cub, puntal, y_sup = LAMINA[nombre]
    px_m = (y_q - y_cub) / puntal
    ex = lambda x: (x_pp + x_pr) / 2 - x / b.epp * (x_pr - x_pp)
    agua = lambda c, x: y_q - (c[0] + (c[1] - c[0]) * (x - x_pp) / (x_pr - x_pp)) * px_m
    v, fondo = ex(xv), y_q + 92
    (i0, d0), (i1, d1) = ((agua(c, 0), agua(c, 1400)) for c in (antes, ahora))
    roca = (f'<rect x="{v - 22:.0f}" y="{y_q + 3}" width="44" height="{fondo - y_q - 3:.0f}" fill="#8A6F4D"/>' if dique else
            f'<path d="M{v - 125:.0f},{fondo} Q{v - 62:.0f},{y_q + 58} {v - 34:.0f},{y_q + 16} Q{v - 14:.0f},{y_q + 1} {v + 8:.0f},{y_q + 3} Q{v + 38:.0f},{y_q + 10} {v + 62:.0f},{y_q + 52} Q{v + 88:.0f},{y_q + 78} {v + 135:.0f},{fondo} Z" fill="#8A7B66"/>')
    flecha = "" if reaccion < 0.05 else (f'<line x1="{v:.1f}" y1="{y_q + 74}" x2="{v:.1f}" y2="{y_q + 20}" stroke="{ROJO}" stroke-width="6"/>'
                                         f'<path d="M{v - 12:.1f},{y_q + 24} h24 l-12,-22 Z" fill="{ROJO}"/>')
    lado = -1 if v > 1080 else 1
    etiqueta = f'R = {num(reaccion, 1)} t' if reaccion >= 0.05 else "V"
    incrusta(f"""<div style="font-family:Maestra,sans-serif;background:#F7F9FA;border:1px solid #DCE4E8;border-radius:8px;padding:10px;">
<svg viewBox="0 {y_sup - 8} 1400 {fondo + 48 - y_sup:.0f}" style="display:block;width:100%;max-height:390px;" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Perfil del buque varado {lugar(xv)}">
<defs><clipPath id="s"><rect y="{y_sup}" width="1400" height="{y_q + 4 - y_sup:.0f}"/></clipPath></defs>
<rect y="{y_sup - 8}" width="1400" height="{fondo + 48 - y_sup:.0f}" fill="#FFF"/>
<image href="{imagen(f'assets/{nombre}_perfil.png')}" width="1400" height="{alto}" preserveAspectRatio="none" clip-path="url(#s)"/>
<polygon points="0,{i1:.1f} 1400,{d1:.1f} 1400,{fondo} 0,{fondo}" fill="{AZUL}" fill-opacity=".24"/>
<rect y="{fondo}" width="1400" height="6" fill="#8A7B66"/>{roca}
<line x1="0" y1="{i0:.1f}" x2="1400" y2="{d0:.1f}" stroke="{GRIS}" stroke-width="2.5" stroke-dasharray="12,8"/>
<line x1="0" y1="{i1:.1f}" x2="1400" y2="{d1:.1f}" stroke="{AZUL}" stroke-width="3.5"/>{flecha}
<text x="{v + lado * 30:.0f}" y="{y_q + 50}" font-size="25" font-weight="bold" fill="{ROJO}" stroke="#FFF" stroke-width="5" paint-order="stroke" text-anchor="{'start' if lado > 0 else 'end'}">{etiqueta}</text>
<g font-size="22" font-weight="bold" fill="#0369A1"><text x="16" y="{fondo + 33}">Popa {num(ahora[0])} m</text><text x="1384" y="{fondo + 33}" text-anchor="end">Proa {num(ahora[1])} m</text></g>
<text x="700" y="{fondo + 33}" font-size="19" fill="{GRIS}" text-anchor="middle">- - -  flotación al tocar fondo</text>
</svg></div>{AJUSTE}""", 420)


def _grafica(fig, x, y, alto=330):
    fig.update_layout(xaxis_title=x, yaxis_title=y, plot_bgcolor="#F7F9FA", height=alto, margin=dict(l=40, r=20, t=30, b=40),
                      legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0), separators=",.")
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})


def _entrada(nombre, clave):
    """Calados y KG al tocar fondo; cada buque guarda los suyos."""
    _, _, puntal, cpp, cpr, kg, _ = BUQUES[nombre]
    a, b, c = st.columns(3)
    k = f"{clave}_{nombre}"
    cpp = a.number_input("Calado de popa, Cpp (m)", 0.5, puntal, cpp, 0.05, format="%.2f", key=f"{k}_pp")
    cpr = b.number_input("Calado de proa, Cpr (m)", 0.5, puntal, cpr, 0.05, format="%.2f", key=f"{k}_pr")
    kg = c.number_input("KG corregido por superficies libres (m)", 0.5, puntal * 1.5, kg, 0.05, format="%.2f", key=f"{k}_kg")
    return cpp, cpr, kg


def _marea(b, nombre):
    st.markdown("**El buque al tocar fondo**")
    cpp, cpr, kg = _entrada(nombre, "var")
    mitad = b.epp / 2
    puntos = [mitad] + [i / 2 for i in range(math.ceil(2 * mitad) - 1, -math.ceil(2 * mitad), -1)] + [-mitad]  # de popa a proa, como el dibujo
    c1, c2 = st.columns([2, 1])
    xv = c1.select_slider("Punto de varada, ⊗V", puntos, min(puntos, key=lambda p: abs(p - BUQUES[nombre][6])), format_func=lugar, key=f"var_{nombre}_xv")
    yv = c2.number_input("Separación de crujía, ℄V (m, + a estribor)", -b.manga / 2, b.manga / 2, 0.0, 0.25, format="%.2f", key=f"var_{nombre}_yv")

    v = Varada(b, cpp, cpr, kg, xv, yv)
    if not b.cm[0] <= v.cm <= b.cm[-1]:
        st.warning(f"El calado medio, {num(v.cm)} m, se sale de las tablas del {b.nombre}: de {num(b.cm[0])} a {num(b.cm[-1])} m.")
        return
    tope = v.recorrido[-1]["marea"]
    if tope < 5:
        st.warning("Con estos calados no queda marea que bajar: el cálculo se sale de las tablas o el agua llega a la cubierta.")
        return
    clave = f"var_{nombre}_m"
    st.session_state[clave] = min(st.session_state.get(clave, 30), tope)
    marea = st.slider("Bajada de la marea, ΔI (cm)", 0, tope, key=clave)
    e = v.baja(marea)

    _perfil(b, (cpp, cpr), (e["Cpp"], e["Cpr"]), xv, e["R"])
    m = st.columns(5)
    m[0].metric("Reacción del fondo, R", f"{num(e['R'], 1)} t")
    m[1].metric("Calado de popa", f"{num(e['Cpp'])} m", cambio((e["Cpp"] - cpp) * 100, 1, "cm"), delta_color="off")
    m[2].metric("Calado de proa", f"{num(e['Cpr'])} m", cambio((e["Cpr"] - cpr) * 100, 1, "cm"), delta_color="off")
    m[3].metric("GM", f"{num(e['GM'])} m", cambio(e["GM"] - v.gm, 2, "m"), delta_color="off")
    # Hasta 10°, por la estabilidad inicial (8.19); más allá ya no es exacta y se toma la curva GZ
    inicial = escora = v.escora(e)
    grande = escora is not None and abs(escora) > 10
    if grande:
        eq = v.curva_gz(e).equilibrio
        escora = None if eq is None else math.copysign(eq, inicial)
    m[4].metric("Escora", "—" if escora is None else "adrizado" if abs(escora) < 0.05 else f"{num(abs(escora), 1)}° a {'Er' if escora > 0 else 'Br'}")

    critica = v.marea_critica
    if v.gm <= 0:
        st.error("El buque ya tiene GM negativo antes de varar. Revisa el KG.")
    elif e["GM"] <= 0:
        st.error(f"Estabilidad inicial perdida: GM se anuló cuando la marea había bajado {num(critica, 0)} cm. Si el fondo no sujeta al buque, se tumba.")
    elif critica:
        st.info(f"GM se anula cuando la marea baja {num(critica, 0)} cm: quedan {num(critica - marea, 0)} cm.")
    else:
        st.info(f"GM sigue siendo positivo en toda la bajada calculada, hasta {tope} cm.")
    if grande:
        st.caption(("Escora según la curva GZ. " if escora is not None else "Según la curva GZ no hay ángulo de equilibrio: el buque se tumba. ")
                   + f"La fórmula de la estabilidad inicial (8.19) daría {num(abs(inicial), 1)}°, pero solo vale para escoras pequeñas.")

    g1, g2 = st.columns(2)
    with g1:
        st.markdown("**Curva de la estabilidad inicial**")
        fig = go.Figure(go.Scatter(x=[q["marea"] for q in v.recorrido], y=[q["GM"] for q in v.recorrido], customdata=[q["Cm"] for q in v.recorrido],
                                   line=dict(color=AZUL, width=3), name="GM", hovertemplate="ΔI %{x} cm<br>Calado medio %{customdata:.2f} m<br>GM %{y:.2f} m<extra></extra>"))
        fig.add_trace(go.Scatter(x=[marea], y=[e["GM"]], mode="markers", marker=dict(size=12, color=ROJO if e["GM"] <= 0 else AZUL, line=dict(color="#FFF", width=2)), hoverinfo="skip"))
        fig.add_hline(y=0, line_color="#2C3539", line_width=1.5)
        fig.update_layout(showlegend=False)
        _grafica(fig, "Bajada de la marea, ΔI [cm]", "GM [m]")
    with g2:
        st.markdown("**Curva GZ, antes y después**")
        fig = go.Figure()
        for estado, texto, color, raya in ((v.baja(0), "Al tocar fondo", GRIS, "dash"), (e, f"Con ΔI = {marea} cm", AZUL, "solid")):
            curva = v.curva_gz(estado)
            x = list(range(0, curva.angulo_max + 1))
            fig.add_trace(go.Scatter(x=x, y=curva.gz(x), name=texto, line=dict(color=color, width=3, dash=raya), hovertemplate="%{x}°: %{y:.2f} m"))
        fig.add_hline(y=0, line_color="#2C3539", line_width=1.5)
        _grafica(fig, "Escora [grados]", "GZ [m]")

    if marea:
        _librar(b, v, marea, e, nombre)
    paso = 25 if tope >= 50 else 5
    with st.expander("Tabla de estabilidad inicial (tabla 8.1)"):
        filas = [q for q in v.recorrido if q["marea"] % paso == 0]
        st.dataframe(pd.DataFrame([{"ΔI (cm)": str(q["marea"]), "R (t)": num(q["R"], 1), "Cm (m)": num(q["Cm"], 3), "D (t)": num(q["D"], 1), "Cpp (m)": num(q["Cpp"], 3),
                                    "Cpr (m)": num(q["Cpr"], 3), "KM (m)": num(q["KM"], 3), "KG (m)": num(q["KG"], 3), "GM (m)": num(q["GM"], 3)} for q in filas]), hide_index=True, width="stretch")
    with st.expander("El cálculo, paso a paso"):
        dv, n = xv - e["XF"], lambda x, d=2: num(x, d).replace(",", "{,}").replace(".", r"\,").replace("−", "-")
        st.markdown(f"Distancia del punto de varada al centro de flotación: ⊗V − ⊗F = {num(xv)} − ({num(e['XF'])}) = {num(dv)} m")
        for f in (rf"(-R)=\frac{{\Delta I\cdot Tc\cdot E\cdot Mu}}{{E\cdot Mu+Tc\cdot d_v^2}}=\frac{{-{marea}\cdot {n(e['Tc'])}\cdot {n(b.epp)}\cdot {n(e['Mu'])}}}{{{n(b.epp)}\cdot {n(e['Mu'])}+{n(e['Tc'])}\cdot ({n(dv)})^2}}={n(-e['R'], 1)}\ t\qquad(8.12)",
                  rf"I=\frac{{(-R)}}{{Tc}}={n(e['I'], 1)}\ cm\qquad(8.8)",
                  rf"a=\frac{{(-R)\cdot d_v}}{{Mu}}={n(e['a'], 1)}\ cm\qquad(8.9)",
                  rf"KG_1=KG+\frac{{(-R)\cdot(-KG)}}{{D-R}}={n(kg)}+{n(e['KG'] - kg, 3)}={n(e['KG'], 3)}\ m\qquad(8.17)",
                  rf"G_1M_1=KM_1-KG_1={n(e['KM'], 3)}-{n(e['KG'], 3)}={n(e['GM'], 3)}\ m\qquad(8.18)"):
            st.latex(f)
        st.caption("Tc es el del calado promedio entre el inicial y el final, y ⊗F y Mu los del final, repitiendo hasta que coinciden.")


def _librar(b, v, marea, e, nombre):
    st.markdown("#### Para librar la varada")
    st.markdown(f"Hay que quitarle {marea} cm de calado al punto de varada. Descargando justo encima de él, harían falta **{num(e['R'], 1)} t**, lo mismo que la reacción.")
    c1, c2 = st.columns(2)
    with c1, st.container(border=True):
        mitad = math.floor(b.epp / 2)
        x = st.select_slider("Descargar o cargar un peso en otro sitio", list(range(mitad, -mitad - 1, -1)), round(BUQUES[nombre][6] / 2), format_func=lugar, key=f"var_{nombre}_xp")
        s = v.peso(-marea, x)
        if s is None:
            st.markdown(f"Con un peso {lugar(x)} no se consigue: haría falta más de la mitad de lo que pesa el buque.")
        elif s["p"] < 0:
            st.markdown(f"**Descargar {num(-s['p'], 1)} t**, {lugar(x)}.")
        else:
            st.markdown(f"**Cargar {num(s['p'], 1)} t**, {lugar(x)}. Al cargar, el buque se hunde más antes de levantar el punto de varada: es para casos especiales.")
    with c2, st.container(border=True):
        d = st.slider("Trasladar un peso esta distancia (m)", 5, int(b.epp * 0.8), int(b.epp * 0.4), key=f"var_{nombre}_dl")
        t = v.traslado(marea, d)
        st.markdown(f"**Trasladar {num(t['p'], 1)} t** hacia {t['hacia']}." if t else
                    "Trasladando pesos no se consigue: el punto de varada está demasiado cerca del centro de flotación, o haría falta demasiado peso.")
    st.caption("Es el peso que lo dejaría flotando sin tocar. No comprueba si el buque lleva ese peso a bordo ni si le cabe.")


def _dique(b, nombre):
    st.markdown("**El buque al entrar en dique**, con asiento apopante. El codaste toca primero y la reacción crece hasta que asienta toda la quilla: ese es el momento crítico.")
    cpp, cpr, kg = _entrada(nombre, "dique")
    pend = st.number_input("Pendiente de los picaderos, de proa hacia popa (mm por metro)", 0.0, 20.0, 0.0, 0.5, format="%.1f", key=f"dique_{nombre}_i")
    e = en_dique(b, cpp, cpr, kg, pend)
    if e is None:
        st.warning("Este cálculo necesita que el buque llegue con más asiento apopante que la pendiente de los picaderos: Cpp mayor que Cpr.")
        return
    v = e["v"]
    if not b.cm[0] <= v.cm <= b.cm[-1] or e["R"] > 0.6 * v.d or min(e["Cpp"], e["Cpr"]) < b.cm[0]:
        st.warning(f"Con estos calados el cálculo se sale de las tablas del {b.nombre}: de {num(b.cm[0])} a {num(b.cm[-1])} m.")
        return
    _perfil(b, (cpp, cpr), (e["Cpp"], e["Cpr"]), b.epp / 2, e["R"], dique=True)
    m = st.columns(5)
    m[0].metric("Reacción en el codaste, R", f"{num(e['R'], 1)} t")
    m[1].metric("Bajada del agua", f"{num(e['marea'], 0)} cm")
    m[2].metric("Calado de popa", f"{num(e['Cpp'])} m")
    m[3].metric("Calado de proa", f"{num(e['Cpr'])} m")
    m[4].metric("GM", f"{num(e['GM'])} m", cambio(e["GM"] - v.gm, 2, "m"), delta_color="off")
    if e["GM"] <= 0:
        st.error("GM negativo antes de asentar la quilla: el buque puede tumbarse en el dique. Hay que entrar con menos asiento o con un KG más bajo.")
    else:
        st.info(f"El buque conserva {num(e['GM'])} m de GM justo antes de asentar toda la quilla.")
    st.caption("Reacción por la alteración del asiento, R = a · Mu / dpp (Ecs. 8.48 a 8.51), con el Mu del calado de entrada.")


def render_varada():
    titulo("Simulador de varada")
    c1, c2 = st.columns([1, 2])
    nombre = c1.selectbox("Embarcación", list(BUQUES), key="varada_buque")
    modo = c2.radio("Tipo de varada", ["Baja la marea", "Entrada en dique"], horizontal=True, key="varada_modo")
    (_marea if modo == "Baja la marea" else _dique)(_buque(nombre), nombre)
    st.caption("Método del capítulo 8 y datos de los apéndices de Joan Olivella Puig, *Teoría del buque. Estabilidad, varada e inundación*. Herramienta para estudiar: no sirve para decidir a bordo.")
