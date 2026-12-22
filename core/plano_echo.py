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
    <clipPath id="clip-cubierta"><path d="M 124,46 L 138,154 L 152,148 L 166,142 L 180,136 L 194,131 L 208,125 L 222,121 L 236,116 L 250,112 L 264,108 L 278,103 L 292,100 L 306,97 L 320,93 L 334,90 L 348,87 L 362,84 L 376,81 L 390,79 L 404,76 L 418,75 L 432,72 L 446,70 L 460,68 L 474,66 L 488,64 L 502,63 L 516,62 L 530,60 L 544,59 L 558,59 L 572,58 L 586,58 L 600,56 L 614,56 L 628,56 L 642,55 L 656,55 L 670,55 L 684,55 L 698,55 L 712,55 L 726,55 L 740,55 L 754,55 L 768,55 L 782,55 L 796,55 L 810,55 L 824,55 L 838,55 L 852,55 L 866,55 L 880,55 L 894,55 L 908,55 L 922,55 L 936,54 L 950,55 L 964,55 L 978,54 L 992,55 L 1006,55 L 1020,54 L 1034,54 L 1048,55 L 1062,55 L 1076,54 L 1090,55 L 1104,54 L 1118,54 L 1132,55 L 1146,55 L 1160,55 L 1174,55 L 1188,54 L 1202,54 L 1216,54 L 1230,54 L 1244,54 L 1258,54 L 1272,54 L 1286,54 L 1300,54 L 1314,54 L 1328,54 L 1342,53 L 1356,53 L 1370,53 L 1384,53 L 1398,54 L 1412,53 L 1426,54 L 1440,54 L 1454,53 L 1468,54 L 1482,54 L 1496,55 L 1510,55 L 1524,55 L 1538,56 L 1552,57 L 1566,58 L 1580,60 L 1594,61 L 1608,62 L 1622,64 L 1636,66 L 1650,67 L 1664,69 L 1678,72 L 1692,74 L 1706,76 L 1720,78 L 1734,81 L 1748,84 L 1762,86 L 1776,90 L 1790,92 L 1804,96 L 1818,100 L 1832,103 L 1846,106 L 1860,111 L 1874,115 L 1888,119 L 1902,125 L 1916,132 L 1930,139 L 1944,146 L 1958,154 L 1972,162 L 1986,172 L 1986,190 L 1972,198 L 1958,206 L 1944,213 L 1930,319 L 1916,226 L 1902,319 L 1888,319 L 1874,319 L 1860,247 L 1846,252 L 1832,319 L 1818,319 L 1804,319 L 1790,319 L 1776,270 L 1762,319 L 1748,275 L 1734,278 L 1720,281 L 1706,283 L 1692,285 L 1678,288 L 1664,290 L 1650,292 L 1636,294 L 1622,295 L 1608,297 L 1594,297 L 1580,299 L 1566,300 L 1552,301 L 1538,302 L 1524,303 L 1510,304 L 1496,304 L 1482,304 L 1468,305 L 1454,305 L 1440,305 L 1426,305 L 1412,305 L 1398,306 L 1384,305 L 1370,305 L 1356,305 L 1342,305 L 1328,305 L 1314,306 L 1300,305 L 1286,306 L 1272,306 L 1258,305 L 1244,305 L 1230,305 L 1216,306 L 1202,305 L 1188,306 L 1174,306 L 1160,305 L 1146,305 L 1132,305 L 1118,306 L 1104,306 L 1090,305 L 1076,306 L 1062,305 L 1048,306 L 1034,306 L 1020,306 L 1006,306 L 992,306 L 978,306 L 964,306 L 950,306 L 936,306 L 922,306 L 908,306 L 894,306 L 880,306 L 866,306 L 852,306 L 838,307 L 824,307 L 810,307 L 796,306 L 782,307 L 768,307 L 754,307 L 740,307 L 726,307 L 712,307 L 698,307 L 684,307 L 670,307 L 656,307 L 642,308 L 628,307 L 614,307 L 600,307 L 586,307 L 572,307 L 558,306 L 544,305 L 530,304 L 516,303 L 502,302 L 488,301 L 474,299 L 460,298 L 446,296 L 432,295 L 418,294 L 404,291 L 390,289 L 376,288 L 362,285 L 348,282 L 334,280 L 320,276 L 306,274 L 292,270 L 278,267 L 264,262 L 250,259 L 236,254 L 222,249 L 208,245 L 194,239 L 180,233 L 166,227 L 152,220 L 138,212 L 124,273 Z"/></clipPath>
    <clipPath id="clip-bodegas"><path d="M 166,459 L 180,494 L 194,449 L 208,443 L 222,479 L 236,475 L 250,472 L 264,468 L 278,464 L 292,460 L 306,456 L 320,452 L 334,449 L 348,445 L 362,441 L 376,437 L 390,433 L 404,429 L 418,425 L 432,421 L 446,416 L 460,413 L 474,408 L 488,404 L 502,401 L 516,397 L 530,392 L 544,389 L 558,384 L 572,381 L 586,376 L 600,372 L 614,369 L 628,366 L 1062,366 L 1076,380 L 1090,396 L 1104,412 L 1118,428 L 1132,418 L 1146,403 L 1160,387 L 1174,372 L 1188,366 L 1426,366 L 1440,366 L 1454,366 L 1468,366 L 1482,366 L 1496,367 L 1510,368 L 1524,370 L 1538,373 L 1552,374 L 1566,376 L 1580,378 L 1594,381 L 1608,384 L 1622,387 L 1636,390 L 1650,394 L 1664,397 L 1678,402 L 1692,406 L 1706,410 L 1720,415 L 1734,420 L 1748,425 L 1762,430 L 1776,419 L 1790,424 L 1804,429 L 1818,434 L 1832,438 L 1846,443 L 1860,482 L 1874,452 L 1888,457 L 1902,461 L 1916,465 L 1930,488 L 1944,474 L 1958,478 L 1972,483 L 1986,487 L 1986,519 L 1972,523 L 1958,529 L 1944,533 L 1930,538 L 1916,542 L 1902,633 L 1888,633 L 1874,633 L 1860,633 L 1846,632 L 1832,633 L 1818,632 L 1804,633 L 1790,586 L 1776,590 L 1762,594 L 1748,583 L 1734,588 L 1720,594 L 1706,598 L 1692,603 L 1678,607 L 1664,611 L 1650,614 L 1636,617 L 1622,621 L 1608,623 L 1594,626 L 1580,628 L 1566,631 L 1552,633 L 1538,635 L 1524,637 L 1510,639 L 1496,641 L 1482,643 L 1468,643 L 1454,643 L 1440,643 L 1426,643 L 1188,643 L 1174,638 L 1160,622 L 1146,608 L 1132,592 L 1118,581 L 1104,597 L 1090,612 L 1076,626 L 1062,643 L 628,643 L 614,642 L 600,640 L 586,635 L 572,631 L 558,628 L 544,623 L 530,618 L 516,615 L 502,611 L 488,606 L 474,603 L 460,599 L 446,594 L 432,591 L 418,586 L 404,582 L 390,578 L 376,574 L 362,570 L 348,565 L 334,561 L 320,556 L 306,552 L 292,548 L 278,543 L 264,539 L 250,535 L 236,531 L 222,526 L 208,565 L 194,561 L 180,555 L 166,549 Z"/></clipPath>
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
  <path class="hz hz-ent" data-t="Cubierta Principal: Entrepuente nº 1 (16,70 m)" data-d="Espacio superior de carga general en proa sobre Bodega nº 1." d="M 1485,62 Q 1700,66 1882,118 L 1882,244 Q 1700,296 1485,300 Z"/>
  <path class="hz hz-agua" data-t="Cubierta Principal: Pique de Proa" data-d="Extremo proel en cubierta principal (6,20 m)." d="M 1882,118 Q 1945,145 1994,181 Q 1945,217 1882,244 Z"/>
  </g>
  <g clip-path="url(#clip-bodegas)">
  <polygon class="hz hz-agua" data-t="Planta: Popa / Codaste (Bodegas)" data-d="Extremo popel de bocina y codaste en plan de bodegas." points="126,504 213,460 213,548"/>
  <path class="hz hz-sala" data-t="Planta: Compartimiento de Máquinas (24,50 m)" data-d="Sala de máquinas principal en plan de bodegas sobre tanques 13 Br y 14 Er." d="M 213,504 Q 410,415 631,384 L 631,624 Q 410,593 213,504 Z"/>
  <rect class="hz hz-carga" data-t="Planta: Bodega nº 3 (25,00 m)" data-d="Plan de Bodega nº 3 sobre los tanques de doble fondo 11, 12, 7 y 8." x="631" y="384" width="426" height="240"/>

  <!-- Deep Tanks Centrales completos de Babor a Estribor (8,00 m) -->
  <rect class="hz hz-agua" data-t="Deep Tanks Centrales / Lastre 5 y 6 (8,00 m)" data-d="Tanques profundos centrales de banda a banda (Br y Er) junto a la Cuaderna Maestra ⊗ (8,00 m)." x="1057" y="376" width="131" height="256"/>

  <!-- Bodegas 2 y 1 + Deep Tanks Proa (Br / Er) -->
  <rect class="hz hz-carga" data-t="Planta: Bodega nº 2 (17,50 m)" data-d="Plan de Bodega nº 2 sobre los tanques de lastre 3 Br y 4 Er." x="1188" y="384" width="297" height="240"/>
  <path class="hz hz-carga" data-t="Planta: Bodega nº 1 (16,70 m)" data-d="Plan de Bodega nº 1 sobre los tanques de lastre 1 Br y 2 Er." d="M 1485,384 Q 1645,388 1763,424 L 1763,584 Q 1645,620 1485,624 Z"/>
  <polygon class="hz hz-agua" data-t="Deep Tank de Proa (Babor)" data-d="Tanque profundo de proa banda de Babor (7,00 m)." points="1763,420 1994,504 1763,504"/>
  <polygon class="hz hz-agua" data-t="Deep Tank de Proa (Estribor)" data-d="Tanque profundo de proa banda de Estribor (7,00 m)." points="1763,504 1994,504 1763,588"/>

  </g>
  <!-- Perpendiculares pasantes en ambas plantas (Ppp=126, ⊗=1057, Ppr=1994) -->
  <line class="hl" data-t="Perpendicular de Popa (Ppp)" data-d="Referencia vertical en popa (abscisa 0,00 m desde Ppp)." x1="126" y1="30" x2="126" y2="335"/>
  <line class="hl" data-t="Cuaderna Maestra (⊗)" data-d="Sección transversal media a 55,00 m entre Ppp y Ppr." x1="1057" y1="45" x2="1057" y2="635"/>
  <line class="hl" data-t="Perpendicular de Proa (Ppr)" data-d="Referencia vertical en proa (+110,00 m desde Ppp)." x1="1994" y1="30" x2="1994" y2="335"/>
