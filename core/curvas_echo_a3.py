import base64, json, os
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

def _img_b64(rel_path):
    p = os.path.join(os.path.dirname(os.path.dirname(__file__)), rel_path)
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def render_curvas_echo_a3():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    b64 = _img_b64("assets/echo_curvas_a3.png")
    df = pd.read_csv(os.path.join(base_dir, "data/echo_ch.csv"))
    rows_json = json.dumps(df.to_dict(orient="records"))

    html = """<div style="font-family:'STIX Two Text',Georgia,serif;background:#FAFAFA;border:1px solid #CBD5E1;border-radius:12px;padding:14px;color:#1E293B;">
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid #334155;padding-bottom:6px;margin-bottom:8px;flex-wrap:wrap;gap:8px;">
  <div>
    <span style="font-size:1.15rem;font-weight:700;color:#0F172A;">CURVAS HIDROSTÁTICAS — BUQUE TIPO «E»</span>
    <span style="font-size:0.84rem;font-style:italic;color:#475569;margin-left:10px;">Rueda del ratón para Zoom • Arrastra el Ruler azul de calados</span>
  </div>
  <div style="display:flex;align-items:center;gap:6px;font-family:'Plus Jakarta Sans',sans-serif;">
    <button id="cz-out" style="background:#FFF;border:1px solid #CBD5E1;border-radius:6px;padding:3px 10px;font-weight:800;cursor:pointer;">−</button>
    <span id="cz-lbl" style="font-size:11.5px;font-weight:700;color:#0369A1;min-width:44px;text-align:center;">100%</span>
    <button id="cz-in" style="background:#FFF;border:1px solid #CBD5E1;border-radius:6px;padding:3px 10px;font-weight:800;cursor:pointer;">+</button>
    <button id="cz-rst" style="background:#F1F5F9;border:1px solid #CBD5E1;border-radius:6px;padding:3px 9px;font-size:11px;font-weight:700;cursor:pointer;">Reset</button>
  </div>
</div>
<div style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;padding:8px 12px;margin-bottom:8px;font-family:'Plus Jakarta Sans',sans-serif;">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:5px;flex-wrap:wrap;">
    <label style="font-size:11.5px;font-weight:800;color:#0369A1;">Ruler Calado (Cm):</label>
    <input id="cr-slider" type="range" min="2.00" max="7.00" step="0.02" value="5.80" style="width:210px;accent-color:#0284C7;cursor:pointer;">
    <span id="cr-val" style="font-size:12.5px;font-weight:800;color:#0284C7;min-width:54px;">5,80 m</span>
    <span style="font-size:11px;color:#64748B;">(Pasa el ratón por las curvas para ver su escala en cm)</span>
  </div>
  <div id="cr-readout" style="font-size:11.2px;color:#1E293B;line-height:1.45;"></div>
</div>

<style>
  .ch-c { stroke: rgba(255,255,255,0.01); stroke-width: 26px; fill: none; cursor: pointer; transition: stroke 0.14s; }
  .ch-c:hover { stroke: rgba(2,132,199,0.34); }
  #ch-tip { position:fixed; display:none; pointer-events:none; z-index:9999; background:rgba(255,255,255,0.93); backdrop-filter:blur(6px); color:#0F172A; padding:7px 11px; border-radius:7px; max-width:270px; box-shadow:0 4px 14px rgba(15,23,42,0.16); border:1px solid #CBD5E1; border-left:3.5px solid #0284C7; font-family:'Plus Jakarta Sans',sans-serif; font-size:11.5px; line-height:1.35; }
</style>
<svg id="ch-svg" viewBox="120 110 2680 1400" width="100%" height="585" xmlns="http://w3.org" style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;cursor:grab;touch-action:none;">
  <g id="ch-vp">
    <image href="data:image/png;base64,__B64__" x="0" y="0" width="2924" height="1611" preserveAspectRatio="xMidYMid meet"/>
    <!-- Zonas interactivas sobre las 13 curvas reales con sus factores de escala originales -->
    <polyline class="ch-c" data-t="Corrección Desplazamiento por 1 cm de Asiento" data-d="Escala: 1 cm = 0,05 Tm (rama superior: asiento apopante +; rama inferior: aproante −)." points="210,700 440,320"/>
    <polyline class="ch-c" data-t="Corrección Desplazamiento por Asiento (Rama Proa)" data-d="Escala: 1 cm = 0,05 Tm de corrección por centímetro de asiento aproante." points="210,700 430,1360"/>
    <polyline class="ch-c" data-t="KC — Altura Centro de Carena sobre Quilla" data-d="Escala: 1 cm = 0,25 m sobre la línea base." points="435,1360 885,220"/>
    <polyline class="ch-c" data-t="Sm — Área Sumergida Sección Maestra" data-d="Escala: 1 cm = 5 m² de área transversal sumergida en ⊗." points="480,1360 1240,220"/>
    <polyline class="ch-c" data-t="SF — Área de Flotación" data-d="Escala: 1 cm = 100 m² de superficie del plano de flotación." points="885,1360 1075,220"/>
    <polyline class="ch-c" data-t="Tc — Toneladas por cm de Inmersión" data-d="Escala: 1 cm = 1 Tm/cm (incremento de desplazamiento al calar 1 cm)." points="945,1360 1150,220"/>
    <polyline class="ch-c" data-t="Mu — Momento de Asiento Unitario" data-d="Escala: 1 cm = 5 Tm·m/cm (momento necesario para variar el asiento 1 cm)." points="1030,1360 1335,220"/>
    <polyline class="ch-c" data-t="V / D — Volumen Carena y Desplazamiento" data-d="Escala: 1 cm = 200 m³ (V) y 1 cm = 200 Tm en agua salada (D) o dulce." points="1015,1360 2260,220"/>
    <polyline class="ch-c" data-t="CML — Radio Metacéntrico Longitudinal" data-d="Escala: 1 cm = 6 m (distancia vertical del centro de carena C al metacentro longitudinal ML)." points="1865,1360 1270,220"/>
    <polyline class="ch-c" data-t="KM — Altura Metacentro Transversal sobre Quilla" data-d="Escala: 1 cm = 0,25 m sobre la quilla (KMT = KC + CMT)." points="2290,1360 1630,720 1565,220"/>
    <polyline class="ch-c" data-t="⊗F — Distancia Centro de Flotación a ⊗" data-d="Origen ordenada 35 cm (⊗). Escala: 1 cm = 0,25 m (Popa + a la izq., Proa − a la der.)." points="1630,220 1835,720 2360,1360"/>
    <polyline class="ch-c" data-t="⊗C — Distancia Centro de Carena a ⊗" data-d="Origen ordenada 35 cm (⊗). Escala: 1 cm = 0,25 m (Popa + a la izq., Proa − a la der.)." points="2140,220 2245,850 2450,1360"/>
    <polyline class="ch-c" data-t="Kb, Kp, Ks, Km — Coeficientes de Afinamiento" data-d="Escala común: 1 cm = 0,02 (Block Kb, Prismático Kp, Flotación Ks y Maestra Km)." points="1895,1360 2020,220"/>

    <!-- Ruler horizontal de Calado Medio (2,00 m -> Y=1422 | 7,00 m -> Y=210) -->
    <line id="cr-line" x1="160" y1="501" x2="2765" y2="501" stroke="#0284C7" stroke-width="4" stroke-dasharray="18,8"/>
    <circle id="cr-knob" cx="160" cy="501" r="14" fill="#0284C7" stroke="#FFFFFF" stroke-width="3.5" style="cursor:ns-resize;"/>
  </g>
</svg>
<div id="ch-tip"></div>
<script>
  const CH_DATA = __DATA__;
  function interpRow(c) {
    if (c <= CH_DATA[0].Calado) return CH_DATA[0];
    if (c >= CH_DATA[CH_DATA.length-1].Calado) return CH_DATA[CH_DATA.length-1];
    for (let i = 0; i < CH_DATA.length - 1; i++) {
      const a = CH_DATA[i], b = CH_DATA[i+1];
      if (c >= a.Calado && c <= b.Calado) {
        const t = (c - a.Calado) / (b.Calado - a.Calado), out = {};
        for (const k in a) out[k] = a[k] + t * (b[k] - a[k]);
        return out;
      }
    }
  }
  const sCR = document.getElementById("cr-slider"), vCR = document.getElementById("cr-val"), rOut = document.getElementById("cr-readout");
  const rLine = document.getElementById("cr-line"), rKnob = document.getElementById("cr-knob");
  function setRuler(c) {
    c = Math.max(2.00, Math.min(7.00, Math.round(c * 50) / 50));
    sCR.value = c.toFixed(2);
    // 2.00 m -> Y = 1422; 7.00 m -> Y = 210 (242.4 px por metro)
    const y = 1422 - (c - 2.00) * 242.4;
    rLine.setAttribute("y1", y.toFixed(1)); rLine.setAttribute("y2", y.toFixed(1));
    rKnob.setAttribute("cy", y.toFixed(1));
    vCR.textContent = c.toFixed(2).replace(".", ",") + " m";
    const r = interpRow(c), f = (v, d=2) => v.toFixed(d).replace(".", ",");
    rOut.innerHTML = `<b>Δ</b>: ${f(r.Desplazamiento,1)} Tm &nbsp;|&nbsp; <b>∇</b>: ${f(r.Volumen,1)} m³ &nbsp;|&nbsp; <b>Tc</b>: ${f(r.Tc,2)} Tm/cm &nbsp;|&nbsp; <b>Mu</b>: ${f(r.Mu,1)} Tm·m/cm &nbsp;|&nbsp; <b>KC</b>: ${f(r.KC,2)} m &nbsp;|&nbsp; <b>KMT</b>: ${f(r.KMT,2)} m &nbsp;|&nbsp; <b>KML</b>: ${f(r.KML,1)} m &nbsp;|&nbsp; <b>⊗C</b>: ${f(r.LCB,2)} m &nbsp;|&nbsp; <b>⊗F</b>: ${f(r.LCF,2)} m`;
  }
  setRuler(5.80);
  sCR.addEventListener("input", () => setRuler(parseFloat(sCR.value)));

  // Tooltip de cristal junto al puntero
  const tip = document.getElementById("ch-tip");
  document.querySelectorAll(".ch-c").forEach(el => {
    el.addEventListener("mouseenter", () => {
      tip.innerHTML = `<div style="font-weight:800;color:#0369A1;margin-bottom:2px;">${el.getAttribute("data-t")}</div><div style="color:#334155;">${el.getAttribute("data-d")}</div>`;
      tip.style.display = "block";
    });
    el.addEventListener("mousemove", e => {
      tip.style.left = Math.min(window.innerWidth - 285, Math.max(10, e.clientX + 16)) + "px";
      tip.style.top = Math.max(10, e.clientY - 64) + "px";
    });
    el.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });

  // Zoom con rueda del ratón + arrastre panorámico + arrastre del ruler
  const svg = document.getElementById("ch-svg"), vp = document.getElementById("ch-vp"), zLbl = document.getElementById("cz-lbl");
  let sc = 1, tx = 0, ty = 0, dragPan = false, dragRuler = false, sx = 0, sy = 0;
  function updVP() {
    vp.setAttribute("transform", `translate(${tx.toFixed(1)},${ty.toFixed(1)}) scale(${sc.toFixed(3)})`);
    zLbl.textContent = Math.round(sc * 100) + "%";
  }
  function zoomAt(factor, cx, cy) {
    const nSc = Math.max(1, Math.min(5, sc * factor));
    if (nSc === sc) return;
    const f = nSc / sc; tx = cx - f * (cx - tx); ty = cy - f * (cy - ty); sc = nSc;
    if (sc === 1) { tx = 0; ty = 0; }
    updVP();
  }
  svg.addEventListener("wheel", e => {
    e.preventDefault();
    const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
    const pSvg = pt.matrixTransform(svg.getScreenCTM().inverse());
    zoomAt(e.deltaY < 0 ? 1.22 : 1 / 1.22, pSvg.x, pSvg.y);
  }, { passive: false });
  rKnob.addEventListener("mousedown", e => { e.stopPropagation(); dragRuler = true; });
  svg.addEventListener("mousedown", e => { dragPan = true; sx = e.clientX; sy = e.clientY; svg.style.cursor = "grabbing"; });
  window.addEventListener("mouseup", () => { dragPan = false; dragRuler = false; svg.style.cursor = "grab"; });
  window.addEventListener("mousemove", e => {
    if (dragRuler) {
      const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      const pSvg = pt.matrixTransform(vp.getScreenCTM().inverse());
      setRuler(2.00 + (1422 - pSvg.y) / 242.4);
    } else if (dragPan && sc > 1) {
      const r = svg.getBoundingClientRect();
      tx += (e.clientX - sx) * (2680 / r.width); ty += (e.clientY - sy) * (1400 / r.height);
      sx = e.clientX; sy = e.clientY; updVP();
    }
  });
  document.getElementById("cz-in").onclick = () => zoomAt(1.3, 1460, 810);
  document.getElementById("cz-out").onclick = () => zoomAt(1 / 1.3, 1460, 810);
  document.getElementById("cz-rst").onclick = () => { sc = 1; tx = 0; ty = 0; updVP(); };
</script>
</div>"""
    components.html(html.replace("__B64__", b64).replace("__DATA__", rows_json), height=715)
    render_buscador_curvas(df)

