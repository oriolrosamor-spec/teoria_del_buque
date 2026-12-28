import base64, os
import streamlit as st
from core.marco import MAESTRA
import streamlit.components.v1 as components

def _img_b64(rel_path):
    p = os.path.join(os.path.dirname(os.path.dirname(__file__)), rel_path)
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def render_plano_formas_completo(buque="Buque Echo"):
    if "Echo" not in buque:
        st.info(f"Has seleccionado **{buque}**. El Plano de Formas escaneado en alta resolución está disponible al seleccionar **Buque Echo (Tipo «E»)** en el menú lateral.")
        return

    b64 = _img_b64("assets/echo_formas_a3.png")
    # Calibración exacta sobre 2779 x 1773 px:
    # Ppp (C.0) = 373,5 y Ppr (C.20) = 2245,5: paso entre cuadernas de 93,6 px
    x_ppp, x_pr = 373.5, 2245.5
    dx = (x_pr - x_ppp) / 20.0

    # Generar las 21 cuadernas interactivas (0 a 20) + Cuaderna A
    st_lines = [
        f'<line class="pf-l" data-t="Cuaderna A (Popa)" data-d="Sección auxiliar a popa de la Perpendicular de Popa (Ppp)." x1="{x_ppp-dx*0.65:.0f}" y1="300" x2="{x_ppp-dx*0.65:.0f}" y2="960"/>'
    ]
    for k in range(21):
        xk = x_ppp + k * dx
        dist_m = k * 5.50
        if k == 0:
            tit, desc = "Perpendicular de Popa (Ppp — Cuaderna 0)", "Abscisa 0,00 m desde Ppp (+55,00 m a popa de ⊗)."
        elif k == 10:
            tit, desc = "Cuaderna Maestra (⊗ — Cuaderna 10)", "Sección transversal media a 55,00 m. Eje central de la Caja de Cuadernas."
        elif k == 20:
            tit, desc = "Perpendicular de Proa (Ppr — Cuaderna 20)", "Intersección de la flotación de verano con la roda (+110,00 m desde Ppp)."
        else:
            banda = "Cuerpo de Popa (izq. de ℄ en Caja)" if k < 10 else "Cuerpo de Proa (der. de ℄ en Caja)"
            tit, desc = f"Cuaderna de trazado nº {k}", f"Estación a {dist_m:.2f} m de Ppp • {banda}."
        st_lines.append(f'<line class="pf-l" data-t="{tit}" data-d="{desc}" x1="{xk:.1f}" y1="300" x2="{xk:.1f}" y2="960"/>')

    # Líneas de agua 0 a 9. La 7 es la flotación de verano (5,80 m), y entre el plano base y la 1
    # hay media separación. La lámina está girada: la base baja de y=556,5 (x=190) a y=584 (x=2300)
    def y_linea(z, x):
        return 556.5 + 0.013 * (x - 190) - z * 100.0 / 5.80

    wl_lines = []
    for w in range(10):
        cal = max(0.0, (w - 0.5) * 5.80 / 6.5)
        tit = f"Línea de Agua nº {w}" + (", flotación de verano" if w == 7 else ", plano base" if w == 0 else "")
        wl_lines.append(f'<line class="pf-w" data-t="{tit} (z = {cal:.2f} m)" data-d="Corte horizontal paralelo al plano base a {cal:.2f} m de altura." x1="190" y1="{y_linea(cal, 190):.1f}" x2="2330" y2="{y_linea(cal, 2330):.1f}"/>')

    # Zonas principales del Plano de Formas (Caja de Cuadernas, Plano Horizontal, Diagonales y Características)
    zonas_svg = f"""
    <rect class="pf-z" data-t="Caja de Cuadernas (Proyección Transversal)" data-d="A la derecha de ℄: cuadernas de proa (10 a 20). A la izquierda de ℄: cuadernas de popa (0 a 10)." x="1160" y="318" width="310" height="268" rx="6"/>
    <path class="pf-z" data-t="Plano Horizontal — Líneas de Agua (0 a 9)" data-d="Proyección en planta de las intersecciones horizontales del casco (mitad de estribor con proa a la derecha)." d="M 265,826 Q 330,740 560,697 Q 660,684 1140,690 Q 1500,694 1700,697 Q 1900,712 2040,745 Q 2230,800 2300,852 Z"/>
    <path class="pf-z" data-t="Longitudinales (I, II, III, IV, V)" data-d="Intersecciones de planos verticales paralelos al diametral: curvas reales en el longitudinal y rectas en planta." d="M 2325,733 L 2465,738 L 2465,856 L 2325,848 Z"/>
    <path class="pf-z" data-t="Vagras Planas o Diagonales (DI, DII)" data-d="Cortes oblicuos perpendiculares al pantoque abatidos debajo de la línea de crujía para comprobar el alisado de formas." d="M 270,828 L 380,828 Q 600,930 830,975 Q 1000,1000 1120,1002 L 1720,1009 Q 1950,995 2250,850 L 2268,853 Q 1960,1015 1720,1025 L 1120,1018 Q 760,995 560,935 Q 300,890 270,828 Z"/>
    <rect class="pf-z" data-t="Cuadro de Características Principales — Buque Tipo «E»" data-d="Epp: 110,00 m • Manga trazado: 17,30 m • Puntal cub. sup.: 8,90 m • Desplazamiento verano: 8.200 Tm • PM: 5.150 Tm • Cv: 5,80 m." x="1840" y="1200" width="560" height="285" rx="8"/>
    """

    html = """<div style="font-family:Maestra,'STIX Two Text',Georgia,serif;background:#FAFAFA;border:1px solid #CBD5E1;border-radius:12px;padding:14px;color:#1E293B;">
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid #334155;padding-bottom:6px;margin-bottom:10px;flex-wrap:wrap;gap:8px;">
  <div>
    <span style="font-size:1.15rem;font-weight:700;color:#0F172A;">PLANO DE FORMAS — BUQUE TIPO «E»</span>
    <span style="font-size:0.84rem;font-style:italic;color:#475569;margin-left:10px;">Rueda del ratón para Zoom • Arrastra para mover</span>
  </div>
  <div style="display:flex;align-items:center;gap:6px;font-family:Maestra,'Plus Jakarta Sans',sans-serif;">
    <button id="z-out" style="background:#FFF;border:1px solid #CBD5E1;border-radius:6px;padding:3px 10px;font-weight:800;cursor:pointer;">−</button>
    <span id="z-lbl" style="font-size:11.5px;font-weight:700;color:#0369A1;min-width:44px;text-align:center;">100%</span>
    <button id="z-in" style="background:#FFF;border:1px solid #CBD5E1;border-radius:6px;padding:3px 10px;font-weight:800;cursor:pointer;">+</button>
    <button id="z-rst" style="background:#F1F5F9;border:1px solid #CBD5E1;border-radius:6px;padding:3px 9px;font-size:11px;font-weight:700;cursor:pointer;">Reset</button>
  </div>
</div>
<style>
  .pf-l { stroke: rgba(255,255,255,0.01); stroke-width: 14px; cursor: pointer; transition: stroke 0.12s; }
  .pf-l:hover { stroke: rgba(220,38,38,0.42); }
  .pf-w { stroke: rgba(255,255,255,0.01); stroke-width: 11px; cursor: pointer; transition: stroke 0.12s; }
  .pf-w:hover { stroke: rgba(2,132,199,0.42); }
  .pf-z { fill: rgba(255,255,255,0.01); stroke: rgba(255,255,255,0.01); cursor: pointer; transition: all 0.15s; }
  .pf-z:hover { fill: rgba(13,148,136,0.18); stroke: #0F766E; stroke-width: 3.5px; }
  #pf-tip { position:fixed; display:none; pointer-events:none; z-index:9999; background:rgba(255,255,255,0.93); backdrop-filter:blur(6px); color:#0F172A; padding:7px 11px; border-radius:7px; max-width:270px; box-shadow:0 4px 14px rgba(15,23,42,0.16); border:1px solid #CBD5E1; border-left:3.5px solid #0284C7; font-family:Maestra,'Plus Jakarta Sans',sans-serif; font-size:11.5px; line-height:1.35; }
</style>
<svg id="pf-svg" viewBox="140 225 2320 1160" width="100%" height="560" xmlns="http://w3.org" style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;cursor:grab;touch-action:none;">
  <g id="pf-vp">
  <image href="data:image/png;base64,__B64__" x="0" y="0" width="2779" height="1773" preserveAspectRatio="xMidYMin slice"/>
  __ZONAS__
  __WL__
  __ST__
  </g>
</svg>
<div id="pf-tip"></div>
<script>
  const tip = document.getElementById("pf-tip");
  document.querySelectorAll(".pf-l, .pf-w, .pf-z").forEach(el => {
    el.addEventListener("mouseenter", () => {
      tip.innerHTML = `<div style="font-weight:800;color:#0369A1;margin-bottom:2px;">${el.getAttribute("data-t")}</div><div style="color:#334155;">${el.getAttribute("data-d")}</div>`;
      tip.style.display = "block";
    });
    el.addEventListener("mousemove", e => {
      const x = Math.min(window.innerWidth - 285, Math.max(10, e.clientX + 16));
      const y = Math.max(10, e.clientY - 64);
      tip.style.left = x + "px";
      tip.style.top = y + "px";
    });
    el.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
  // Zoom con rueda del ratón + botones + arrastre panorámico
  const svg = document.getElementById("pf-svg"), vp = document.getElementById("pf-vp"), zLbl = document.getElementById("z-lbl");
  let sc = 1, tx = 0, ty = 0, drag = false, sx = 0, sy = 0;
  function updVP() {
    vp.setAttribute("transform", `translate(${tx.toFixed(1)},${ty.toFixed(1)}) scale(${sc.toFixed(3)})`);
    zLbl.textContent = Math.round(sc * 100) + "%";
  }
  function zoomAt(factor, cx, cy) {
    const nSc = Math.max(1, Math.min(5, sc * factor));
    if (nSc === sc) return;
    const f = nSc / sc;
    tx = cx - f * (cx - tx); ty = cy - f * (cy - ty); sc = nSc;
    if (sc === 1) { tx = 0; ty = 0; }
    updVP();
  }
  svg.addEventListener("wheel", e => {
    e.preventDefault();
    const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
    const pSvg = pt.matrixTransform(svg.getScreenCTM().inverse());
    zoomAt(e.deltaY < 0 ? 1.22 : 1 / 1.22, pSvg.x, pSvg.y);
  }, { passive: false });
  svg.addEventListener("mousedown", e => { drag = true; sx = e.clientX; sy = e.clientY; svg.style.cursor = "grabbing"; });
  window.addEventListener("mouseup", () => { drag = false; svg.style.cursor = "grab"; });
  window.addEventListener("mousemove", e => {
    if (!drag || sc === 1) return;
    const r = svg.getBoundingClientRect();
    tx += (e.clientX - sx) * (2320 / r.width);
    ty += (e.clientY - sy) * (1160 / r.height);
    sx = e.clientX; sy = e.clientY; updVP();
  });
  document.getElementById("z-in").onclick = () => zoomAt(1.3, 1300, 800);
  document.getElementById("z-out").onclick = () => zoomAt(1 / 1.3, 1300, 800);
  document.getElementById("z-rst").onclick = () => { sc = 1; tx = 0; ty = 0; updVP(); };
</script>
</div>"""
    html = html.replace("__B64__", b64).replace("__ZONAS__", zonas_svg).replace("__WL__", "\n  ".join(wl_lines)).replace("__ST__", "\n  ".join(st_lines))
    components.html(html + MAESTRA, height=655)