</svg>
<div style="display:flex;justify-content:center;gap:14px;flex-wrap:wrap;margin-top:8px;font-size:10.5px;font-weight:700;color:#334155;">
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
    components.html(html.replace("__B64__", b64).replace("__B64_P__", b64_p), height=845)
    render_tabla_echo()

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
    ("CARGA", "Entrepuente nº 2", "1.140,000", "660,000", "7,700", "5.082,000", "-13,000", "-8.580,000", "—", "—", "—"),
    ("CARGA", "Entrepuente nº 3", "1.050,000", "530,000", "7,700", "4.081,000", "+12,800", "+6.784,000", "—", "—", "—"),
    ("CARGA", "Deep Tank Central, Babor", "350,000", "175,000", "3,650", "638,700", "-3,300", "-577,500", "—", "—", "50,0"),
    ("CARGA", "Deep Tank Central, Estribor", "350,000", "175,000", "3,650", "638,700", "-3,300", "-577,500", "—", "—", "50,0"),
    ("DESPLAZ. VERANO", "Condición Desplazamiento Verano", "—", "8.200,000", "5,390", "44.198,000", "-0,030", "-246,000", "—", "—", "—"),
    ("AGUA DE LASTRE A.L.", "Pique de Proa", "100,000", "102,500", "4,100", "420,660", "-50,000", "-5.130,000", "—", "—", "2,5"),
    ("AGUA DE LASTRE A.L.", "Deep Tank Proa", "360,000", "369,300", "3,970", "1.466,000", "-44,700", "-16.507,700", "—", "—", "30,0"),
    ("AGUA DE LASTRE A.L.", "Pique de Popa", "40,000", "41,040", "5,230", "214,630", "+51,500", "+2.113,560", "—", "—", "10,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 1", "90,000", "92,340", "0,650", "60,000", "-32,100", "-2.964,110", "+3,200", "+295,480", "45,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 2", "90,000", "92,340", "0,650", "60,000", "-32,100", "-2.964,110", "-3,200", "-295,480", "45,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 3", "130,000", "133,380", "0,600", "80,000", "-16,400", "-2.187,430", "+3,900", "+520,180", "110,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 4", "130,000", "133,380", "0,600", "80,000", "-16,400", "-2.187,430", "-3,900", "-520,180", "110,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 5", "60,000", "61,560", "0,600", "37,000", "-3,300", "-203,150", "+3,900", "+240,000", "50,0"),
    ("AGUA DE LASTRE A.L.", "Tanque nº 6", "60,000", "61,560", "0,600", "37,000", "-3,300", "-203,150", "-3,900", "-240,000", "50,0"),
]

