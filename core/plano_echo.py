import base64, os
from core.marco import AJUSTE, incrusta

def _img_b64(rel_path):
    p = os.path.join(os.path.dirname(os.path.dirname(__file__)), rel_path)
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

# Estilo, etiqueta flotante y guion: los usa también el plano del Sirius
ESTILO = """<style>
  .hz { fill: rgba(255,255,255,0.01); stroke: rgba(255,255,255,0.01); cursor: pointer; transition: all 0.14s ease; }
  .hz-agua:hover  { fill: rgba(2,132,199,0.34);  stroke: #0284C7; stroke-width: 3.5px; }
  .hz-comb:hover  { fill: rgba(63,63,70,0.38);  stroke: #3F3F46; stroke-width: 3.5px; }
  .hz-carga:hover { fill: rgba(207,92,60,0.32); stroke: #A8452A; stroke-width: 3.5px; }
  .hz-ent:hover   { fill: rgba(242,184,75,0.42); stroke: #B07A14; stroke-width: 3.5px; }
  .hz-maq:hover   { fill: rgba(99,102,241,0.28); stroke: #4F46E5; stroke-width: 3.5px; }
  .hz-sala:hover  { fill: rgba(15,118,110,0.28);  stroke: #0F766E; stroke-width: 3.5px; }
  #echo-tip { position:fixed; display:none; pointer-events:none; z-index:9999; background:rgba(255,255,255,0.92); backdrop-filter:blur(6px); color:#0F172A; padding:6px 10px; border-radius:7px; max-width:240px; box-shadow:0 4px 14px rgba(15,23,42,0.16); border:1px solid #CBD5E1; border-left:3.5px solid #0284C7; font-size:11px; line-height:1.35; }
</style>
"""
GUION = """<div id="echo-tip"></div>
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
"""

