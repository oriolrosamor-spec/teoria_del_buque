import streamlit.components.v1 as components

HTML_FIG19 = """<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:12px;">
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:8px;">
  <div style="background:#FFF;border:1px solid #CBD5E1;border-radius:8px;padding:6px 10px;">
    <div style="font-size:10.5px;font-weight:800;color:#0369A1;">1. CALADO POPA (Cpp)</div>
    <input id="r9-pp" type="range" min="3.00" max="8.50" step="0.05" value="6.60" style="width:100%;accent-color:#0284C7;cursor:pointer;">
    <div id="v9-pp" style="font-size:11.5px;font-weight:800;color:#0F172A;text-align:right;">6,60 m</div>
  </div>
  <div style="background:#FFF;border:1px solid #CBD5E1;border-radius:8px;padding:6px 10px;">
    <div style="font-size:10.5px;font-weight:800;color:#B45309;">2. CENTRO / INMERSIÓN (Cpm)</div>
    <input id="r9-pm" type="range" min="3.00" max="8.50" step="0.05" value="5.80" style="width:100%;accent-color:#D97706;cursor:pointer;">
    <div id="v9-pm" style="font-size:11.5px;font-weight:800;color:#0F172A;text-align:right;">5,80 m</div>
  </div>
  <div style="background:#FFF;border:1px solid #CBD5E1;border-radius:8px;padding:6px 10px;">
    <div style="font-size:10.5px;font-weight:800;color:#0369A1;">3. CALADO PROA (Cpr)</div>
    <input id="r9-pr" type="range" min="3.00" max="8.50" step="0.05" value="5.00" style="width:100%;accent-color:#0284C7;cursor:pointer;">
    <div id="v9-pr" style="font-size:11.5px;font-weight:800;color:#0F172A;text-align:right;">5,00 m</div>
  </div>
</div>
<div id="d9-info" style="background:#E0F2FE;border:1px solid #0284C7;border-radius:6px;padding:6px 12px;margin-bottom:8px;font-size:11.5px;font-weight:700;color:#0369A1;text-align:center;"></div>
<svg id="svg9" viewBox="0 0 820 300" width="100%" height="295" xmlns="http://w3.org" style="user-select:none;">
  <defs>
    <marker id="u9" viewBox="0 0 10 10" refX="5" refY="2" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 1 10 L 5 0 L 9 10 z" fill="#0F172A"/></marker>
    <marker id="d9" viewBox="0 0 10 10" refX="5" refY="8" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M 1 0 L 5 10 L 9 0 z" fill="#0F172A"/></marker>
  </defs>
  <line x1="130" y1="26" x2="130" y2="245" stroke="#64748B" stroke-width="1.1" stroke-dasharray="4,3"/><text x="130" y="19" font-size="11.5" font-weight="800" fill="#0F172A" text-anchor="middle">Ppp</text>
  <line x1="410" y1="26" x2="410" y2="245" stroke="#64748B" stroke-width="1.1" stroke-dasharray="4,3"/><text x="410" y="19" font-size="11.5" font-weight="800" fill="#0F172A" text-anchor="middle">Pm</text>
  <line x1="690" y1="26" x2="690" y2="245" stroke="#64748B" stroke-width="1.1" stroke-dasharray="4,3"/><text x="690" y="19" font-size="11.5" font-weight="800" fill="#0F172A" text-anchor="middle">Ppr</text>
  <polygon points="104,172 128,174 128,212 104,212" fill="#E2E8F0" stroke="#0F172A" stroke-width="1.4"/>
  <path d="M 82,68 L 722,68 L 690,188 Q 682,212 655,212 L 165,212 Q 154,188 142,175 L 108,172 Q 88,148 82,68 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="1.8"/>
  <line x1="65" y1="212" x2="755" y2="212" stroke="#0F172A" stroke-width="1.9"/><text x="235" y="226" font-size="10.5" font-weight="700" fill="#0F172A">Línea base (0,00 m)</text>
  <polygon id="w9-poly" fill="#0284C7" fill-opacity="0.16"/>
  <line id="w9-hor" x1="65" x2="755" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="5,3"/>
  <line id="w9-line" x1="65" x2="755" stroke="#0284C7" stroke-width="2.5"/>
  <path id="w9-arc" fill="none" stroke="#DC2626" stroke-width="1.8"/>
  <text id="w9-ang" font-size="11" font-weight="800" fill="#DC2626"></text>
  <line id="c9-pp" x1="130" x2="130" y2="210" stroke="#0284C7" stroke-width="1.7" marker-start="url(#u9)" marker-end="url(#d9)"/><text id="t9-pp" x="122" font-size="11" font-weight="800" fill="#0369A1" text-anchor="end">Cpp</text>
  <line id="c9-pm" x1="410" x2="410" y2="210" stroke="#0284C7" stroke-width="1.6" marker-start="url(#u9)" marker-end="url(#d9)"/><text id="t9-pm" x="418" font-size="11" font-weight="800" fill="#0369A1">Cpm</text>
  <line id="c9-fb" x1="410" x2="410" y1="70" stroke="#D97706" stroke-width="1.8" marker-start="url(#u9)" marker-end="url(#d9)"/><text id="t9-fb" x="418" font-size="10.5" font-weight="700" fill="#B45309">Francobordo</text>
  <line id="c9-pr" x1="690" x2="690" y2="210" stroke="#0284C7" stroke-width="1.7" marker-start="url(#u9)" marker-end="url(#d9)"/><text id="t9-pr" x="698" font-size="11" font-weight="800" fill="#0369A1">Cpr</text>
  <line id="a9-proj" x1="130" x2="735" stroke="#DC2626" stroke-width="1" stroke-dasharray="3,2"/><line id="a9-bar" x1="92" x2="92" stroke="#DC2626" stroke-width="1.8"/><text id="a9-txt" x="735" font-size="11.5" font-weight="800" fill="#DC2626">A</text>
  <circle id="h9-pp" cx="130" r="6.5" fill="#0284C7" stroke="#FFF" stroke-width="2" style="cursor:ns-resize;"/>
  <circle id="h9-pm" cx="410" r="6.5" fill="#D97706" stroke="#FFF" stroke-width="2" style="cursor:ns-resize;"/>
  <circle id="h9-pr" cx="690" r="6.5" fill="#0284C7" stroke="#FFF" stroke-width="2" style="cursor:ns-resize;"/>
  <text x="410" y="282" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.9 Calados, asiento (A = Cpp − Cpr), ángulo de asiento y francobordo</text>
</svg>
<script>
const sPP = document.getElementById("r9-pp"), sPM = document.getElementById("r9-pm"), sPR = document.getElementById("r9-pr");
const vPP = document.getElementById("v9-pp"), vPM = document.getElementById("v9-pm"), vPR = document.getElementById("v9-pr"), d9 = document.getElementById("d9-info");
let cpp = 6.60, cpr = 5.00;
const clamp = v => Math.max(3.00, Math.min(8.50, Math.round(v * 20) / 20));
function draw9() {
  const cpm = (cpp + cpr) / 2, A = cpp - cpr, fb = Math.max(0, 9.00 - cpm);
  const angDeg = Math.atan(A / 110) * 180 / Math.PI;
  sPP.value = cpp.toFixed(2); sPM.value = cpm.toFixed(2); sPR.value = cpr.toFixed(2);
  vPP.textContent = cpp.toFixed(2).replace(".", ",") + " m";
  vPM.textContent = cpm.toFixed(2).replace(".", ",") + " m";
  vPR.textContent = cpr.toFixed(2).replace(".", ",") + " m";
  const estado = Math.abs(A) < 0.01 ? "A = 0 (Aguas iguales)" : (A > 0 ? `A = +${A.toFixed(2).replace(".",",")} m (Asiento positivo / apopante)` : `A = ${A.toFixed(2).replace(".",",")} m (Asiento negativo / aproante)`);
  d9.innerHTML = `Cpm = <b>${cpm.toFixed(2).replace(".",",")} m</b> &nbsp;|&nbsp; Francobordo = <b>${fb.toFixed(2).replace(".",",")} m</b> &nbsp;|&nbsp; <b>${estado}</b> &nbsp;|&nbsp; Ángulo θ = <b>${angDeg.toFixed(2).replace(".",",")}°</b>`;
  const yPP = 212 - cpp * 16, yPR = 212 - cpr * 16, yPM = (yPP + yPR) / 2, slope = (yPR - yPP) / 560;
  const yL = yPP - slope * 65, yR = yPR + slope * 65;
  document.getElementById("w9-line").setAttribute("y1", yL); document.getElementById("w9-line").setAttribute("y2", yR);
  document.getElementById("w9-poly").setAttribute("points", `65,${yL} 755,${yR} 755,228 65,228`);
  document.getElementById("w9-hor").setAttribute("y1", yPM); document.getElementById("w9-hor").setAttribute("y2", yPM);
  document.getElementById("c9-pp").setAttribute("y1", yPP + 2); document.getElementById("t9-pp").setAttribute("y", (yPP + 212)/2 + 4);
  document.getElementById("c9-pm").setAttribute("y1", yPM + 2); document.getElementById("t9-pm").setAttribute("y", (yPM + 212)/2 + 4);
  document.getElementById("c9-fb").setAttribute("y2", yPM - 2); document.getElementById("t9-fb").setAttribute("y", (68 + yPM)/2 + 4);
  document.getElementById("c9-pr").setAttribute("y1", yPR + 2); document.getElementById("t9-pr").setAttribute("y", (yPR + 212)/2 + 4);
  document.getElementById("h9-pp").setAttribute("cy", yPP); document.getElementById("h9-pm").setAttribute("cy", yPM); document.getElementById("h9-pr").setAttribute("cy", yPR);
  const arc = document.getElementById("w9-arc"), angTxt = document.getElementById("w9-ang");
  if (Math.abs(A) >= 0.05) {
    const r = 75, yEnd = yPM + slope * r, sweep = A > 0 ? 1 : 0;
    arc.setAttribute("d", `M ${410+r},${yPM} A ${r},${r} 0 0,${sweep} ${410+r},${yEnd}`);
    angTxt.setAttribute("x", 410 + r + 6); angTxt.setAttribute("y", (yPM + yEnd)/2 + 4); angTxt.textContent = `θ = ${angDeg.toFixed(2).replace(".",",")}°`;
  } else { arc.setAttribute("d", ""); angTxt.textContent = ""; }
  const proj = document.getElementById("a9-proj"), bar = document.getElementById("a9-bar"), at = document.getElementById("a9-txt");
  if (A >= 0.05) {
    proj.setAttribute("x1", 86); proj.setAttribute("x2", 690); proj.setAttribute("y1", yPR); proj.setAttribute("y2", yPR);
    bar.setAttribute("x1", 92); bar.setAttribute("x2", 92); bar.setAttribute("y1", yPP); bar.setAttribute("y2", yPR);
    at.setAttribute("x", 84); at.setAttribute("text-anchor", "end"); at.setAttribute("y", (yPP + yPR)/2 + 4); at.textContent = "+A";
  } else if (A <= -0.05) {
    proj.setAttribute("x1", 130); proj.setAttribute("x2", 734); proj.setAttribute("y1", yPP); proj.setAttribute("y2", yPP);
    bar.setAttribute("x1", 728); bar.setAttribute("x2", 728); bar.setAttribute("y1", yPP); bar.setAttribute("y2", yPR);
    at.setAttribute("x", 736); at.setAttribute("text-anchor", "start"); at.setAttribute("y", (yPP + yPR)/2 + 4); at.textContent = "−A";
  } else { proj.setAttribute("x1", 0); proj.setAttribute("x2", 0); bar.setAttribute("y1", yPP); bar.setAttribute("y2", yPP); at.textContent = ""; }
}
sPP.addEventListener("input", () => { cpp = parseFloat(sPP.value); draw9(); });
sPR.addEventListener("input", () => { cpr = parseFloat(sPR.value); draw9(); });
sPM.addEventListener("input", () => { const t = parseFloat(sPM.value), h = (cpp - cpr) / 2; cpp = clamp(t + h); cpr = clamp(t - h); draw9(); });
const svg9 = document.getElementById("svg9"); let activeH = null;
["h9-pp", "h9-pm", "h9-pr"].forEach(id => document.getElementById(id).addEventListener("mousedown", () => activeH = id));
window.addEventListener("mouseup", () => activeH = null);
svg9.addEventListener("mousemove", e => {
  if (!activeH) return;
  const pt = svg9.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
  const val = clamp((212 - pt.matrixTransform(svg9.getScreenCTM().inverse()).y) / 16);
  if (activeH === "h9-pp") cpp = val; else if (activeH === "h9-pr") cpr = val; else { const h = (cpp - cpr) / 2; cpp = clamp(val + h); cpr = clamp(val - h); }
  draw9();
});
draw9();
</script></div>"""

def render_fig19():
    components.html(HTML_FIG19, height=430)