def render_tabla_echo():
    st.markdown("""<style>
@import url('https://googleapis.com');
.upc-card { font-family:'STIX Two Text',Georgia,serif !important; margin-top:16px; margin-bottom:12px; padding:16px 20px; background:#FAFAFA; border:1px solid #CBD5E1; border-radius:10px; color:#1E293B; }
.upc-card * { font-family:'STIX Two Text',Georgia,serif !important; }
.upc-tbl-wrap { width:100%; overflow-x:visible; margin-top:8px; border:1px solid #CBD5E1; border-radius:8px; background:#FFFFFF; }
.upc-tbl { width:100%; border-collapse:collapse; font-family:'STIX Two Text',Georgia,serif !important; font-size:0.88rem; line-height:1.4; }
.upc-tbl th { background:#F1F5F9; color:#0F172A; font-weight:700; padding:8px 6px; text-align:center; border:1px solid #CBD5E1; font-size:0.82rem; }
.upc-tbl td { padding:5px 7px; border:1px solid #E2E8F0; text-align:right; color:#1E293B; white-space:nowrap; }
.upc-tbl td.txt-l { text-align:left; font-weight:600; }
.upc-tbl td.grp { text-align:left; font-weight:700; color:#475569; font-size:0.80rem; }
.upc-tbl tr:nth-child(even) { background:#FAFAFA; }
.upc-tbl tr.tot-row { background:#F1F5F9 !important; font-weight:700; border-top:1.5px solid #94A3B8; border-bottom:1.5px solid #94A3B8; }
</style>
<div class="upc-card">
  <div style="font-size:1.18rem;font-weight:700;color:#0F172A;margin-bottom:10px;border-bottom:1.5px solid #334155;padding-bottom:6px;">Capacidades, Centros de Gravedad y Momentos de Bodegas y Tanques — Buque Tipo «E»</div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px 24px;font-size:0.96rem;color:#334155;">
    <div><span style="color:#475569;">Eslora entre perpendiculares:</span> <b style="color:#0F172A;">110,00 m</b></div>
    <div><span style="color:#475569;">Manga de trazado:</span> <b style="color:#0F172A;">17,30 m</b></div>
    <div><span style="color:#475569;">Puntal cubierta superior:</span> <b style="color:#0F172A;">8,90 m</b></div>
    <div><span style="color:#475569;">Desplazamiento de verano:</span> <b style="color:#0F172A;">8.200,00 Tm</b></div>
    <div><span style="color:#475569;">Peso muerto:</span> <b style="color:#0F172A;">5.150,00 Tm</b></div>
    <div><span style="color:#475569;">Calado de verano:</span> <b style="color:#0F172A;">5,80 m</b></div>
  </div>
</div>""", unsafe_allow_html=True)

    grupos = ["Todos"] + list(dict.fromkeys(r[0] for r in DATOS_ECHO))
    sel = st.selectbox("Filtrar por compartimento / fluido:", grupos, key="filtro_tabla_echo")
    filas = [r for r in DATOS_ECHO if sel == "Todos" or r[0] == sel]

    th = """<tr>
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
      <th>ΔGM libre<br>(mm)</th>
    </tr>"""
    trs = []
    for r in filas:
        cls = ' class="tot-row"' if "CONDICIÓN" in r[0] or "DESPLAZ." in r[0] else ""
        tds = f'<td class="grp">{r[0]}</td><td class="txt-l">{r[1]}</td>' + "".join(f"<td>{c}</td>" for c in r[2:])
        trs.append(f"<tr{cls}>{tds}</tr>")

    st.markdown(f'<div class="upc-tbl-wrap"><table class="upc-tbl"><thead>{th}</thead><tbody>{"".join(trs)}</tbody></table></div>', unsafe_allow_html=True)
