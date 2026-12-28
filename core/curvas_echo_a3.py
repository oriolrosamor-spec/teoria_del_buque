import base64, json, os
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from core.marco import AJUSTE

def _img_b64(rel_path):
    p = os.path.join(os.path.dirname(os.path.dirname(__file__)), rel_path)
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def render_curvas_echo_a3():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    b64 = _img_b64("assets/echo_curvas_a3.png")
    df = pd.read_csv(os.path.join(base_dir, "data/echo_ch.csv"))
    rows_json = json.dumps(df.to_dict(orient="records"))

    with open(os.path.join(base_dir, "core/simulador/notas.js"), encoding="utf-8") as f:
        notas = f.read()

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
    <input id="cr-slider" type="range" min="2.20" max="7.00" step="0.02" value="5.80" style="width:210px;accent-color:#0284C7;cursor:pointer;">
    <span id="cr-val" style="font-size:12.5px;font-weight:800;color:#0284C7;min-width:54px;">5,80 m</span>
    <span style="font-size:11px;color:#64748B;">(Pincha una curva o búscala: se enciende con su color)</span>
  </div>
  <div id="cr-readout" style="font-size:11.2px;color:#1E293B;line-height:1.45;"></div>
</div>
<div style="background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;padding:8px 12px;margin-bottom:8px;font-family:'Plus Jakarta Sans',sans-serif;">
  <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
    <input id="cb-q" type="search" autocomplete="off" placeholder="Buscar parámetro: KC, asiento…" aria-label="Buscar parámetro" style="width:290px;max-width:100%;font-size:16px;padding:5px 9px;border:1px solid #94A3B8;border-radius:6px;">
    <span id="cb-k" style="display:contents;"></span>
  </div>
  <div id="cb-r" aria-live="polite" style="display:flex;flex-wrap:wrap;gap:2px 18px;font-size:13px;margin-top:6px;"></div>
</div>

