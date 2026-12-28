import os
import pandas as pd
import streamlit as st
from core.estabilidad import interpolar

def render_curvas_echo_a3():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    render_buscador_curvas(pd.read_csv(os.path.join(base_dir, "data/echo_ch.csv")))

CURVAS_CATALOGO = {
    "D — Desplazamiento en agua salada (Tm) y dulce": {
        "escala": "1 cm = 200 Tm (desde origen 0 cm)",
        "unidad": "Tm",
        "regla": "Calculado para agua salada estándar (γ = 1,025 Tm/m³). En agua dulce (γ = 1,000 Tm/m³) coincide numéricamente con el Volumen de Carena ∇.",
        "extra": "densidad"
    },
    "V — Volumen de Carena ∇ (m³)": {
        "escala": "1 cm = 200 m³ (desde origen 0 cm)",
        "unidad": "m³",
        "regla": "Volumen sumergido de trazado. Independiente de la densidad del agua; se relaciona con Δ mediante Δ = ∇ · γ.",
        "extra": None
    },
    "Tc — Toneladas por centímetro de inmersión (Tm/cm)": {
        "escala": "1 cm = 1 Tm/cm (desde origen 0 cm)",
        "unidad": "Tm/cm",
        "regla": "Tc = (SF · γ) / 100. Indica las toneladas necesarias para aumentar o disminuir el calado medio en 1 cm sin variar el asiento.",
        "extra": "densidad"
    },
    "Mu — Momento de Asiento Unitario (Tm·m/cm)": {
        "escala": "1 cm = 5 Tm·m/cm (desde origen 0 cm)",
        "unidad": "Tm·m/cm",
        "regla": "Mu ≈ (Δ · CML) / (100 · Epp). Momento longitudinal necesario para producir una variación de asiento de 1 cm (0,01 m).",
        "extra": None
    },
    "Corr. Asiento — Corrección al Desplazamiento por Asiento (Tm)": {
        "escala": "1 cm = 0,05 Tm por cm de asiento (rama Popa + / Proa −)",
        "unidad": "Tm",
        "regla": "REGLA DE SIGNOS: Popa (+) / Proa (−). Si el Asiento A y ⊗F tienen el MISMO signo, la corrección SUMA (+); si tienen signos OPUESTOS, RESTA (−). Fórmula: δΔ = (A_cm · Tc · ⊗F) / Epp.",
        "extra": "asiento"
    },
    "KC — Altura del Centro de Carena sobre la Quilla (m)": {
        "escala": "1 cm = 0,25 m (desde origen 0 cm)",
        "unidad": "m",
        "regla": "Coordenada vertical Z del centro de carena C medida siempre POSITIVA (+) hacia arriba desde la línea base (quilla).",
        "extra": None
    },
    "⊗C — Distancia Longitudinal del Centro de Carena a ⊗ (m)": {
        "escala": "1 cm = 0,25 m (Origen en ordenada 35 cm = Cuaderna Maestra ⊗)",
        "unidad": "m",
        "regla": "CONVENIO DE SIGNOS: Hacia POPA de ⊗ es POSITIVO (+); hacia PROA de ⊗ es NEGATIVO (−). En el papel milimetrado se mide a izq. (+) o der. (−) de la ordenada 35 cm.",
        "extra": None
    },
    "⊗F — Distancia Longitudinal del Centro de Flotación a ⊗ (m)": {
        "escala": "1 cm = 0,25 m (Origen en ordenada 35 cm = Cuaderna Maestra ⊗)",
        "unidad": "m",
        "regla": "CONVENIO DE SIGNOS: Hacia POPA de ⊗ es POSITIVO (+); hacia PROA de ⊗ es NEGATIVO (−). Determina el eje de giro del cabeceo/asiento y el signo de la corrección por asiento.",
        "extra": None
    },
    "SF — Área de la Superficie de Flotación (m²)": {
        "escala": "1 cm = 100 m² (desde origen 0 cm)",
        "unidad": "m²",
        "regla": "Área encerrada por la línea de flotación a ese calado. Se deduce directamente de Tc = (SF · 1,025) / 100 → SF = (Tc · 100) / 1,025.",
        "extra": None
    },
    "Sm — Área Sumergida de la Sección Maestra (m²)": {
        "escala": "1 cm = 5 m² (desde origen 0 cm)",
        "unidad": "m²",
        "regla": "Área transversal sumergida en la cuaderna maestra ⊗ hasta el calado Cm. Se obtiene mediante Sm = Km · M · Cm.",
        "extra": None
    },
    "KMT y CMT — Altura y Radio Metacéntrico Transversal (m)": {
        "escala": "1 cm = 0,25 m (desde origen 0 cm)",
        "unidad": "m",
        "regla": "KMT = KC + CMT (siempre positivos sobre la quilla). Al aumentar el calado desde calados bajos, KMT desciende bruscamente y luego estabiliza.",
        "extra": None
    },
    "KML y CML — Altura y Radio Metacéntrico Longitudinal (m)": {
        "escala": "1 cm = 6 m (desde origen 0 cm)",
        "unidad": "m",
        "regla": "KML = KC + CML. Valores elevados (120 m – 240 m) que garantizan la estabilidad longitudinal del buque.",
        "extra": None
    },
    "Kb, Ks, Km, Kp — Coeficientes de Afinamiento (adimensional)": {
        "escala": "1 cm = 0,02 (desde origen 0 cm)",
        "unidad": "adim.",
        "regla": "Todos comprendidos entre 0 y 1: Block (Kb = ∇/(E·M·C)), Flotación (Ks = SF/(E·M)), Maestra (Km = Sm/(M·C)) y Prismático (Kp = ∇/(Sm·E) = Kb/Km).",
        "extra": None
    }
}