def render_plano_echo():
    b64 = _img_b64("assets/echo_perfil_orig.png")
    b64_p = _img_b64("assets/echo_plantas_orig.png")
    html = """<div style="font-family:Maestra,'Plus Jakarta Sans',sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:12px;padding:14px;">

__ESTILO__<svg viewBox="0 0 1986 626" style="display:block;width:100%;" xmlns="http://www.w3.org/2000/svg">
  <image href="data:image/png;base64,__B64__" x="0" y="0" width="1986" height="626" preserveAspectRatio="xMidYMid meet"/>

  <polygon class="hz hz-agua" data-t="Pique de Popa (5,10 m)" data-d="Tanque extremo de popa (lastre/trimado) desde codaste hasta mamparo de prensaestopas." points="128,318 210,321 210,487 173,487 172,426 166,416 156,410 128,399"/>
  <polygon class="hz hz-maq" data-t="Pañoles de Popa" data-d="Pañoles de contramaestre, pertrechos y víveres bajo cubierta principal a popa." points="210,271 605,288 605,333 210,321"/>
  <polygon class="hz hz-sala" data-t="Compartimiento de Máquinas (24,50 m)" data-d="Sala de máquinas principal, auxiliares y talleres (eslora entre mamparos: 24,50 m)." points="210,321 605,333 605,455 210,455"/>
  <polygon class="hz hz-comb" data-t="Tanques de Combustible 13 y 14 (Doble Fondo)" data-d="Tanques de doble fondo de Fuel-Oil / Gas-Oil bajo Cámara de Máquinas (13 Br y 14 Er)." points="210,455 604,455 604,487 210,487"/>
  <polygon class="hz hz-agua" data-t="Tanques de Agua Dulce 9 y 10" data-d="Tanques altos laterales de agua dulce en mamparo popel de Bodega nº 3 (9 Br y 10 Er)." points="606,289 638,289 638,335 606,335"/>
  <polygon class="hz hz-comb" data-t="Tanques de Combustible 15 y 16" data-d="Tanques altos laterales de combustible en mamparo popel de Bodega nº 3 (15 Br y 16 Er)." points="604,335 684,335 684,376 604,376"/>
  <polygon class="hz hz-ent" data-t="Entrepuente nº 3 (25,00 m)" data-d="Espacio superior de carga general sobre Bodega nº 3 (eslora: 25,00 m)." points="684,335 1007,336 1007,380 684,377"/>
  <polygon class="hz hz-carga" data-t="Bodega nº 3 (25,00 m)" data-d="Bodega inferior principal nº 3 (eslora entre mamparos: 25,00 m)." points="604,377 1007,380 1007,464 604,464"/>
  <polygon class="hz hz-comb" data-t="Tanques de Combustible 11 y 12 (Doble Fondo)" data-d="Doble fondo popel de Bodega nº 3 destinado a combustible (11 Br y 12 Er)." points="604,464 794,464 794,487 604,487"/>
  <polygon class="hz hz-agua" data-t="Tanques de Agua Dulce 7 y 8 (Doble Fondo)" data-d="Doble fondo proel de Bodega nº 3 destinado a agua dulce (7 Br y 8 Er)." points="797,464 1007,464 1007,487 797,487"/>
  <polygon class="hz hz-carga" data-t="Deep Tanks Centrales (8,00 m)" data-d="Tanques profundos de carga, uno a babor y otro a estribor, junto a la Cuaderna Maestra ⊗." points="1007,380 1132,380 1132,464 1007,464"/>
  <polygon class="hz hz-agua" data-t="Tanques de Lastre 5 y 6 (Doble Fondo)" data-d="Doble fondo de agua de lastre bajo los deep tanks centrales (5 Br y 6 Er)." points="1007,464 1132,464 1132,487 1007,487"/>
  <polygon class="hz hz-ent" data-t="Entrepuente nº 2 (25,50 m)" data-d="Espacio superior de carga general sobre los deep tanks centrales y la Bodega nº 2." points="1007,336 1132,334 1366,330 1414,329 1414,374 1132,379 1007,380"/>
  <polygon class="hz hz-carga" data-t="Bodega nº 2 (17,50 m)" data-d="Bodega inferior nº 2 (eslora entre mamparos: 17,50 m)." points="1132,379 1414,374 1414,464 1132,464"/>
  <polygon class="hz hz-agua" data-t="Tanques de Lastre 3 y 4 (Doble Fondo)" data-d="Doble fondo de agua de lastre bajo Bodega nº 2 (3 Br y 4 Er)." points="1132,464 1414,464 1414,487 1132,487"/>
  <polygon class="hz hz-ent" data-t="Entrepuente nº 1 (23,70 m)" data-d="Espacio superior de carga general en proa, sobre la Bodega nº 1 y los deep tanks de proa." points="1414,329 1566,321 1681,318 1792,311 1792,359 1681,363 1414,374"/>
  <polygon class="hz hz-carga" data-t="Bodega nº 1 (16,70 m)" data-d="Bodega inferior de proa nº 1 (eslora entre mamparos: 16,70 m)." points="1414,374 1681,363 1681,464 1414,464"/>
  <polygon class="hz hz-agua" data-t="Tanques de Lastre 1 y 2 (Doble Fondo)" data-d="Doble fondo de agua de lastre bajo Bodega nº 1 (1 Er y 2 Br)." points="1414,464 1681,464 1681,487 1414,487"/>
  <polygon class="hz hz-agua" data-t="Deep Tanks de Proa (7,00 m)" data-d="Tanques profundos de proa para lastre/combustible (eslora: 7,00 m)." points="1681,363 1792,359 1792,487 1681,487"/>
  <polygon class="hz hz-agua" data-t="Pique de Proa (6,20 m)" data-d="Tanque extremo de proa desde el mamparo de colisión hasta la roda (6,20 m)." points="1792,359 1915,349 1897,400 1884,447 1877,470 1863,484 1844,487 1792,487"/>

  <!-- Líneas de referencia pasantes (Ppp=126, ⊗=1007, Ppr=1896) -->
  <line class="hl" data-t="Perpendicular de Popa (Ppp)" data-d="Línea vertical de referencia en popa (abscisa 0,00 m desde Ppp / +55,00 m a popa de ⊗)." x1="126" y1="180" x2="126" y2="565"/>
  <line class="hl" data-t="Cuaderna Maestra (⊗)" data-d="Sección transversal media equidistante entre Ppp y Ppr (55,00 m). Origen de coordenadas longitudinales (±⊗)." x1="1007" y1="260" x2="1007" y2="615"/>
  <line class="hl" data-t="Perpendicular de Proa (Ppr)" data-d="Intersección de la flotación de verano con la roda (+110,00 m desde Ppp / −55,00 m a proa de ⊗)." x1="1896" y1="180" x2="1896" y2="565"/>
</svg>
<svg viewBox="0 0 2072 682" style="display:block;width:100%;margin-top:6px;" xmlns="http://www.w3.org/2000/svg">
  <image href="data:image/png;base64,__B64_P__" x="0" y="0" width="2072" height="682" preserveAspectRatio="xMidYMid meet"/>

  <polygon class="hz hz-agua" data-t="Cubierta Principal: Pique de Popa" data-d="Extremo popel en cubierta principal (5,10 m)." points="101,183 126,164 214,129 214,243 126,204"/>
  <polygon class="hz hz-maq" data-t="Cubierta Principal: Pañoles" data-d="Distribución en planta bajo Cubierta Principal a popa (24,50 m)." points="214,129 283,109 362,90 453,75 553,64 631,59 631,303 586,303 507,297 415,288 335,275 269,260 214,243"/>
  <polygon class="hz hz-agua" data-t="Tanque Agua Dulce nº 9 (Babor)" data-d="Tanque alto lateral de agua dulce banda de Babor." points="632,59 666,59 666,133 632,133"/>
  <polygon class="hz hz-comb" data-t="Tanque Combustible nº 15 (Babor)" data-d="Tanque alto interior de combustible banda de Babor." points="632,133 714,133 714,182 632,182"/>
  <polygon class="hz hz-comb" data-t="Tanque Combustible nº 16 (Estribor)" data-d="Tanque alto interior de combustible banda de Estribor." points="632,182 714,182 714,234 632,234"/>
  <polygon class="hz hz-agua" data-t="Tanque Agua Dulce nº 10 (Estribor)" data-d="Tanque alto lateral de agua dulce banda de Estribor." points="632,234 666,234 666,303 632,303"/>
  <polygon class="hz hz-ent" data-t="Cubierta Principal: Entrepuente nº 3 (25,00 m)" data-d="Espacio superior de carga general sobre Bodega nº 3 (Br y Er)." points="714,59 1056,59 1056,303 714,303"/>
  <polygon class="hz hz-ent" data-t="Cubierta Principal: Entrepuente nº 2 (25,50 m)" data-d="Espacio superior de carga general sobre los deep tanks centrales y la Bodega nº 2." points="1056,59 1486,61 1486,300 1056,303"/>
  <polygon class="hz hz-ent" data-t="Cubierta Principal: Entrepuente nº 1 (23,70 m)" data-d="Espacio superior de carga general en proa, sobre la Bodega nº 1 y los deep tanks de proa." points="1486,60 1592,66 1679,76 1758,91 1824,106 1883,124 1883,237 1811,258 1738,273 1658,285 1580,294 1486,300"/>
  <polygon class="hz hz-agua" data-t="Cubierta Principal: Pique de Proa" data-d="Extremo proel en cubierta principal (6,20 m)." points="1884,124 1943,151 1993,182 1943,214 1884,237"/>
  <polygon class="hz hz-agua" data-t="Planta: Pique de Popa" data-d="Tanque de lastre del extremo de popa, en planta." points="163,462 214,441 214,564 163,543"/>
  <polygon class="hz hz-sala" data-t="Planta: Compartimiento de Máquinas (24,50 m)" data-d="Sala de máquinas principal en plan de bodegas sobre tanques 13 Br y 14 Er." points="217,484 586,380 630,369 630,640 586,630 217,520"/>
  <polygon class="hz hz-carga" data-t="Planta: Bodega nº 3 (25,00 m)" data-d="Plan de Bodega nº 3 sobre los tanques de doble fondo 11, 12, 7 y 8." points="630,369 672,363 731,360 1056,361 1056,648 752,649 686,648 630,640"/>
  <polygon class="hz hz-carga" data-t="Deep Tank Central (Babor)" data-d="Tanque profundo de carga, banda de Babor (8,00 m), sobre el tanque de lastre 5." points="1056,362 1188,362 1188,503 1056,503"/>
  <polygon class="hz hz-carga" data-t="Deep Tank Central (Estribor)" data-d="Tanque profundo de carga, banda de Estribor (8,00 m), sobre el tanque de lastre 6." points="1056,503 1188,503 1188,648 1056,648"/>
  <polygon class="hz hz-carga" data-t="Planta: Bodega nº 2 (17,50 m)" data-d="Plan de Bodega nº 2 sobre los tanques de lastre 3 Br y 4 Er." points="1188,362 1355,363 1421,366 1486,370 1486,638 1421,644 1342,648 1188,647"/>
  <polygon class="hz hz-carga" data-t="Planta: Bodega nº 1 (16,70 m)" data-d="Plan de Bodega nº 1 sobre los tanques de lastre 1 Er y 2 Br." points="1486,370 1559,381 1633,396 1699,413 1763,435 1763,573 1699,596 1633,613 1559,628 1486,638"/>
  <polygon class="hz hz-agua" data-t="Deep Tanks de Proa (7,00 m)" data-d="Tanque profundo de proa para lastre, de banda a banda." points="1763,417 1883,458 1883,551 1763,591"/>
  <polygon class="hz hz-agua" data-t="Planta: Pique de Proa (6,20 m)" data-d="Tanque de lastre del extremo de proa." points="1883,458 2027,503 1883,551"/>
  <!-- Perpendiculares pasantes en ambas plantas (Ppp=126, ⊗=1057, Ppr=1994) -->
  <line class="hl" data-t="Perpendicular de Popa (Ppp)" data-d="Referencia vertical en popa (abscisa 0,00 m desde Ppp)." x1="126" y1="30" x2="126" y2="335"/>
  <line class="hl" data-t="Cuaderna Maestra (⊗)" data-d="Sección transversal media a 55,00 m entre Ppp y Ppr." x1="1057" y1="45" x2="1057" y2="635"/>
  <line class="hl" data-t="Perpendicular de Proa (Ppr)" data-d="Referencia vertical en proa (+110,00 m desde Ppp)." x1="1994" y1="30" x2="1994" y2="335"/>
</svg>
<div style="display:flex;justify-content:center;gap:14px;flex-wrap:wrap;margin-top:8px;font-size:10.5px;font-weight:700;color:#334155;">
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(2,132,199,0.45);border:1.5px solid #0284C7;border-radius:2px;margin-right:5px;"></span>Lastre y Agua Dulce (1–10)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(63,63,70,0.45);border:1.5px solid #3F3F46;border-radius:2px;margin-right:5px;"></span>Combustible FO/DO (11–16)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(207,92,60,0.40);border:1.5px solid #A8452A;border-radius:2px;margin-right:5px;"></span>Bodegas (1–3)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(242,184,75,0.55);border:1.5px solid #B07A14;border-radius:2px;margin-right:5px;"></span>Entrepuentes (1–3)</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(99,102,241,0.38);border:1.5px solid #4F46E5;border-radius:2px;margin-right:5px;"></span>Pañoles</span>
  <span><span style="display:inline-block;width:11px;height:11px;background:rgba(15,118,110,0.38);border:1.5px solid #0F766E;border-radius:2px;margin-right:5px;"></span>Cámara de Máquinas</span>
</div>
__GUION__</div>"""
    html = html.replace("__ESTILO__", ESTILO).replace("__GUION__", GUION)
    incrusta(html.replace("__B64__", b64).replace("__B64_P__", b64_p) + AJUSTE, height=845)
    render_tabla("Buque Tipo «E»", [
        ("Eslora entre perpendiculares", "110,00 m"), ("Manga de trazado", "17,30 m"), ("Puntal cubierta superior", "8,90 m"),
        ("Desplazamiento de verano", "8.200,00 Tm"), ("Peso muerto", "5.150,00 Tm"), ("Calado de verano", "5,80 m"),
    ], DATOS_ECHO, "ΔGM libre<br>(mm)", "filtro_tabla_echo")

