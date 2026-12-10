import base64, os
import streamlit.components.v1 as components

def _img_b64(rel_path):
    p = os.path.join(os.path.dirname(os.path.dirname(__file__)), rel_path)
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def render_plano_echo():
    b64 = _img_b64("assets/echo_perfil_orig.png")
    b64_p = _img_b64("assets/echo_plantas_orig.png")
    html = """<div style="font-family:'Plus Jakarta Sans',sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:12px;padding:14px;">

<style>
  .hz { fill: rgba(255,255,255,0.01); stroke: rgba(255,255,255,0.01); cursor: pointer; transition: all 0.14s ease; }
  .hz-agua:hover  { fill: rgba(2,132,199,0.34);  stroke: #0284C7; stroke-width: 3.5px; }
  .hz-comb:hover  { fill: rgba(217,119,6,0.38);  stroke: #D97706; stroke-width: 3.5px; }
  .hz-carga:hover { fill: rgba(16,185,129,0.32); stroke: #059669; stroke-width: 3.5px; }
  .hz-ent:hover   { fill: rgba(13,148,136,0.32); stroke: #0F766E; stroke-width: 3.5px; }
  .hz-maq:hover   { fill: rgba(99,102,241,0.28); stroke: #4F46E5; stroke-width: 3.5px; }
  .hz-sala:hover  { fill: rgba(225,29,72,0.28);  stroke: #E11D48; stroke-width: 3.5px; }
  #echo-tip { position:fixed; display:none; pointer-events:none; z-index:9999; background:rgba(255,255,255,0.92); backdrop-filter:blur(6px); color:#0F172A; padding:6px 10px; border-radius:7px; max-width:240px; box-shadow:0 4px 14px rgba(15,23,42,0.16); border:1px solid #CBD5E1; border-left:3.5px solid #0284C7; font-size:11px; line-height:1.35; }
</style>
<svg viewBox="0 0 1986 626" width="100%" height="365" xmlns="http://w3.org">
  <image href="data:image/png;base64,__B64__" x="0" y="0" width="1986" height="626" preserveAspectRatio="xMidYMid meet"/>

  <!-- Pique de Popa (X: 126..209 | 5,10 m) -->
  <polygon class="hz hz-agua" data-t="Pique de Popa (5,10 m)" data-d="Tanque extremo de popa (lastre/trimado) desde codaste hasta mamparo de prensaestopas." points="126,312 209,317 209,487 156,487 170,444 150,410 126,396"/>

  <!-- Pañoles y Compartimiento de Máquinas (X: 209..605 | 24,50 m) -->
  <polygon class="hz hz-maq" data-t="Pañoles de Popa" data-d="Pañoles de contramaestre, pertrechos y víveres bajo cubierta principal a popa." points="209,266 605,288 605,336 209,317"/>
  <polygon class="hz hz-sala" data-t="Compartimiento de Máquinas (24,50 m)" data-d="Sala de máquinas principal, auxiliares y talleres (eslora entre mamparos: 24,50 m)." points="209,317 605,336 605,463 209,463"/>
  <rect class="hz hz-comb" data-t="Tanques de Combustible 13 y 14 (Doble Fondo)" data-d="Tanques de doble fondo de Fuel-Oil / Gas-Oil bajo Cámara de Máquinas (13 Br y 14 Er)." x="209" y="463" width="396" height="24"/>

  <!-- Tanques altos 9-10 y 15-16 (X: 605..682) -->
  <rect class="hz hz-agua" data-t="Tanques de Agua Dulce 9 y 10" data-d="Tanques altos laterales de agua dulce en mamparo popel de Bodega nº 3 (9 Br y 10 Er)." x="605" y="288" width="34" height="48"/>
  <rect class="hz hz-comb" data-t="Tanques de Combustible 15 y 16" data-d="Tanques altos laterales de combustible en mamparo popel de Bodega nº 3 (15 Br y 16 Er)." x="605" y="336" width="77" height="40"/>

  <!-- Bodega 3, Entrepuente 3 y DF 11-12 / 7-8 (X: 605..1007 | 25,00 m) -->
  <polygon class="hz hz-ent" data-t="Entrepuente nº 3 (25,00 m)" data-d="Espacio superior de carga general sobre Bodega nº 3 (eslora: 25,00 m)." points="682,336 1007,333 1007,374 682,376"/>
  <polygon class="hz hz-carga" data-t="Bodega nº 3 (25,00 m)" data-d="Bodega inferior principal nº 3 (eslora entre mamparos: 25,00 m)." points="605,376 1007,374 1007,463 605,463"/>
  <rect class="hz hz-comb" data-t="Tanques de Combustible 11 y 12 (Doble Fondo)" data-d="Doble fondo popel de Bodega nº 3 destinado a combustible (11 Br y 12 Er)." x="605" y="463" width="185" height="24"/>
  <rect class="hz hz-agua" data-t="Tanques de Agua Dulce 7 y 8 (Doble Fondo)" data-d="Doble fondo proel de Bodega nº 3 destinado a agua dulce (7 Br y 8 Er)." x="790" y="463" width="217" height="24"/>

  <!-- Deep Tanks Centrales / Lastre 5 y 6 (X: 1007..1134 | 8,00 m) -->
  <rect class="hz hz-agua" data-t="Deep Tanks / Lastre 5 y 6 (8,00 m)" data-d="Tanques profundos centrales de lastre (5 Br y 6 Er) junto a la Cuaderna Maestra ⊗ (8,00 m)." x="1007" y="374" width="127" height="113"/>

  <!-- Bodega 2, Entrepuente 2 y Lastre 3-4 (X: 1007/1134..1413 | 17,50 m) -->
  <polygon class="hz hz-ent" data-t="Entrepuente nº 2 (17,50 m)" data-d="Espacio superior de carga general sobre Bodega nº 2 (eslora: 17,50 m)." points="1007,333 1413,326 1413,366 1007,374"/>
  <polygon class="hz hz-carga" data-t="Bodega nº 2 (17,50 m)" data-d="Bodega inferior nº 2 (eslora entre mamparos: 17,50 m)." points="1134,372 1413,366 1413,463 1134,463"/>
  <rect class="hz hz-agua" data-t="Tanques de Lastre 3 y 4 (Doble Fondo)" data-d="Doble fondo de agua de lastre bajo Bodega nº 2 (3 Br y 4 Er)." x="1134" y="463" width="279" height="24"/>

  <!-- Bodega 1, Entrepuente 1 y Lastre 1-2 (X: 1413..1681 | 16,70 m) -->
  <polygon class="hz hz-ent" data-t="Entrepuente nº 1 (16,70 m)" data-d="Espacio superior de carga general en proa sobre Bodega nº 1 (eslora: 16,70 m)." points="1413,326 1681,318 1681,360 1413,366"/>
  <polygon class="hz hz-carga" data-t="Bodega nº 1 (16,70 m)" data-d="Bodega inferior de proa nº 1 (eslora entre mamparos: 16,70 m)." points="1413,366 1681,360 1681,463 1413,463"/>
  <rect class="hz hz-agua" data-t="Tanques de Lastre 1 y 2 (Doble Fondo)" data-d="Doble fondo de agua de lastre bajo Bodega nº 1 (1 Br y 2 Er)." x="1413" y="463" width="268" height="24"/>

  <!-- Deep Tanks Proa (X: 1681..1792 | 7,00 m) y Pique Proa (X: 1792..1896 | 6,20 m) -->
  <polygon class="hz hz-agua" data-t="Deep Tanks de Proa (7,00 m)" data-d="Tanques profundos de proa para lastre/combustible (eslora: 7,00 m)." points="1681,360 1792,356 1792,484 1681,487"/>
  <polygon class="hz hz-agua" data-t="Pique de Proa (6,20 m)" data-d="Tanque extremo de proa desde el mamparo de colisión hasta la roda (6,20 m)." points="1792,356 1910,350 1880,484 1792,484"/>

  <!-- Líneas de referencia pasantes (Ppp=126, ⊗=1007, Ppr=1896) -->
  <line class="hl" data-t="Perpendicular de Popa (Ppp)" data-d="Línea vertical de referencia en popa (abscisa 0,00 m desde Ppp / +55,00 m a popa de ⊗)." x1="126" y1="180" x2="126" y2="565"/>
  <line class="hl" data-t="Cuaderna Maestra (⊗)" data-d="Sección transversal media equidistante entre Ppp y Ppr (55,00 m). Origen de coordenadas longitudinales (±⊗)." x1="1007" y1="260" x2="1007" y2="615"/>
  <line class="hl" data-t="Perpendicular de Proa (Ppr)" data-d="Intersección de la flotación de verano con la roda (+110,00 m desde Ppp / −55,00 m a proa de ⊗)." x1="1896" y1="180" x2="1896" y2="565"/>
</svg>
<svg viewBox="0 0 2072 682" width="100%" height="365" style="margin-top:6px;" xmlns="http://w3.org">
  <defs>
    <clipPath id="clip-cubierta">
      <path d="M 126,181 C 280,96 480,62 720,62 L 1380,62 C 1580,62 1740,80 1882,118 L 1994,181 L 1882,244 C 1740,282 1580,300 1380,300 L 720,300 C 480,300 280,266 126,181 Z"/>
    </clipPath>
    <clipPath id="clip-bodegas">
      <path d="M 213,504 C 365,424 525,384 700,384 L 1360,384 C 1530,384 1655,398 1763,424 L 1882,462 L 1994,504 L 1882,546 L 1763,584 C 1655,610 1530,624 1360,624 L 700,624 C 525,624 365,584 213,504 Z"/>
    </clipPath>
  </defs>
  <image href="data:image/png;base64,__B64_P__" x="0" y="0" width="2072" height="682" preserveAspectRatio="xMidYMid meet"/>

  <g clip-path="url(#clip-cubierta)">
  <polygon class="hz hz-agua" data-t="Cubierta Principal: Pique de Popa" data-d="Extremo popel en cubierta principal (5,10 m)." points="126,181 213,130 213,232"/>
  <path class="hz hz-maq" data-t="Cubierta Principal: Pañoles" data-d="Distribución en planta bajo Cubierta Principal a popa (24,50 m)." d="M 213,130 Q 380,64 631,62 L 631,300 Q 380,298 213,232 Z"/>

  <!-- 4 Tanques altos con aspas exactas (9 y 15 Babor arriba; 16 y 10 Estribor abajo) -->
  <rect class="hz hz-agua" data-t="Tanque Agua Dulce nº 9 (Babor)" data-d="Tanque alto lateral de agua dulce banda de Babor." x="631" y="62" width="34" height="58"/>
  <rect class="hz hz-comb" data-t="Tanque Combustible nº 15 (Babor)" data-d="Tanque alto interior de combustible banda de Babor." x="631" y="120" width="84" height="61"/>
  <rect class="hz hz-comb" data-t="Tanque Combustible nº 16 (Estribor)" data-d="Tanque alto interior de combustible banda de Estribor." x="631" y="181" width="84" height="61"/>
  <rect class="hz hz-agua" data-t="Tanque Agua Dulce nº 10 (Estribor)" data-d="Tanque alto lateral de agua dulce banda de Estribor." x="631" y="242" width="34" height="58"/>

  <!-- Entrepuentes 3, 2, 1 y Pique de Proa -->
  <rect class="hz hz-ent" data-t="Cubierta Principal: Entrepuente nº 3 (25,00 m)" data-d="Espacio superior de carga general sobre Bodega nº 3 (Br y Er)." x="715" y="62" width="342" height="238"/>
  <rect class="hz hz-ent" data-t="Cubierta Principal: Entrepuente nº 2 (17,50 m)" data-d="Espacio superior de carga general sobre Bodega nº 2 (Br y Er)." x="1057" y="62" width="428" height="238"/>
  <path class="hz hz-ent" data-t="Cubierta Principal: Entrepuente nº 1 (16,70 m)" data-d="Espacio superior de carga general en proa sobre Bodega nº 1." d="M 1485,62 Q 1650,64 1763,88 L 1763,274 Q 1650,298 1485,300 Z"/>
  <path class="hz hz-agua" data-t="Cubierta Principal: Pique de Proa" data-d="Extremo proel en cubierta principal (6,20 m)." d="M 1882,118 Q 1945,145 1994,181 Q 1945,217 1882,244 Z"/>
  </g>
  <g clip-path="url(#clip-bodegas)">
  <path class="hz hz-sala" data-t="Planta: Compartimiento de Máquinas (24,50 m)" data-d="Sala de máquinas principal en plan de bodegas sobre tanques 13 Br y 14 Er." d="M 213,504 Q 410,415 631,384 L 631,624 Q 410,593 213,504 Z"/>
  <rect class="hz hz-carga" data-t="Planta: Bodega nº 3 (25,00 m)" data-d="Plan de Bodega nº 3 sobre los tanques de doble fondo 11, 12, 7 y 8." x="631" y="384" width="426" height="240"/>

  <!-- Deep Tanks Centrales divididos por crujía (Br arriba / Er abajo) -->
  <rect class="hz hz-agua" data-t="Deep Tank nº 5 (Babor — Central)" data-d="Tanque profundo central banda de Babor (8,00 m)." x="1057" y="384" width="131" height="120"/>
  <rect class="hz hz-agua" data-t="Deep Tank nº 6 (Estribor — Central)" data-d="Tanque profundo central banda de Estribor (8,00 m)." x="1057" y="504" width="131" height="120"/>

  <!-- Bodegas 2 y 1 + Deep Tanks Proa (Br / Er) -->
  <rect class="hz hz-carga" data-t="Planta: Bodega nº 2 (17,50 m)" data-d="Plan de Bodega nº 2 sobre los tanques de lastre 3 Br y 4 Er." x="1188" y="384" width="297" height="240"/>
  <path class="hz hz-carga" data-t="Planta: Bodega nº 1 (16,70 m)" data-d="Plan de Bodega nº 1 sobre los tanques de lastre 1 Br y 2 Er." d="M 1485,384 Q 1645,388 1763,424 L 1763,584 Q 1645,620 1485,624 Z"/>
  <polygon class="hz hz-agua" data-t="Deep Tank de Proa (Babor)" data-d="Tanque profundo de proa banda de Babor (7,00 m)." points="1763,424 1882,462 1882,504 1763,504"/>
  <polygon class="hz hz-agua" data-t="Deep Tank de Proa (Estribor)" data-d="Tanque profundo de proa banda de Estribor (7,00 m)." points="1763,504 1882,504 1882,546 1763,584"/>

  </g>
  <!-- Perpendiculares pasantes en ambas plantas (Ppp=126, ⊗=1057, Ppr=1994) -->
  <line class="hl" data-t="Perpendicular de Popa (Ppp)" data-d="Referencia vertical en popa (abscisa 0,00 m desde Ppp)." x1="126" y1="30" x2="126" y2="335"/>
  <line class="hl" data-t="Cuaderna Maestra (⊗)" data-d="Sección transversal media a 55,00 m entre Ppp y Ppr." x1="1057" y1="45" x2="1057" y2="635"/>
  <line class="hl" data-t="Perpendicular de Proa (Ppr)" data-d="Referencia vertical en proa (+110,00 m desde Ppp)." x1="1994" y1="30" x2="1994" y2="335"/>
</svg>
<div style="display:flex;justify-content:center;gap:22px;flex-wrap:wrap;margin-top:6px;font-size:11px;font-weight:700;color:#334155;">
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(2,132,199,0.45);border:1.5px solid #0284C7;border-radius:2px;margin-right:5px;"></span>Lastre y Agua Dulce (1–10)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(217,119,6,0.45);border:1.5px solid #D97706;border-radius:2px;margin-right:5px;"></span>Combustible FO/DO (11–16)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(16,185,129,0.40);border:1.5px solid #059669;border-radius:2px;margin-right:5px;"></span>Bodegas (1–3)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(13,148,136,0.40);border:1.5px solid #0F766E;border-radius:2px;margin-right:5px;"></span>Entrepuentes (1–3)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(99,102,241,0.38);border:1.5px solid #4F46E5;border-radius:2px;margin-right:5px;"></span>Pañoles</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(225,29,72,0.38);border:1.5px solid #E11D48;border-radius:2px;margin-right:5px;"></span>Cámara de Máquinas</span>
</div>
<div id="echo-tip"></div>
<script>
  const tip = document.getElementById("echo-tip");
  document.querySelectorAll(".hz, .hl").forEach(el => {
    el.addEventListener("mouseenter", () => {
      tip.innerHTML = `<div style="font-weight:800;color:#0369A1;margin-bottom:2px;">${el.getAttribute("data-t")}</div><div style="color:#334155;">${el.getAttribute("data-d")}</div>`;
      tip.style.display = "block";
    });
    el.addEventListener("mousemove", e => {
      const r = el.closest("svg").getBoundingClientRect();
      const relY = (e.clientY - r.top) / r.height;
      const x = Math.min(window.innerWidth - 255, Math.max(10, e.clientX + 16));
      const y = relY > 0.58 ? (e.clientY + 22) : Math.max(8, e.clientY - 68);
      tip.style.left = x + "px";
      tip.style.top = y + "px";
    });
    el.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  });
</script>
</div>"""
    components.html(html.replace("__B64__", b64).replace("__B64_P__", b64_p), height=820)