<style>
  .ch-c { stroke: transparent; stroke-width: 9px; fill: none; stroke-linecap: round; pointer-events: none; }
  .ch-c.cerca { stroke: var(--c); stroke-opacity: 0.45; }
  .ch-c.on { stroke: var(--c); stroke-opacity: 1; }
  .cb { min-height: 32px; padding: 0 11px; font: 700 13px 'Plus Jakarta Sans',sans-serif; border: 1.5px solid var(--c); border-radius: 6px; background: #FFF; color: var(--c); cursor: pointer; }
  .cb[aria-pressed=true] { background: var(--c); color: #FFF; }
  #ch-tip { position:fixed; display:none; pointer-events:none; z-index:9999; background:rgba(255,255,255,0.93); backdrop-filter:blur(6px); color:#0F172A; padding:7px 11px; border-radius:7px; max-width:270px; box-shadow:0 4px 14px rgba(15,23,42,0.16); border:1px solid #CBD5E1; border-left:3.5px solid #0284C7; font-family:'Plus Jakarta Sans',sans-serif; font-size:11.5px; line-height:1.35; }
  .etiqueta{position:relative;background:#fff;border:2px solid #334155;border-radius:8px;padding:12px 14px;font:14px/1.4 system-ui,sans-serif;color:#0F172A}.etiqueta[hidden]{display:none}
.etiqueta p{margin:5px 0 0}.etiqueta b{display:block;padding-right:34px}.etiqueta .et-t{font-size:1.2rem}.etiqueta .et-f{font-weight:600;color:#475569}
.et-x{position:absolute;pointer-events:auto;top:2px;right:2px;width:44px;min-height:44px;padding:0;border:0;background:none;font-size:22px;line-height:1;cursor:pointer;color:#475569}
.et-s{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.et-s span{display:inline-flex;align-items:center;gap:6px;border-radius:6px;padding:3px 10px 3px 8px;font-weight:600}.et-s i{font:700 1.15rem/1 system-ui,sans-serif}.et-s .mas{background:#DCFCE7;color:#14532D}.et-s .menos{background:#FEE2E2;color:#7F1D1D}.et-s .no-toca{background:#F1F5F9;color:#64748B}
  .marco-cu { position: relative; } .etiqueta { margin-top: 8px; }
  @media (min-width: 701px) { .marco-cu .etiqueta { position: absolute; pointer-events:none; width: 300px; margin: 0; z-index: 2; box-shadow: 0 6px 20px #0F172A33; } }
</style>
<div class="marco-cu">
<svg id="ch-svg" viewBox="120 110 2680 1400" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;aspect-ratio:2680/1400;box-sizing:border-box;background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;cursor:grab;touch-action:none;">
  <g id="ch-vp">
    <image href="data:image/png;base64,__B64__" x="0" y="0" width="2924" height="1611" preserveAspectRatio="xMidYMid meet"/>
    <!-- Zonas interactivas sobre las 13 curvas reales con sus factores de escala originales -->
    <polyline class="ch-c" data-t="Corr — Corrección del desplazamiento por asiento" data-d="Escala: 1 cm = 0,05 Tm por cada cm de asiento. Rama de arriba: a popa se suma y a proa se resta. Rama de abajo: al revés." points="461,1417 451,1369 442,1320 432,1272 421,1224 410,1175 397,1127 382,1079 365,1030 347,982 326,934 303,885 278,837 252,788 224,740 199,700 205,691 236,643 268,594 300,546 333,497 364,449 394,400 421,352 446,303 466,255"/>
    <polyline class="ch-c" data-t="KC — Altura Centro de Carena sobre Quilla" data-d="Escala: 1 cm = 0,25 m sobre la línea base." points="421,1417 440,1369 459,1320 478,1272 498,1224 518,1175 538,1127 558,1079 578,1030 599,982 619,934 639,885 659,837 679,788 699,740 719,691 739,643 759,594 778,546 798,497 819,449 839,400 860,352 881,303 902,255"/>
    <polyline class="ch-c" data-t="Sm — Área Sumergida Sección Maestra" data-d="Escala: 1 cm = 5 m² de área transversal sumergida en ⊗." points="531,1417 564,1369 597,1321 630,1273 664,1224 697,1176 731,1128 764,1079 798,1031 832,983 865,934 898,886 932,838 965,789 998,741 1031,692 1064,644 1097,595 1130,547 1163,499 1195,450 1228,402 1261,353 1294,304 1327,256"/>
    <polyline class="ch-c" data-t="SF — Área de Flotación" data-d="Escala: 1 cm = 100 m² de superficie del plano de flotación." points="862,1419 865,1370 869,1322 874,1274 878,1225 882,1177 886,1128 891,1080 895,1031 900,983 904,934 908,886 912,837 917,789 921,740 925,692 929,643 934,595 938,546 943,498 948,449 953,401 959,352 964,303 971,255"/>
    <polyline class="ch-c" data-t="Tc — Toneladas por cm de Inmersión" data-d="Escala: 1 cm = 1 Tm/cm (incremento de desplazamiento al calar 1 cm)." points="882,1419 886,1370 890,1322 894,1274 898,1225 901,1177 905,1128 909,1080 913,1031 916,983 920,934 924,886 928,838 932,789 936,741 940,692 945,644 949,595 954,546 959,498 965,449 971,401 977,352 983,304 990,255"/>
    <polyline class="ch-c" data-t="Mu — Momento de Asiento Unitario" data-d="Escala: 1 cm = 5 Tm·m/cm (momento necesario para variar el asiento 1 cm)." points="970,1419 977,1371 985,1322 993,1274 1003,1226 1013,1177 1023,1129 1035,1080 1047,1032 1060,983 1074,935 1089,887 1104,838 1120,790 1137,741 1154,693 1172,644 1190,596 1209,547 1228,499 1248,450 1267,402 1287,353 1306,305 1326,256"/>
    <polyline class="ch-c" data-t="V — Volumen de Carena" data-d="Escala: 1 cm = 200 m³." points="844,1419 912,1370 980,1322 1048,1274 1116,1226 1184,1178 1252,1129 1320,1081 1389,1033 1459,985 1529,936 1599,888 1670,840 1742,791 1814,743 1887,695 1961,646 2035,598 2110,549 2186,501 2262,453 2338,404 2414,356 2490,307 2566,259"/>
    <polyline class="ch-c" data-t="D — Desplazamiento en agua salada" data-d="Escala: 1 cm = 200 Tm." points="862,1419 933,1371 1003,1322 1072,1274 1142,1226 1211,1178 1281,1130 1350,1081 1420,1033 1491,985 1561,937 1633,888 1705,840 1778,792 1851,743 1926,695 2001,646 2076,598 2153,550 2230,501 2308,453 2386,404 2464,356 2543,307 2621,259"/>
    <polyline class="ch-c" data-t="CML — Radio Metacéntrico Longitudinal" data-d="Escala: 1 cm = 6 m (distancia vertical del centro de carena C al metacentro longitudinal ML)." points="2722,1424 2543,1375 2377,1326 2227,1277 2096,1229 1982,1180 1885,1131 1802,1083 1730,1034 1668,985 1614,937 1565,888 1521,839 1482,791 1447,742 1414,694 1385,645 1359,596 1336,548 1314,499 1294,450 1275,402 1257,353 1239,304 1223,256"/>
    <polyline class="ch-c" data-t="KM — Altura Metacentro Transversal sobre Quilla" data-d="Escala: 1 cm = 0,25 m sobre la quilla (KMT = KC + CMT)." points="2409,1423 2270,1374 2152,1326 2052,1277 1968,1228 1898,1180 1840,1131 1790,1083 1749,1034 1714,985 1685,937 1660,888 1639,840 1622,791 1608,743 1596,694 1588,645 1581,597 1577,548 1574,500 1573,451 1573,402 1575,354 1578,305 1583,257"/>
    <polyline class="ch-c" data-t="⊗F — Distancia Centro de Flotación a ⊗" data-d="Escala: 1 cm = 0,25 m, con origen en la ordenada 35 (Popa + a la izq., Proa − a la der.)." points="2283,1423 2266,1374 2249,1326 2232,1277 2214,1229 2195,1180 2173,1132 2150,1083 2123,1035 2094,986 2063,938 2029,889 1992,841 1953,792 1911,743 1869,695 1825,646 1781,597 1736,549 1693,500 1651,451 1613,402 1577,354 1547,305 1523,256"/>
    <polyline class="ch-c" data-t="⊗C — Distancia Centro de Carena a ⊗" data-d="Escala: 1 cm = 0,25 m, con origen en la ordenada 35 (Popa + a la izq., Proa − a la der.)." points="2338,1423 2335,1374 2331,1326 2324,1278 2317,1229 2309,1181 2300,1132 2290,1084 2279,1035 2268,987 2257,938 2245,890 2232,841 2220,793 2207,744 2193,695 2180,647 2166,598 2151,550 2136,501 2120,452 2104,404 2086,355 2068,306 2048,258"/>
    <polyline class="ch-c" data-t="Kb — Coeficiente de Bloque" data-d="Escala: 1 cm = 0,02." points="1745,1421 1747,1373 1751,1325 1756,1276 1762,1228 1768,1179 1775,1131 1783,1083 1791,1034 1799,986 1807,937 1816,889 1825,840 1834,792 1843,743 1852,695 1862,646 1872,597 1883,549 1894,500 1906,452 1919,403 1933,355 1949,306 1967,257"/>
    <polyline class="ch-c" data-t="Kp — Coeficiente Prismático" data-d="Escala: 1 cm = 0,02." points="1870,1422 1875,1373 1880,1325 1886,1277 1891,1228 1897,1180 1903,1131 1908,1083 1914,1034 1920,986 1926,937 1932,889 1938,840 1944,792 1949,743 1955,695 1961,646 1967,598 1973,549 1979,501 1984,452 1990,403 1996,355 2001,306 2007,258"/>
    <polyline class="ch-c" data-t="Ks — Coeficiente de la Flotación" data-d="Escala: 1 cm = 0,02." points="1942,1422 1949,1374 1958,1325 1968,1277 1978,1228 1990,1180 2002,1132 2014,1083 2027,1035 2040,986 2052,938 2065,889 2078,841 2090,792 2102,744 2114,695 2126,647 2137,598 2149,550 2160,501 2172,452 2183,404 2196,355 2209,307 2222,258"/>
    <polyline class="ch-c" data-t="Km — Coeficiente de la Maestra" data-d="Escala: 1 cm = 0,02." points="2414,1423 2430,1375 2444,1326 2456,1278 2467,1229 2476,1181 2484,1133 2491,1084 2496,1036 2501,987 2506,939 2510,890 2513,842 2516,793 2519,745 2522,696 2524,647 2527,599 2529,550 2531,502 2533,453 2535,405 2536,356 2538,307 2539,259"/>

    <!-- Ruler horizontal de Calado Medio ajustado a la cuadrícula del escaneo, que está algo girada -->
    <line id="cr-line" x1="160" y1="501" x2="2765" y2="501" stroke="#0284C7" stroke-width="4" stroke-dasharray="18,8"/>
    <g id="cb-p"></g>
    <circle id="cr-knob" cx="160" cy="501" r="14" fill="#0284C7" stroke="#FFFFFF" stroke-width="3.5" style="cursor:ns-resize;"/>
  </g>
</svg>
<div id="cb-et" class="etiqueta" role="status" hidden></div>
</div>
<div id="ch-tip"></div>
<script>
  const CH_DATA = __DATA__;
  function interpRow(c) {
    if (c <= CH_DATA[0].Cm) return CH_DATA[0];
    if (c >= CH_DATA[CH_DATA.length-1].Cm) return CH_DATA[CH_DATA.length-1];
    for (let i = 0; i < CH_DATA.length - 1; i++) {
      const a = CH_DATA[i], b = CH_DATA[i+1];
      if (c >= a.Cm && c <= b.Cm) {
        const t = (c - a.Cm) / (b.Cm - a.Cm), out = {};
        for (const k in a) out[k] = a[k] + t * (b[k] - a[k]);
        return out;
      }
    }
  }
  const sCR = document.getElementById("cr-slider"), vCR = document.getElementById("cr-val"), rOut = document.getElementById("cr-readout");
  const rLine = document.getElementById("cr-line"), rKnob = document.getElementById("cr-knob");
  function setRuler(c) {
    c = Math.max(2.20, Math.min(7.00, Math.round(c * 50) / 50));
    sCR.value = c.toFixed(2);
    const y = 1465.4 - (c - 2.00) * 242.37, y2 = 1473.4 - (c - 2.00) * 242.72;
    rLine.setAttribute("y1", y.toFixed(1)); rLine.setAttribute("y2", y2.toFixed(1));
    rKnob.setAttribute("cy", y.toFixed(1));
    vCR.textContent = c.toFixed(2).replace(".", ",") + " m";
    const r = interpRow(c), f = (v, d=2) => v.toFixed(d).replace(".", ",");
    rOut.innerHTML = `<b>Δ</b>: ${f(r.Despl,1)} Tm &nbsp;|&nbsp; <b>∇</b>: ${f(r.Vol,1)} m³ &nbsp;|&nbsp; <b>Tc</b>: ${f(r.Tc,2)} Tm/cm &nbsp;|&nbsp; <b>Mu</b>: ${f(r.Mu,1)} Tm·m/cm &nbsp;|&nbsp; <b>KC</b>: ${f(r.KC,2)} m &nbsp;|&nbsp; <b>KMT</b>: ${f(r.KMT,2)} m &nbsp;|&nbsp; <b>KML</b>: ${f(r.KML,1)} m &nbsp;|&nbsp; <b>⊗C</b>: ${f(r.XC,2)} m &nbsp;|&nbsp; <b>⊗F</b>: ${f(r.XF,2)} m`;
    pintaCurvas();
  }
  __NOTAS__
  // Buscador de curvas: cada una con su color fijo, el mismo que en el simulador
  const COLOR = {"D": "#0F766E", "V": "#65A30D", "Tc": "#0369A1", "SF": "#0891B2", "Mu": "#6D28D9", "KC": "#B45309", "KM": "#DB2777", "CML": "#9F1239", "⊗C": "#DC2626", "⊗F": "#2563EB", "Sm": "#713F12", "Kb": "#475569", "Kp": "#C026D3", "Ks": "#059669", "Km": "#EA580C", "Corr": "#92400E"};
  const BUSCA = {D:"toneladas peso", V:"nabla", Tc:"inmersion", SF:"superficie", Mu:"", KC:"kb vertical", KM:"kmt", CML:"kml", "⊗C":"xc lcb longitudinal", "⊗F":"xf lcf longitudinal", Sm:"cuaderna", Kb:"cb afinamiento", Kp:"cp afinamiento", Ks:"cwp superficial afinamiento", Km:"cm afinamiento", Corr:"asiento"};
  const curvas = [...document.querySelectorAll(".ch-c")].map(el => {
    const t = el.dataset.t, k = t.split(" ")[0];
    el.style.setProperty("--c", COLOR[k]);
    return { el, k, nombre: t.split(" — ")[1], p: el.getAttribute("points").split(" ").map(q => q.split(",").map(Number)) };
  });
  const encendidas = new Set(["D"]), claves = Object.keys(COLOR), nom = k => curvas.find(c => c.k === k).nombre;
  const llano = x => x.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(), qB = document.getElementById("cb-q");
  function valorCurva(k) {
    const c = parseFloat(sCR.value), r = interpRow(c), f = (v, d) => v.toFixed(d).replace(".", ","), s = v => (v < 0 ? "−" : "+") + f(Math.abs(v), 2) + " m";
    const km = r.Sm / (17.3 * c);
    return { D: () => f(r.Despl, 1) + " Tm", V: () => f(r.Vol, 1) + " m³", Tc: () => f(r.Tc, 2) + " Tm/cm", SF: () => f(r.SF, 1) + " m²", Mu: () => f(r.Mu, 1) + " Tm·m/cm", KC: () => f(r.KC, 2) + " m", KM: () => f(r.KMT, 2) + " m", CML: () => f(r.KML - r.KC, 1) + " m", "⊗C": () => s(r.XC), "⊗F": () => s(r.XF), Sm: () => f(r.Sm, 1) + " m²", Kb: () => f(r.Cb, 3), Kp: () => f(r.Cb / km, 3), Ks: () => f(r.SF / (110 * 17.3), 3), Km: () => f(km, 3), Corr: () => f(Math.abs(r.Tc * r.XF / 110), 3) + " Tm por cm" }[k]();
  }
  function halladas() {
    const q = llano(qB.value).trim();
    if (!q) return claves;
    const p = k => llano(k) === q ? 0 : llano(k).startsWith(q) ? 1 : llano(nom(k) + " " + BUSCA[k]).includes(q) ? 2 : 9;
    return claves.filter(k => p(k) < 9).sort((a, b) => p(a) - p(b));
  }
  // La etiqueta explica la última curva encendida, junto a su punto o debajo de la lámina en el móvil
  let ultima = "D";
  function etiqueta() {
    const e = document.getElementById("cb-et"), n = [...encendidas].indexOf(ultima);
    e.hidden = n < 0;
    if (n < 0) return;
    const r = interpRow(parseFloat(sCR.value)), k = { "⊗C": "XC", "⊗F": "XF" }[ultima] || ultima;
    e.innerHTML = etiquetaCurva(k, ultima, valorCurva(ultima), COLOR[ultima], r.XC, r.XF);
    e.style.borderColor = COLOR[ultima];
    e.style.left = e.style.top = "";
    const p = document.querySelector(`#cb-p [data-k="${ultima}"]`), m = e.parentElement.getBoundingClientRect();
    if (innerWidth <= 700 || !p) return;
    const q = p.getBoundingClientRect(), x = q.x + q.width / 2 - m.x, y = q.y + q.height / 2 - m.y, w = e.offsetWidth;
    e.style.left = Math.max(8, Math.min(m.width - w - 8, x > m.width / 2 ? x - w - 40 : x + 40)) + "px";
    e.style.top = Math.max(8, Math.min(m.height - e.offsetHeight - 8, y + 26)) + "px";
  }
  function pintaCurvas() {
    curvas.forEach(c => c.el.classList.toggle("on", encendidas.has(c.k)));
    const L = halladas();
    document.getElementById("cb-k").innerHTML = (L.length ? L.map(k => `<button class="cb" data-k="${k}" aria-pressed="${encendidas.has(k)}" title="${nom(k)}" style="--c:${COLOR[k]}">${k}</button>`).join("") : "<span>Ninguna curva se llama así.</span>") + (encendidas.size > 1 ? '<button class="cb" data-k="" style="--c:#334155">Apagar todas</button>' : "");
    document.getElementById("cb-r").innerHTML = [...encendidas].map(k => `<span style="color:${COLOR[k]}"><b>${k} ${valorCurva(k)}</b> · ${nom(k)}</span>`).join("");
    const y0 = parseFloat(rLine.getAttribute("y1")), y1 = parseFloat(rLine.getAttribute("y2"));
    document.getElementById("cb-p").innerHTML = curvas.filter(c => encendidas.has(c.k)).map(c => {
      for (let i = 1; i < c.p.length; i++) {
        const h = q => q[1] - (y0 + (y1 - y0) * (q[0] - 160) / 2605), a = h(c.p[i - 1]), b = h(c.p[i]);
        if (a * b <= 0 && a !== b) { const t = a / (a - b), m = j => c.p[i - 1][j] + t * (c.p[i][j] - c.p[i - 1][j]); return `<circle data-k="${c.k}" cx="${m(0).toFixed(1)}" cy="${m(1).toFixed(1)}" r="13" fill="${COLOR[c.k]}" stroke="#FFF" stroke-width="4"/>`; }
      }
      return "";
    }).join("");
    etiqueta();
    if (window.ajustaMarco) window.ajustaMarco();
  }
  document.getElementById("cb-et").addEventListener("click", e => { if (e.target.closest(".et-x")) { ultima = null; pintaCurvas(); } });
  addEventListener("resize", () => etiqueta());
  function enciende(k) {
    if (encendidas.has(k)) { encendidas.delete(k); if (ultima === k) ultima = null; } else { encendidas.add(k); ultima = k; }
    pintaCurvas();
  }
  document.getElementById("cb-k").addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (!b) return; if (b.dataset.k) enciende(b.dataset.k); else { encendidas.clear(); ultima = null; pintaCurvas(); } });
  qB.addEventListener("input", pintaCurvas);
  qB.addEventListener("keydown", e => { const k = halladas()[0]; if (e.key === "Enter" && qB.value.trim() && k && !encendidas.has(k)) enciende(k); });

  setRuler(5.80);
  sCR.addEventListener("input", () => setRuler(parseFloat(sCR.value)));

  // Tooltip de cristal junto al puntero
  const tip = document.getElementById("ch-tip");
  // La curva más cercana al puntero, a menos de 14 px de pantalla
  function cerca(e) {
    const m = document.getElementById("ch-vp").getScreenCTM();
    let min = 14, g = null;
    for (const c of curvas) {
      const p = c.p.map(q => [q[0] * m.a + m.e, q[1] * m.d + m.f]);
      for (let i = 1; i < p.length; i++) {
        const dx = p[i][0] - p[i - 1][0], dy = p[i][1] - p[i - 1][1];
        const t = Math.max(0, Math.min(1, ((e.clientX - p[i - 1][0]) * dx + (e.clientY - p[i - 1][1]) * dy) / (dx * dx + dy * dy || 1)));
        const d = Math.hypot(e.clientX - p[i - 1][0] - t * dx, e.clientY - p[i - 1][1] - t * dy);
        if (d < min) { min = d; g = c; }
      }
    }
    return g;
  }
  // Zoom con rueda del ratón + arrastre panorámico + arrastre del ruler
  const svg = document.getElementById("ch-svg"), vp = document.getElementById("ch-vp"), zLbl = document.getElementById("cz-lbl");
  let sc = 1, tx = 0, ty = 0, dragPan = false, dragRuler = false, sx = 0, sy = 0;
  function updVP() {
    vp.setAttribute("transform", `translate(${tx.toFixed(1)},${ty.toFixed(1)}) scale(${sc.toFixed(3)})`);
    zLbl.textContent = Math.round(sc * 100) + "%";
    etiqueta();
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
  let pulsado = [0, 0];
  svg.addEventListener("pointerdown", e => { pulsado = [e.clientX, e.clientY]; });
  svg.addEventListener("click", e => {
    if (e.target === rKnob || Math.hypot(e.clientX - pulsado[0], e.clientY - pulsado[1]) > 5) return;
    const c = cerca(e);
    if (c) enciende(c.k);
  });
  svg.addEventListener("pointermove", e => {
    const c = e.pointerType === "touch" || dragPan || dragRuler ? null : cerca(e);
    curvas.forEach(q => q.el.classList.toggle("cerca", !!c && q.k === c.k));
    if (!dragPan) svg.style.cursor = c ? "pointer" : "grab";
    tip.style.display = c ? "block" : "none";
    if (!c) return;
    tip.innerHTML = `<div style="font-weight:800;color:${COLOR[c.k]};margin-bottom:2px;">${c.el.dataset.t}</div><div style="color:#334155;">${c.el.dataset.d}</div>`;
    tip.style.left = Math.min(window.innerWidth - 285, Math.max(10, e.clientX + 16)) + "px";
    tip.style.top = Math.max(10, e.clientY - 64) + "px";
  });
  svg.addEventListener("pointerleave", () => { tip.style.display = "none"; curvas.forEach(q => q.el.classList.remove("cerca")); });
  svg.addEventListener("mousedown", e => { dragPan = true; sx = e.clientX; sy = e.clientY; svg.style.cursor = "grabbing"; });
  window.addEventListener("mouseup", () => { dragPan = false; dragRuler = false; svg.style.cursor = "grab"; });
  window.addEventListener("mousemove", e => {
    if (dragRuler) {
      const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      const pSvg = pt.matrixTransform(vp.getScreenCTM().inverse());
      setRuler(2.00 + (1465.4 - pSvg.y) / 242.37);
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
    components.html(html.replace("__B64__", b64).replace("__DATA__", rows_json).replace("__NOTAS__", notas) + AJUSTE, height=780)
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
    cm_in = col1.number_input("Calado medio Cm (m):", min_value=2.20, max_value=7.00, value=5.80, step=0.05, format="%.2f", key="in_cm_curva")

    dens = 1.025
    asiento_m = 0.0
    if meta["extra"] == "densidad":
        dens = col2.number_input("Densidad del agua γ (Tm/m³):", min_value=0.990, max_value=1.040, value=1.025, step=0.001, format="%.3f", key="in_dens_curva")
    elif meta["extra"] == "asiento":
        asiento_m = col2.number_input("Asiento A = Cpp − Cpr (m) [+ Popa / − Proa]:", min_value=-3.00, max_value=3.00, value=0.60, step=0.05, format="%.2f", key="in_asiento_curva")

    # Interpolación lineal precisa sobre la tabla oficial echo_ch.csv
    def val(col_name):
        return float(np.interp(cm_in, df["Cm"], df[col_name]))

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