import streamlit as st
import pandas as pd

DATOS_ECHO = [
    ("CONDICIÓN ROSCA", "Buque en Rosca", "—", "3.050,000", "6,450", "19.672,500", "+9,500", "+28.975,000", "—", "—", "—"),
    ("COMBUSTIBLE G.O.", "Tanque nº 11", "70,000", "60,000", "0,600", "36,000", "+20,700", "+1.242,000", "-3,500", "-210,000", "40,0"),
    ("COMBUSTIBLE G.O.", "Tanque nº 12", "70,000", "60,000", "0,600", "36,000", "+20,700", "+1.242,000", "+3,500", "+210,000", "40,0"),
    ("COMBUSTIBLE G.O.", "Tanque nº 13", "105,000", "90,000", "0,750", "67,500", "+34,400", "+3.096,000", "-3,000", "-270,000", "30,0"),
    ("COMBUSTIBLE G.O.", "Tanque nº 14", "105,000", "90,000", "0,750", "67,500", "+34,400", "+3.096,000", "+3,000", "+270,000", "30,0"),
    ("COMBUSTIBLE G.O.", "Tanque nº 15", "43,000", "37,000", "7,700", "284,900", "+22,200", "+821,400", "-1,500", "-55,500", "1,7"),
    ("COMBUSTIBLE G.O.", "Tanque nº 16", "43,000", "37,000", "7,700", "284,900", "+22,200", "+821,400", "+1,500", "+55,500", "1,7"),
    ("LUBRICANTE", "Lubricante", "25,000", "20,000", "7,500", "150,000", "+28,300", "+566,000", "—", "—", "—"),
    ("AGUA DULCE A.D.", "Tanque nº 7", "100,000", "100,000", "0,600", "60,000", "+7,800", "+780,000", "-4,000", "-400,000", "9,0"),
    ("AGUA DULCE A.D.", "Tanque nº 8", "100,000", "100,000", "0,600", "60,000", "+7,800", "+780,000", "+4,000", "+400,000", "9,0"),
    ("AGUA DULCE A.D.", "Tanque nº 9", "20,000", "20,000", "10,400", "208,000", "+24,000", "+480,000", "-5,100", "-102,000", "1,4"),
    ("AGUA DULCE A.D.", "Tanque nº 10", "20,000", "20,000", "10,400", "208,000", "+24,000", "+480,000", "+5,100", "+102,000", "1,4"),
    ("CONSUMOS", "Provisiones y Víveres", "—", "15,000", "7,700", "115,500", "+32,400", "+486,000", "—", "—", "—"),
    ("CONSUMOS", "Tripulación y Efectos", "—", "5,000", "13,000", "65,000", "+38,400", "+192,000", "—", "—", "—"),
    ("CARGA", "Bodega nº 1", "1.390,000", "700,000", "4,300", "3.010,000", "-32,000", "-22.400,000", "—", "—", "—"),
    ("CARGA", "Bodega nº 2", "1.540,000", "770,000", "3,220", "2.580,000", "-18,400", "-14.168,000", "—", "—", "—"),
    ("CARGA", "Bodega nº 3", "2.052,000", "1.026,000", "3,410", "3.499,000", "+12,000", "+12.312,000", "—", "—", "—"),
    ("CARGA", "Entrepuente nº 1", "920,000", "460,000", "7,400", "3.404,000", "-35,000", "-16.100,000", "—", "—", "—"),
    ("CARGA", "Entrepuente nº 2", "1.340,000", "660,000", "7,700", "5.082,000", "-13,000", "-8.580,000", "—", "—", "—"),
    ("CARGA", "Entrepuente nº 3", "1.050,000", "530,000", "7,700", "4.081,000", "+12,800", "+6.784,000", "—", "—", "—"),
    ("CARGA", "Deep Tank Central, Babor", "350,000", "175,000", "3,650", "638,700", "-3,300", "-577,500", "—", "—", "50,0"),
    ("CARGA", "Deep Tank Central, Estribor", "350,000", "175,000", "3,650", "638,700", "-3,300", "-577,500", "—", "—", "50,0"),
    ("DESPLAZ. VERANO", "Condición Desplazamiento Verano", "—", "8.200,000", "5,390", "44.198,000", "-0,030", "-246,000", "—", "—", "—"),
    ("AGUA DE LASTRE A.L.", "Pique de Proa", "100,000", "102,500", "4,100", "420,660", "-50,000", "-5.130,000", "—", "—", "2,5"),
    ("AGUA DE LASTRE A.L.", "Deep Tank Proa", "360,000", "369,300", "3,970", "1.466,000", "-44,700", "-16.507,700", "—", "—", "30,0"),
    ("AGUA DE LASTRE A.L.", "Pique de Popa", "40,000", "41,040", "5,230", "214,630", "+51,500", "+2.113,560", "—", "—", "10,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 1", "90,000", "92,340", "0,650", "60,000", "-32,100", "-2.964,110", "+3,200", "+295,480", "45,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 2", "90,000", "92,340", "0,650", "60,000", "-32,100", "-2.964,110", "-3,200", "-295,480", "45,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 3", "130,000", "133,380", "0,600", "80,000", "-16,400", "-2.187,430", "-3,900", "-520,180", "110,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 4", "130,000", "133,380", "0,600", "80,000", "-16,400", "-2.187,430", "+3,900", "+520,180", "110,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 5", "60,000", "61,560", "0,600", "37,000", "-3,300", "-203,150", "-3,900", "-240,000", "50,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 6", "60,000", "61,560", "0,600", "37,000", "-3,300", "-203,150", "+3,900", "+240,000", "50,0"),
]