def render_buscador_curvas(df):
    st.markdown("""<div style="margin-top:14px;padding:14px 18px;background:#FAFAFA;border:1px solid #CBD5E1;border-radius:10px;font-family:Maestra,'STIX Two Text',Georgia,serif;">
      <div style="font-size:1.12rem;font-weight:700;color:#0F172A;border-bottom:1.5px solid #334155;padding-bottom:5px;margin-bottom:8px;">Buscador y Calculadora de Curvas Hidrostáticas — Buque Tipo «E»</div>
      <div style="font-size:0.92rem;color:#475569;">Busca cualquier curva por símbolo o nombre, introduce los datos de entrada y obtén el valor exacto, la lectura en cm de la regleta A3 y sus reglas de signos.</div>
    </div>""", unsafe_allow_html=True)

    c_busq, c_sel = st.columns([1.2, 2.2])
    filtro = c_busq.text_input("🔍 Buscar curva (ej. ⊗F, asiento, KMT, block, Tc...):", "", key="busq_curva_txt")
    opciones = [k for k in CURVAS_CATALOGO if filtro.strip().lower() in k.lower()] or list(CURVAS_CATALOGO.keys())
    curva = c_sel.selectbox("Selecciona la curva a calcular:", opciones, key="sel_curva_calc")
    meta = CURVAS_CATALOGO[curva]

    st.info(f"**Escala en papel milimetrado:** `{meta['escala']}`  \n**Regla / Convenio:** {meta['regla']}")

    col1, col2 = st.columns(2)
    cm_in = col1.number_input("Calado medio Cm (m):", min_value=2.20, max_value=7.00, value=5.80, step=0.05, format="%.2f", key="in_cm_curva")

    dens = 1.025
    asiento_m = 0.0
    if meta["extra"] == "densidad":
        dens = col2.number_input("Densidad del agua γ (Tm/m³):", min_value=0.990, max_value=1.040, value=1.025, step=0.001, format="%.3f", key="in_dens_curva")
    elif meta["extra"] == "asiento":
        asiento_m = col2.number_input("Asiento A = Cpp − Cpr (m) [+ Popa / − Proa]:", min_value=-3.00, max_value=3.00, value=0.60, step=0.05, format="%.2f", key="in_asiento_curva")

    # Interpolación cúbica monótona sobre echo_ch.csv, la misma que dibuja la lámina
    def val(col_name):
        return interpolar(df["Cm"].values, df[col_name].values, cm_in)

    epp, manga = 110.00, 17.30
    vol = val("Vol")
    tc_1025 = val("Tc")
    sf = val("SF")
    sm = val("Sm")
    lcb = val("XC")
    lcf = val("XF")
    kc = val("KC")
    kmt = val("KMT")
    kml = val("KML")
    mu = val("Mu")

    if curva.startswith("D —"):
        res = vol * dens
        cm_regla = res / 200.0
        detalle = f"Desplazamiento Δ = {res:,.2f} Tm (a γ = {dens:.3f} Tm/m³) | En agua salada (1,025): {vol*1.025:,.2f} Tm | Regleta A3: {cm_regla:.2f} cm"
    elif curva.startswith("V —"):
        res = vol
        cm_regla = res / 200.0
        detalle = f"Volumen de carena ∇ = {res:,.2f} m³ | Equivale a {res:,.2f} Tm en agua dulce (γ = 1,000) | Regleta A3: {cm_regla:.2f} cm"
    elif curva.startswith("Tc —"):
        res = (sf * dens) / 100.0
        cm_regla = res / 1.0
        detalle = f"Tc = {res:.3f} Tm/cm (a γ = {dens:.3f} Tm/m³) | Regleta A3 (a 1,025): {tc_1025:.2f} cm"
    elif curva.startswith("Mu —"):
        res = mu
        cm_regla = res / 5.0
        detalle = f"Momento Unitario Mu = {res:.2f} Tm·m/cm | Regleta A3: {cm_regla:.2f} cm"
    elif curva.startswith("Corr. Asiento"):
        a_cm = asiento_m * 100.0
        corr_1cm = (tc_1025 * lcf) / epp
        res = a_cm * corr_1cm
        signo_a = "Popa (+, apopante)" if asiento_m > 0 else ("Proa (−, aproante)" if asiento_m < 0 else "Aguas iguales (0)")
        signo_f = "Popa (+)" if lcf > 0 else ("Proa (−)" if lcf < 0 else "en ⊗ (0)")
        accion = "SUMA (+)" if res > 0 else ("RESTA (−)" if res < 0 else "NULA (0)")
        detalle = f"Asiento: {asiento_m:+.2f} m ({a_cm:+.0f} cm, {signo_a}) | ⊗F = {lcf:+.2f} m ({signo_f}) | Corr. unitaria = {corr_1cm:+.4f} Tm/cm ({abs(corr_1cm)/0.05:.2f} cm en curva) → Corrección total: {res:+.2f} Tm ({accion} al desplazamiento)"
    elif curva.startswith("KC —"):
        res = kc
        detalle = f"Altura KC = {res:.3f} m sobre línea base (+) | Regleta A3: {res/0.25:.2f} cm"
    elif curva.startswith("⊗C —"):
        banda = "a POPA de ⊗ (+)" if lcb > 0 else ("a PROA de ⊗ (−)" if lcb < 0 else "en ⊗ (0)")
        ord_cm = 35.0 - (lcb / 0.25)
        detalle = f"⊗C = {lcb:+.3f} m ({banda}) | Posición en papel milimetrado A3: ordenada {ord_cm:.2f} cm (a {abs(lcb)/0.25:.2f} cm de la ordenada 35)"
    elif curva.startswith("⊗F —"):
        banda = "a POPA de ⊗ (+)" if lcf > 0 else ("a PROA de ⊗ (−)" if lcf < 0 else "en ⊗ (0)")
        ord_cm = 35.0 - (lcf / 0.25)
        detalle = f"⊗F = {lcf:+.3f} m ({banda}) | Posición en papel milimetrado A3: ordenada {ord_cm:.2f} cm (a {abs(lcf)/0.25:.2f} cm de la ordenada 35)"
    elif curva.startswith("SF —"):
        res = sf
        detalle = f"Área de flotación SF = {res:,.2f} m² | Regleta A3: {res/100.0:.2f} cm"
    elif curva.startswith("Sm —"):
        res = sm
        km = sm / (manga * cm_in)
        detalle = f"Área sección maestra Sm = {res:.2f} m² (con Km = {km:.3f}) | Regleta A3: {res/5.0:.2f} cm"
    elif curva.startswith("KMT"):
        cmt = kmt - kc
        detalle = f"KMT = {kmt:.3f} m | Radio metacéntrico CMT = {cmt:.3f} m | KC = {kc:.3f} m | Regleta A3 (KMT): {kmt/0.25:.2f} cm"
    elif curva.startswith("KML"):
        cml = kml - kc
        detalle = f"KML = {kml:.2f} m | Radio metacéntrico CML = {cml:.2f} m | Regleta A3 (CML): {cml/6.0:.2f} cm"
    else:
        kb = vol / (epp * manga * cm_in)
        ks = sf / (epp * manga)
        km = sm / (manga * cm_in)
        kp = kb / km
        detalle = f"Block Kb (δ) = {kb:.3f} ({kb/0.02:.1f} cm) | Flotación Ks (α) = {ks:.3f} ({ks/0.02:.1f} cm) | Maestra Km (β) = {km:.3f} ({km/0.02:.1f} cm) | Prismático Kp (φ) = {kp:.3f} ({kp/0.02:.1f} cm)"

    st.success(f"**Resultado para Cm = {cm_in:.2f} m:**  \n{detalle}")