import numpy as np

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
    st.markdown("""<div style="margin-top:14px;padding:14px 18px;background:#FAFAFA;border:1px solid #CBD5E1;border-radius:10px;font-family:'STIX Two Text',Georgia,serif;">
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
    cm_in = col1.number_input("Calado medio Cm (m):", min_value=1.00, max_value=7.00, value=5.80, step=0.05, format="%.2f", key="in_cm_curva")

    dens = 1.025
    asiento_m = 0.0
    if meta["extra"] == "densidad":
        dens = col2.number_input("Densidad del agua γ (Tm/m³):", min_value=0.990, max_value=1.040, value=1.025, step=0.001, format="%.3f", key="in_dens_curva")
    elif meta["extra"] == "asiento":
        asiento_m = col2.number_input("Asiento A = Cpp − Cpr (m) [+ Popa / − Proa]:", min_value=-3.00, max_value=3.00, value=0.60, step=0.05, format="%.2f", key="in_asiento_curva")

    # Interpolación lineal precisa sobre la tabla oficial echo_ch.csv
    def val(col_name):
        return float(np.interp(cm_in, df["Calado"], df[col_name]))

    epp, manga = 110.00, 17.30
    vol = val("Volumen")
    tc_1025 = val("Tc")
    sf = (tc_1025 * 100.0) / 1.025
    lcb = val("LCB")
    lcf = val("LCF")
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
        km = min(0.992, 0.90 + 0.015 * cm_in)
        res = km * manga * cm_in
        detalle = f"Área sección maestra Sm ≈ {res:.2f} m² (con Km ≈ {km:.3f}) | Regleta A3: {res/5.0:.2f} cm"
    elif curva.startswith("KMT"):
        cmt = kmt - kc
        detalle = f"KMT = {kmt:.3f} m | Radio metacéntrico CMT = {cmt:.3f} m | KC = {kc:.3f} m | Regleta A3 (KMT): {kmt/0.25:.2f} cm"
    elif curva.startswith("KML"):
        cml = kml - kc
        detalle = f"KML = {kml:.2f} m | Radio metacéntrico CML = {cml:.2f} m | Regleta A3 (CML): {cml/6.0:.2f} cm"
    else:
        kb = vol / (epp * manga * cm_in)
        ks = sf / (epp * manga)
        km = min(0.992, 0.90 + 0.015 * cm_in)
        kp = kb / km
        detalle = f"Block Kb (δ) = {kb:.3f} ({kb/0.02:.1f} cm) | Flotación Ks (α) = {ks:.3f} ({ks/0.02:.1f} cm) | Maestra Km (β) = {km:.3f} ({km/0.02:.1f} cm) | Prismático Kp (φ) = {kp:.3f} ({kp/0.02:.1f} cm)"

    st.success(f"**Resultado para Cm = {cm_in:.2f} m:**  \n{detalle}")