def render_tabla(titulo, medidas, datos, ultima, clave):
    """Tabla de capacidades, centros de gravedad y momentos. `ultima` es la cabecera de la última columna."""
    celdas = "".join(f'<div><span style="color:#475569;">{n}:</span> <b style="color:#0F172A;">{v}</b></div>' for n, v in medidas)
    st.markdown("""<style>
.upc-card { font-family:Maestra,'STIX Two Text',Georgia,serif !important; margin-top:16px; margin-bottom:12px; padding:16px 20px; background:#FAFAFA; border:1px solid #CBD5E1; border-radius:10px; color:#1E293B; }
.upc-card * { font-family:Maestra,'STIX Two Text',Georgia,serif !important; }
.upc-tbl-wrap { width:100%; overflow-x:visible; margin-top:8px; border:1px solid #CBD5E1; border-radius:8px; background:#FFFFFF; }
.upc-tbl { width:100%; border-collapse:collapse; font-family:Maestra,'STIX Two Text',Georgia,serif !important; font-size:0.88rem; line-height:1.4; }
.upc-tbl th { background:#F1F5F9; color:#0F172A; font-weight:700; padding:8px 6px; text-align:center; border:1px solid #CBD5E1; font-size:0.82rem; }
.upc-tbl td { padding:5px 7px; border:1px solid #E2E8F0; text-align:right; color:#1E293B; white-space:nowrap; }
.upc-tbl td.txt-l { text-align:left; font-weight:600; }
.upc-tbl td.grp { text-align:left; font-weight:700; color:#475569; font-size:0.80rem; }
.upc-tbl tr:nth-child(even) { background:#FAFAFA; }
.upc-tbl tr.tot-row { background:#F1F5F9 !important; font-weight:700; border-top:1.5px solid #94A3B8; border-bottom:1.5px solid #94A3B8; }
</style>""" + f"""
<div class="upc-card">
  <div style="font-size:1.18rem;font-weight:700;color:#0F172A;margin-bottom:10px;border-bottom:1.5px solid #334155;padding-bottom:6px;">Capacidades, Centros de Gravedad y Momentos de Bodegas y Tanques — {titulo}</div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px 24px;font-size:0.96rem;color:#334155;">{celdas}</div>
</div>""", unsafe_allow_html=True)

    grupos = ["Todos"] + list(dict.fromkeys(r[0] for r in datos))
    sel = st.selectbox("Filtrar por compartimento / fluido:", grupos, key=clave)
    filas = [r for r in datos if sel == "Todos" or r[0] == sel]

    th = f"""<tr>
      <th style="text-align:left;">Grupo</th>
      <th style="text-align:left;">Descripción</th>
      <th>Cap.<br>(m³)</th>
      <th>Peso<br>(Tm)</th>
      <th>KG<br>(m)</th>
      <th>Mom. Vert.<br>(Tm·m)</th>
      <th>Dist. ⊗<br>(m)</th>
      <th>Mom. Long.<br>(Tm·m)</th>
      <th>Dist. ℄<br>(m)</th>
      <th>Mom. Transv.<br>(Tm·m)</th>
      <th>{ultima}</th>
    </tr>"""
    trs = []
    for r in filas:
        cls = ' class="tot-row"' if "CONDICIÓN" in r[0] or "DESPLAZ." in r[0] else ""
        tds = f'<td class="grp">{r[0]}</td><td class="txt-l">{r[1]}</td>' + "".join(f"<td>{c}</td>" for c in r[2:])
        trs.append(f"<tr{cls}>{tds}</tr>")

    st.markdown(f'<div class="upc-tbl-wrap"><table class="upc-tbl"><thead>{th}</thead><tbody>{"".join(trs)}</tbody></table></div>', unsafe_allow_html=True)
