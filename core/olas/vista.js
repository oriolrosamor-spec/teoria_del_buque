(() => {
const BUQUES = /*DATOS*/null, G = 180 / Math.PI, $ = i => document.getElementById(i);
const C = { azul: "#0086C3", osc: "#00699A", ola: "#D08700", rojo: "#B42318", casco: "#22384A", gris: "#5B676D", raya: "#DCE4E8", er: "#12924B", br: "#D3281C" };
const GENTE = { capitan: `<path d="M-2,-8V0M2,-8V0" stroke="#0F172A" stroke-width="2.6"/><rect x="-4" y="-17" width="8" height="10" rx="2" fill="#0F172A"/><path d="M4,-15L7,-20L3.5,-20.5M-4,-15L-6,-10" fill="none" stroke="#0F172A" stroke-width="2.2" stroke-linecap="round"/><circle cx="0" cy="-20" r="3.3" fill="#FDBA74"/><ellipse cx="0" cy="-23.6" rx="5" ry="2" fill="#fff" stroke="#0F172A" stroke-width=".6"/><rect x="-3.8" y="-22.6" width="7.6" height="1.4" fill="#0F172A"/><circle cx="0" cy="-23.4" r=".9" fill="#FBBF24"/><rect x="2" y="-21.6" width="5" height="2.4" rx="1" fill="#1E293B"/><path d="M-2,-14H-1M-2,-11H-1" stroke="#FBBF24" stroke-width="1.2"/>`,
 marinero: `<path d="M-2,-8V0M2,-8V0" stroke="#1D4ED8" stroke-width="2.6"/><rect x="-4" y="-17" width="8" height="10" rx="2" fill="#fff"/><path d="M4,-15L8,-21M-4,-15L-6,-10" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/><circle cx="0" cy="-20" r="3.3" fill="#C68642"/><path d="M-3.4,-21.4A3.4,3.4 0 0 1 3.4,-21.4Z" fill="#fff" stroke="#0F172A" stroke-width=".7"/><path d="M-4,-14.5H4M-4,-11.5H4" stroke="#1D4ED8" stroke-width="1.3"/><rect x="-4" y="-17" width="8" height="10" rx="2" fill="none" stroke="#0F172A" stroke-width=".6"/>` };
for (const k in GENTE) { const i = new Image(); i.src = "data:image/svg+xml," + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="160" height="220" viewBox="-10 -27 20 27.5">${GENTE[k]}</svg>`); GENTE[k] = i; }

/* Siluetas de los perfiles del libro, en píxeles de la lámina: [punto medio, quilla, píxeles por metro a lo largo y en alto] */
const SILUETA = {
 "Buque Echo": { m: [1011.5, 487, 16.08, 16.9], casco: "18,264 30,320 45,355 75,378 150,405 168,415 172,440 170,470 160,484 122,487 1862,487 1880,478 1890,420 1905,360 1930,305 1956,262 1672,278 1672,318 1410,330 1000,338 638,334 638,292 585,288",
  blanco: ["138,268 138,225 578,244 586,290", "265,231 265,187 571,200 578,244", "391,192 391,150 545,150 560,158 568,175 571,200"], chim: "408,150 423,86 497,77 510,150", caja: ["710,335 710,320 928,322 928,337", "1086,336 1086,320 1366,316 1366,331", "1446,328 1446,316 1642,310 1642,321"], puente: "470,164 552,164 559,178 470,178", capitan: [555, 150], marinero: [1780, 272], palo: [620, 292, 200], balsa: [330, 189], baliza: [530, 150] },
 "Buque Sirius": { m: [1050.5, 477, 35.42, 33.2], casco: "18,228 40,282 65,328 95,360 130,380 160,392 178,415 175,450 165,468 150,472 110,466 110,477 1830,477 1870,460 1900,425 1978,250 2012,170 2006,150 1915,156 1800,177 1710,187 1690,215 1600,240 1450,255 1200,270 900,271 650,266 650,255 665,232 683,232 683,216 575,210 157,221",
  blanco: ["140,222 140,192 450,187 575,205 683,216 683,232 600,232", "260,191 260,126 493,126 450,188", "440,186 440,126 440,70 535,45 590,45 606,80 600,100 605,214"], chim: "305,126 341,44 436,34 452,66 440,72 440,126", caja: ["868,285 868,274 1683,250 1683,262"], puente: "520,58 588,58 598,80 520,84", capitan: [560, 45], marinero: [1870, 166], palo: [735, 266, 120], balsa: [225, 192], baliza: [480, 58] } };
for (const s of Object.values(SILUETA)) { const [m, q, a, b] = s.m, f = t => t.split(" ").map(p => { const [x, y] = p.split(","); return [(x - m) / a, (q - y) / b]; });
  for (const k of ["casco", "chim", "puente"]) s[k] = f(s[k]); for (const k of ["blanco", "caja"]) s[k] = s[k].map(f); for (const k of ["capitan", "marinero", "balsa", "baliza"]) s[k] = f(s[k].join())[0]; s.palo = [...f(s.palo[0] + "," + s.palo[1])[0], (s.palo[1] - s.palo[2]) / b]; }

const num = (v, d = 1) => { let t = Math.abs(v).toFixed(d); if (+t && v < 0) t = "−" + t; return t.replace(".", ",").replace(/\B(?=(\d{3})+(?!\d))/g, "."); };
const p = { buque: "Buque Sirius", cm: 3.6, gm: 0.6, f: 0.78, L: 90, H: 2.5, a: 90, vb: 0, l1: 0.5 };
const MANDOS = [["L", "Longitud de la ola, L", 20, 400, 1, v => num(v, 0) + " m"], ["H", "Altura de la ola, H", 0, 15, 0.1, v => num(v) + " m"],
 ["a", "Ángulo de las olas, α", 0, 180, 5, v => `${v}° · ${v < 20 ? "de proa" : v < 75 ? "por la amura" : v <= 105 ? "de través" : v <= 160 ? "por la aleta" : "de popa"}`], ["vb", "Velocidad del buque", 0, 18, 0.5, v => num(v) + " nudos"],
 ["gm", "Altura metacéntrica, GM", 0.15, 3, 0.05, v => num(v, 2) + " m"], ["cm", "Calado medio", 1, 7, 0.1, v => num(v) + " m"],
 ["f", "Factor f del período", 0.7, 0.9, 0.01, v => num(v, 2)], ["l1", "Amortiguamiento, λ₁", 0, 1.5, 0.05, v => v ? num(v, 2) : "sin resistencia"]];
const PARTIDA = { "Buque Sirius": { cm: 3.6, gm: 0.6 }, "Buque Echo": { cm: 5.4, gm: 1.1 } };
let o, d, rol, cab, fase, reg, reloj, marcha = !matchMedia("(prefers-reduced-motion: reduce)").matches, ritmo = 2, volcado = false, quieto = "", caso = "", agua = {}, dtAgua = 0, zafa = null;

const tabla = (b, k, c) => { const x = b.cm, y = b[k]; let i = 1; while (i < x.length - 1 && x[i] < c) i++; return y[i - 1] + (y[i] - y[i - 1]) * (c - x[i - 1]) / (x[i] - x[i - 1]); };
function calcula() {
  const b = BUQUES[p.buque], a = p.a / G; o = Olas.ola(p.L, p.H, p.vb * Olas.NUDO, a);
  const Td = Olas.balance(b.manga, p.gm, p.f), Tp = Td / 2, Te = Math.abs(o.Te), sen = Math.sin(a), cos = Math.abs(Math.cos(a)) < 1e-9 ? 0 : Math.cos(a);
  const libro = o.pend * Math.abs(cos) * Olas.relacion(Tp, Te, p.l1), red = Olas.eslora(b.epp, p.L, cos);
  d = { b, Td, Tp, Te, sen, cos, red, TH: Olas.vertical(tabla(b, "D", p.cm), tabla(b, "SF", p.cm)), rol: o.pend * sen * Olas.relacion(Td, Te, p.l1), cab: libro * Math.abs(red), cabLibro: libro };
}
function cero() { rol = [0, 0]; cab = [0, 0]; fase = 0; reloj = 0; reg = []; volcado = false; quieto = ""; agua = {}; zafa = null; }

function avanza(dt) {
  for (let q = dt; q > 1e-9; q -= 0.02) { const h = Math.min(q, 0.02);
    rol = Olas.paso(rol, d.Td, p.l1, -o.pend * d.sen, fase, o.we, h); cab = Olas.paso(cab, d.Tp, p.l1, o.pend * d.cos * d.red, fase, o.we, h);
    fase += o.we * h; reloj += h;
    if (!reg.length || reloj - reg[reg.length - 1][0] > 0.15) { reg.push([reloj, rol[0] * G, -o.pend * d.sen * Math.sin(fase) * G]); while (reg[0][0] < reloj - 120) reg.shift(); }
    if (Math.abs(rol[0]) * G > 50 || Math.abs(cab[0]) * G > 35) { volcado = Math.abs(rol[0]) * G > 50 ? "vuelco" : "ojo"; marcha = false; zafa = { t: 0, dt: 0, cos: {}, pro: {} }; botones(); estado(); return; }
  }
}

/* ---------- Lienzos ---------- */
function lienzo(id, razon, min = 0) {
  const c = $(id), w = c.clientWidth, h = Math.max(min, Math.round(w * razon)), r = Math.min(3, devicePixelRatio || 1);
  if (c.width !== Math.round(w * r) || c.height !== Math.round(h * r)) { c.width = Math.round(w * r); c.height = Math.round(h * r); c.style.height = h + "px"; }
  const x = c.getContext("2d"); x.setTransform(r, 0, 0, r, 0, 0); x.clearRect(0, 0, w, h); x.font = "12px -apple-system,Roboto,sans-serif"; return [x, w, h];
}
const traza = (x, pts, cierra = true) => { x.beginPath(); pts.forEach((q, i) => i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1])); if (cierra) x.closePath(); };
/** Mar en un corte: proy es el coseno (de costado) o el seno (desde proa) y s el sentido en pantalla. */
function mar(x, w, h, e, y0, proy, s, delante) {
  const sup = [], paso = 5; for (let i = -paso; i <= w + paso; i += paso) sup.push([i, y0 - e * Olas.perfil(o, (i - w / 2) / e * s * proy / o.R + fase)]);
  if (delante) { traza(x, [...sup, [w + 9, h], [-9, h]]); x.fillStyle = "rgba(0,120,178,.34)"; x.fill(); traza(x, sup, false); x.strokeStyle = C.azul; x.lineWidth = 2.5; x.stroke(); return; }
  const cielo = x.createLinearGradient(0, 0, 0, y0); cielo.addColorStop(0, "#DDEDF5"); cielo.addColorStop(1, "#F8FBFC"); x.fillStyle = cielo; x.fillRect(0, 0, w, h);
  traza(x, [...sup, [w + 9, h], [-9, h]]); const f = x.createLinearGradient(0, y0 - 20, 0, h); f.addColorStop(0, "#9ED3EA"); f.addColorStop(1, "#3E94BC"); x.fillStyle = f; x.fill();
  // Horizontales hidrodinámicas: la ola se apaga con la profundidad (1.16)
  x.lineWidth = 1; x.strokeStyle = "rgba(255,255,255,.55)";
  for (const k of [0.16, 0.36, 0.62]) { const hondo = (h - y0) / e * k * 1.35, l = []; for (let i = -9; i <= w + 9; i += 9) l.push([i, y0 - e * Olas.perfil(o, (i - w / 2) / e * s * proy / o.R + fase, hondo)]); traza(x, l, false); x.stroke(); }
  // Órbitas de las partículas de la superficie, a los dos lados del buque
  const u = o.R / Math.max(Math.abs(proy), 1e-6);
  for (const i of [0.09, 0.91]) { const cx = (i - 0.5) * w / e, ang = cx * s * Math.sign(proy || 1) / u + fase, r = o.r * e, px = i * w, py = y0 - o.sube * e; if (r < 4) continue;
    x.strokeStyle = "rgba(255,255,255,.9)"; x.beginPath(); x.arc(px, py, r, 0, 7); x.stroke();
    x.fillStyle = C.rojo; x.beginPath(); x.arc(px + s * Math.sign(proy || 1) * Math.abs(proy) * r * Math.sin(ang), py + r * Math.cos(ang), 4, 0, 7); x.fill(); }
}
const persona = (x, quien, px, py, alto, g = 0) => { x.save(); x.translate(px, py); x.rotate(g); if (GENTE[quien].complete) x.drawImage(GENTE[quien], -alto * 0.364, -alto, alto * 0.727, alto); x.restore(); };
function grito(x, w, px, py, t = "¡Agarraos!") { x.font = "600 13px -apple-system,Roboto,sans-serif"; const n = x.measureText(t).width + 16, i = Math.min(w - n - 4, Math.max(4, px - n / 2)); py = Math.max(28, py); x.fillStyle = "#FFF"; x.strokeStyle = "#2C3539"; x.lineWidth = 1.2; x.beginPath(); x.roundRect(i, py - 24, n, 23, 9); x.fill(); x.stroke(); x.fillStyle = "#2C3539"; x.fillText(t, i + 8, py - 8); }
/** Altura media de la ola bajo el casco: lo que sube o baja el buque. */
const altura = () => { let s = 0; for (let i = -4; i <= 4; i++) for (const j of [-0.4, 0, 0.4]) s += Olas.perfil(o, (i / 9 * d.b.epp * d.cos + j * d.b.manga * d.sen) / o.R + fase); return s / 27; };

function costado() {
  const [x, w, h] = lienzo("v-cos", 0.47, 190), b = d.b, s = SILUETA[p.buque], e = w / (b.epp * 1.42), y0 = h * 0.63; mar(x, w, h, e, y0, d.cos, 1);
  const alto = Math.max(15, 2.6 * e), sup = i => y0 - e * Olas.perfil(o, (i - w / 2) / e * d.cos / o.R + fase), alza = altura(), sitios = {};
  for (const n of ["balsa", "baliza"]) { const i = s[n][0] * e, j = -(s[n][1] - p.cm) * e, c = Math.cos(cab[0]), q = Math.sin(cab[0]); sitios[n] = [w / 2 + i * c + j * q, y0 - alza * e - i * q + j * c]; }
  const prof = hundido(sitios, sup, e), sube = alza - prof / e; salvamento(x, w, "cos", sitios, -cab[0], prof, alto, sup, e);
  x.save(); x.translate(w / 2, y0 - sube * e); x.rotate(-cab[0]);
  const P = q => [q[0] * e, -(q[1] - p.cm) * e], pinta = (pts, c) => { traza(x, pts.map(P)); x.fillStyle = c; x.fill(); x.strokeStyle = "#1B2631"; x.lineWidth = 1; x.stroke(); };
  const [px, pz, pa] = s.palo; x.strokeStyle = "#1B2631"; x.lineWidth = Math.max(1.4, e * 0.25); traza(x, [P([px, pz]), P([px, pz + pa])], false); x.stroke(); traza(x, [P([px + pa * 0.12, pz + pa * 0.95]), P([px + pa * 0.75, pz + pa * 0.62])], false); x.stroke();
  pinta(s.chim, "#2C3539"); { x.save(); traza(x, s.chim.map(P)); x.clip(); const y = P([0, Math.max(...s.chim.map(q => q[1]))])[1]; x.fillStyle = C.azul; x.fillRect(-w, y + (P([0, s.chim[0][1]])[1] - y) * 0.3, 2 * w, (P([0, s.chim[0][1]])[1] - y) * 0.3); x.restore(); }
  s.blanco.forEach(q => pinta(q, "#F4F7F8")); s.caja.forEach(q => pinta(q, "#AAB7BD")); pinta(s.puente, "#7FB9D6"); pinta(s.casco, C.casco);
  x.save(); traza(x, s.casco.map(P)); x.clip(); x.fillStyle = "#8E2F26"; x.fillRect(-w, P([0, p.cm * 0.86])[1], 2 * w, h); x.strokeStyle = "#FFF"; x.lineWidth = 1.5; x.beginPath(); x.moveTo(-w, P([0, p.cm * 0.86])[1]); x.lineTo(w, P([0, p.cm * 0.86])[1]); x.stroke(); x.restore();
  for (const n in PUESTO) { const q = P(s[n]); if (!agua[n]) barre(n, w / 2 + q[0] * Math.cos(cab[0]) + q[1] * Math.sin(cab[0]), y0 - sube * e - q[0] * Math.sin(cab[0]) + q[1] * Math.cos(cab[0]), alto, sup); if (!agua[n]) persona(x, n, q[0], q[1] + 1, alto); }
  x.restore(); mar(x, w, h, e, y0, d.cos, 1, true); for (const n in agua) if (agua[n].cos) alAgua(x, w, h, n, alto, sup); salvamento(x, w, "cos", sitios, 0, prof, alto, sup, e, true);
  if (Math.abs(cab[0]) * G > 7 && !(agua.capitan && agua.marinero)) { const q = s[agua.marinero ? "capitan" : "marinero"]; grito(x, w, w / 2 + q[0] * e, y0 - (q[1] - p.cm) * e - alto - (agua.marinero ? 26 : 6)); }
  x.fillStyle = "#17313F"; x.fillText("Popa", 8, h - 9); x.textAlign = "right"; x.fillText("Proa", w - 8, h - 9); x.textAlign = "center"; x.font = "600 13px -apple-system,Roboto,sans-serif";
  x.fillText(quieto === "q" ? "Cresta en el centro: quebranto" : quieto === "a" ? "Seno en el centro: arrufo" : Math.abs(cab[0]) * G < 0.05 ? "" : `${num(Math.abs(cab[0]) * G)}° ${cab[0] > 0 ? "aproando arriba" : "hincando la proa"}`, w / 2, h - 9); x.textAlign = "left";
}
// Hombre al agua: con el balance fuerte resbalan hacia la banda baja, caen y se quedan flotando con su aro
const PUESTO = { marinero: { u: -0.86, z: 0, borde: 1, tope: 17, orilla: 26 }, capitan: { u: 0.75, z: 3, borde: 0.88, tope: 22, orilla: 74 } };
/** Mar de proa o de popa: si la ola les llega al cuello, los barre y salen volando en el sentido en que corre la ola. */
function barre(n, px, py, alto, sup) {
  if (!dtAgua || Math.abs(d.cos) < 0.05 || sup(px) > py - 0.76 * alto) return; const s = d.cos > 0 ? -1 : 1;
  agua[n] = { cos: 1, f: 1, s, t: 0, g: 0, x: px, y: py - alto * 0.4, x0: px, y0: py - alto * 0.7, v: 9 * alto, vy: -(n === "capitan" ? 13 : 16) * alto, grav: 22 * alto };
}
/** Zozobra: el buque se hunde y, a menos de 4 m de profundidad, la zafa hidrostática suelta la balsa y la radiobaliza, que suben a flote. */
function hundido(sitios, sup, e) {
  if (!zafa) return 0; const k = Math.min(1, zafa.t / 3.5); return k * k * (3 - 2 * k) * Math.max(...Object.values(sitios).map(([i, j]) => sup(i) - j + 2.4 * e), 0);
}
function capsula(x, a, b) { x.fillStyle = "#FFF"; x.strokeStyle = "#1B2631"; x.lineWidth = 1.1; x.beginPath(); x.roundRect(-a / 2, -b, a, b, b / 2); x.fill(); x.stroke(); if (a > b * 1.3) { x.lineWidth = 1; for (const i of [-0.18, 0.18]) { x.beginPath(); x.moveTo(i * a, -b); x.lineTo(i * a, 0); x.stroke(); } } }
function balsa(x, u) {
  x.fillStyle = "#EA580C"; x.strokeStyle = "#1B2631"; x.lineWidth = 1.2; x.beginPath(); x.moveTo(-1.35 * u, -0.5 * u); x.quadraticCurveTo(-1.05 * u, -1.75 * u, 0, -1.8 * u); x.quadraticCurveTo(1.05 * u, -1.75 * u, 1.35 * u, -0.5 * u); x.closePath(); x.fill(); x.stroke();
  x.fillStyle = "#3B1D0E"; x.beginPath(); x.moveTo(-0.42 * u, -0.5 * u); x.quadraticCurveTo(-0.4 * u, -1.35 * u, 0, -1.4 * u); x.quadraticCurveTo(0.4 * u, -1.35 * u, 0.42 * u, -0.5 * u); x.fill();
  for (const j of [-0.62, -0.24]) { x.fillStyle = "#1F2933"; x.beginPath(); x.roundRect(-1.55 * u, j * u, 3.1 * u, 0.4 * u, 0.2 * u); x.fill(); x.stroke(); } x.fillStyle = "#FFF"; for (const i of [-1.1, -0.1, 0.9]) x.fillRect(i * u, -0.5 * u, 0.22 * u, 0.14 * u);
}
function baliza(x, u, luz) {
  x.strokeStyle = "#1B2631"; x.lineWidth = 1.3; x.beginPath(); x.moveTo(0.12 * u, -0.7 * u); x.lineTo(0.2 * u, -1.5 * u); x.stroke(); x.fillStyle = "#FACC15"; x.lineWidth = 1.1; x.beginPath(); x.roundRect(-0.24 * u, -0.8 * u, 0.48 * u, 0.85 * u, 0.16 * u); x.fill(); x.stroke(); x.fillStyle = "#EA580C"; x.fillRect(-0.24 * u, -0.42 * u, 0.48 * u, 0.14 * u);
  if (luz == null) return; const c = luz % 1.4; if (c < 0.25) { x.fillStyle = "#FFF"; x.strokeStyle = "#D97706"; x.lineWidth = 1; x.beginPath(); for (let i = 0; i < 16; i++) { const g = i * Math.PI / 8, q = (i % 2 ? 0.2 : 0.62) * u; x.lineTo(Math.cos(g) * q, -0.95 * u + Math.sin(g) * q); } x.closePath(); x.fill(); x.stroke(); }
}
/** Señal de socorro en 406 MHz: ondas amarillas desde la radiobaliza hacia el espacio. */
function emite(x, i, j, luz) {
  const D = j + 12; x.lineCap = "round";
  for (let k = 0; k < 4; k++) { const f = (luz * 0.45 + k / 4) % 1; if (k && luz * 0.45 < 1 - k / 4) continue;
    for (const [c, l] of [["#92600A", 4], ["#FFD21F", 2.4]]) { x.globalAlpha = Math.min(1, f * 6, (1 - f) * 5); x.strokeStyle = c; x.lineWidth = l; x.beginPath(); x.arc(i, j, 6 + f * D, -Math.PI / 2 - 0.42, -Math.PI / 2 + 0.42); x.stroke(); } }
  x.globalAlpha = 1; x.lineCap = "butt";
}
function salvamento(x, w, v, sitios, giro, prof, alto, sup, e, delante) {
  const quien = agua.capitan || agua.marinero, lado = quien ? -quien.s : 1;
  for (const n in sitios) {
    const [i, j] = sitios[n], a = zafa && zafa[v][n], dt = zafa ? zafa.dt : 0;
    if (!a) { if (delante) { if (zafa && j + prof > sup(i) + 1.6 * e) zafa[v][n] = { f: 1, x: i, y: j + prof, t: 0 }; continue; }
      x.save(); x.translate(i, j + prof); x.rotate(giro); n === "balsa" ? capsula(x, alto * (v === "pro" ? 0.42 : 0.85), alto * 0.4) : baliza(x, Math.max(6, alto * 0.3)); x.restore(); continue; }
    if (!delante) continue;
    const meta = w * (0.5 + lado * (n === "balsa" ? 0.27 : 0.08)); a.t += dt; a.x += (meta - a.x) * Math.min(1, 1.1 * dt);
    if (a.f === 1) { a.y -= 3 * alto * dt; if (a.y < sup(a.x)) { a.f = 2; a.t = 0; } } if (a.f === 2) a.y = sup(a.x) + Math.sin(a.t * 2.4) * alto * 0.05;
    x.save(); x.translate(a.x, a.y + alto * 0.12); x.rotate(a.f === 2 ? Math.sin(a.t * 1.7) * 0.07 : 0);
    const u = Math.max(7, alto * 0.36); if (n === "baliza") baliza(x, u, a.f === 2 ? a.t : null);
    else if (a.f === 1 || a.t < 0.5) capsula(x, alto * 0.85, alto * 0.4);
    else { const k = Math.min(1, (a.t - 0.5) / 0.7), g = k < 1 ? k * (1 + 0.5 * Math.sin(k * Math.PI)) : 1; x.scale(0.3 + 0.7 * g, Math.max(0.15, g)); balsa(x, Math.max(9, alto * 0.48)); } x.restore();
    if (a.f === 2 && a.t < 0.9) salpica(x, a.x, sup(a.x), alto, a.t, sup);
    if (a.f === 2 && n === "baliza") emite(x, a.x, a.y - u * 1.4, a.t);
    if (a.f === 2 && a.t > 1.2) { x.textAlign = "left"; if (n === "baliza") grito(x, w, a.x - lado * (u + 44), a.y - u, "406 MHz"); else if (a.t < 6) grito(x, w, a.x, a.y - alto, "¡La balsa!"); }
  }
}
function salpica(x, px0, py0, alto, u, sup) {
  x.fillStyle = "#FFF"; x.strokeStyle = C.azul; x.lineWidth = 1;
  for (let i = -4; i <= 4; i++) { const px = px0 + i * alto * 0.5 * u, py = py0 - (alto * (2.6 - Math.abs(i) * 0.35) * u - alto * 3 * u * u); if (py < sup(px)) { x.beginPath(); x.arc(px, py, Math.max(1.5, alto * 0.08), 0, 7); x.fill(); x.stroke(); } }
}
function aBordo(x, n, m, y, alto, cx, cy) {
  const q = PUESTO[n]; let a = agua[n]; if (!a && dtAgua && Math.abs(rol[0]) * G > q.tope) a = agua[n] = { f: 0, u: q.u * m, v: 0.4 * m, s: rol[0] > 0 ? -1 : 1, t: 0, g: 0 };
  if (!a) return persona(x, n, q.u * m, y, alto); if (a.f || a.cos) return;
  a.v += 3 * m * dtAgua; a.u += a.s * a.v * dtAgua; persona(x, n, a.u, y, alto, -a.s * 0.35);
  if (a.s * a.u > q.borde * m) { const c = Math.cos(rol[0]), s = -Math.sin(rol[0]); Object.assign(a, { f: 1, x: cx + a.u * c - y * s, y: cy + a.u * s + y * c, v: 0.9 * m, vy: -1.2 * m, grav: 30 * m / (d.b.manga / 2) }); }
}
function alAgua(x, w, h, n, alto, sup) {
  const a = agua[n]; if (!a.f) return; const orilla = PUESTO[n].orilla;
  if (a.f === 1) { a.t += dtAgua; if (a.cos && a.t < 0.9) salpica(x, a.x0, a.y0, alto * 1.6, a.t, () => h); a.vy += a.grav * dtAgua; a.y += a.vy * dtAgua; a.x = Math.min(w - 14, Math.max(14, a.x + a.s * a.v * dtAgua)); a.g += a.s * 7 * dtAgua;
    x.save(); x.translate(a.x, a.y - alto / 2); x.rotate(a.g); persona(x, n, 0, alto / 2, alto); x.restore(); if (a.y - alto * 0.3 > sup(a.x) && a.vy > 0) { a.f = 2; a.t = 0; } return; }
  a.t += dtAgua; const meta = a.s < 0 ? orilla : w - orilla; a.x += (meta - a.x) * Math.min(1, 0.9 * dtAgua); const y = sup(a.x), g = Math.sin(a.t * 3) * 0.12;
  x.save(); x.beginPath(); x.rect(0, 0, w, y + 3); x.clip(); persona(x, n, a.x, y + alto * 0.42, alto, g); x.restore();
  const rx = alto * 0.42, ry = alto * 0.13; x.lineWidth = Math.max(4, alto * 0.13); x.strokeStyle = "#FFF"; x.beginPath(); x.ellipse(a.x, y + 2, rx, ry, g, 0, 7); x.stroke(); x.strokeStyle = "#EA580C"; for (let i = 0; i < 4; i++) { x.beginPath(); x.ellipse(a.x, y + 2, rx, ry, g, i * Math.PI / 2 + 0.35, i * Math.PI / 2 + 1.2); x.stroke(); }
  if (a.t < 0.9) salpica(x, a.x, y, alto, a.t, () => y);
  if (a.t < 4 && !(zafa && zafa[a.cos ? "cos" : "pro"].baliza) && !Object.values(agua).some(b => b !== a && b.f === 2 && b.t < a.t && b.s === a.s)) { x.textAlign = "left"; grito(x, w, a.x, y - alto * 0.8, "¡Hombre al agua!"); }
}
function proa() {
  const [x, w, h] = lienzo("v-pro", 0.47 * 1.5, 190), b = d.b, M = b.manga, Z = b.puntal, e = w / (M * 2.9), y0 = h * 0.63; mar(x, w, h, e, y0, d.sen, -1);
  const kk = M / 9.5, alto = Math.max(17, 2.4 * kk * e), sup = i => y0 - e * Olas.perfil(o, (w / 2 - i) / e * d.sen / o.R + fase), alza = altura(), sitios = {};
  for (const [n, u, z] of [["balsa", -0.75, 3], ["baliza", 0.48, 5]]) { const i = u * M / 2 * e, j = -(Z + (1 + z) * kk - p.cm) * e, c = Math.cos(rol[0]), q = Math.sin(rol[0]); sitios[n] = [w / 2 + i * c + j * q, y0 - alza * e - i * q + j * c]; }
  const prof = hundido(sitios, sup, e), sube = alza - prof / e;
  x.save(); x.translate(w / 2, y0 - sube * e);
  x.save(); x.rotate(-rol[0]); const Y = z => -(z - p.cm) * e, m = M / 2 * e, RS = Math.min(0.55 * h, y0 - o.r * e - 22), caja = (a, z0, z1, c) => { x.fillStyle = c; x.strokeStyle = "#1B2631"; x.lineWidth = 1.1; x.beginPath(); x.rect(-a * m, Y(z1), 2 * a * m, Y(z0) - Y(z1)); x.fill(); x.stroke(); };
  const k = M / 9.5, t = Z + 1.0 * k; x.lineWidth = Math.max(1.5, 0.16 * k * e); x.strokeStyle = "#1B2631"; traza(x, [[0, Y(t + 5 * k)], [0, Y(t + 9 * k)]], false); x.stroke(); traza(x, [[-0.22 * m, Y(t + 8 * k)], [0.22 * m, Y(t + 8 * k)]], false); x.stroke();
  caja(0.2, t + 5 * k, t + 6.9 * k, "#2C3539"); caja(0.2, t + 5.7 * k, t + 6.3 * k, C.azul); caja(0.74, Z, t + 2.2 * k, "#F4F7F8"); caja(0.88, t + 2.2 * k, t + 3 * k, "#F4F7F8"); caja(0.62, t + 3 * k, t + 5 * k, "#F4F7F8");
  x.fillStyle = "#7FB9D6"; for (let i = -2; i <= 2; i++) x.fillRect((i * 0.22 - 0.09) * m, Y(t + 4.6 * k), 0.18 * m, 0.8 * k * e);
  const r = Math.min(0.35 * m, p.cm * e * 0.6), cas = () => { x.beginPath(); x.moveTo(-m, Y(t)); x.lineTo(m, Y(t)); x.lineTo(m, Y(0) - r); x.quadraticCurveTo(m, Y(0), m - r, Y(0)); x.lineTo(-m + r, Y(0)); x.quadraticCurveTo(-m, Y(0), -m, Y(0) - r); x.closePath(); };
  cas(); x.fillStyle = C.casco; x.fill(); x.save(); cas(); x.clip(); x.fillStyle = "#8E2F26"; x.fillRect(-w, Y(p.cm * 0.86), 2 * w, h); x.fillStyle = "#FFF"; x.fillRect(-w, Y(p.cm * 0.86) - 1, 2 * w, 1.6); x.restore(); cas(); x.strokeStyle = "#1B2631"; x.lineWidth = 1.4; x.stroke();
  x.strokeStyle = "#1B2631"; x.lineWidth = 1.3; traza(x, [[0, Y(0) + 6], [0, -RS - 7]], false); x.stroke();
  for (const n in PUESTO) aBordo(x, n, m, Y(t + PUESTO[n].z * k) + 1, alto, w / 2, y0 - sube * e); x.restore(); x.save(); x.translate(-w / 2, sube * e - y0); salvamento(x, w, "pro", sitios, -rol[0], prof, alto, sup, e); x.restore();
  // Sector de escora entre la LC, que no se mueve, y la crujía del buque: verde a Er y rojo a Br, como las luces de navegación
  for (const [s, c] of [[-1, C.er], [1, C.br]]) { x.strokeStyle = c; x.lineWidth = 1.6; x.beginPath(); x.arc(0, 0, RS, s < 0 ? -Math.PI / 2 - 0.7 : -Math.PI / 2, s < 0 ? -Math.PI / 2 : -Math.PI / 2 + 0.7); x.stroke();
    for (let v = 10; v <= 40; v += 10) { const a = s * v / G, n = v === 20 || v === 40 ? 9 : 5; traza(x, [[Math.sin(a) * RS, -Math.cos(a) * RS], [Math.sin(a) * (RS - n), -Math.cos(a) * (RS - n)]], false); x.stroke(); } }
  if (Math.abs(rol[0]) > 1e-3) { const c = rol[0] > 0 ? C.er : C.br; x.beginPath(); x.moveTo(0, 0); x.arc(0, 0, RS, -Math.PI / 2, -Math.PI / 2 - rol[0], rol[0] > 0); x.closePath(); x.fillStyle = c; x.globalAlpha = 0.42; x.fill(); x.globalAlpha = 1; }
  // Normal a la ola, a la que tienden los palos
  const n = -o.pend * d.sen * Math.sin(fase), l = 0.44 * h; x.strokeStyle = C.ola; x.lineWidth = 2.4; traza(x, [[0, 0], [-Math.sin(n) * l, -Math.cos(n) * l]], false); x.stroke(); x.restore();
  mar(x, w, h, e, y0, d.sen, -1, true);
  x.strokeStyle = C.rojo; x.lineWidth = 1.8; x.setLineDash([8, 4, 2, 4]); traza(x, [[w / 2, 0], [w / 2, h - 27]], false); x.stroke(); x.setLineDash([]);
  x.textAlign = "left"; x.font = "12px -apple-system,Roboto,sans-serif"; x.fillStyle = "#8A5A00"; x.fillText("Normal a la ola", 8, 17); x.fillStyle = C.rojo; x.fillText("LC", 8, 33); x.fillStyle = "#1B2631"; x.fillText("Crujía", 8, 49);
  for (const n in agua) if (!agua[n].cos) alAgua(x, w, h, n, alto, sup); salvamento(x, w, "pro", sitios, 0, prof, alto, sup, e, true);
  dtAgua = 0; if (Math.abs(rol[0]) * G > 14 && !(agua.capitan && agua.marinero)) grito(x, w, w / 2, 30);
  x.font = "12px -apple-system,Roboto,sans-serif"; x.fillStyle = "#17313F"; x.fillText("Estribor", 8, h - 9); x.textAlign = "right"; x.fillText("Babor", w - 8, h - 9); x.textAlign = "center"; x.font = "600 13px -apple-system,Roboto,sans-serif"; const v = rol[0] * G; x.strokeStyle = "rgba(255,255,255,.85)"; x.lineWidth = 4; x.strokeText(Math.abs(v) < 0.05 ? "" : `${num(Math.abs(v))}° a ${v > 0 ? "Er" : "Br"}`, w / 2, h - 9); x.fillStyle = v > 0 ? "#0B6B36" : "#A31B12"; x.fillText(Math.abs(v) < 0.05 ? "" : `${num(Math.abs(v))}° a ${v > 0 ? "Er" : "Br"}`, w / 2, h - 9);
}
function registro() {
  const [x, w, h] = lienzo("v-reg", 0.24, 170), i = 40, y0 = h / 2 - 6, max = Math.max(5, ...reg.map(q => Math.max(Math.abs(q[1]), Math.abs(q[2])))), tope = [5, 10, 20, 30, 50].find(v => v >= max) || 50, Y = v => y0 - v / tope * (y0 - 12), t0 = Math.max(0, reloj - 120), X = t => i + (t - t0) / 120 * (w - i - 6);
  x.lineWidth = 1; x.fillStyle = C.gris; x.textAlign = "right"; for (const v of [-tope, -tope / 2, 0, tope / 2, tope]) { x.strokeStyle = v ? C.raya : "#2C3539"; traza(x, [[i, Y(v)], [w, Y(v)]], false); x.stroke(); x.fillText(num(Math.abs(v), tope === 5 && v % 5 ? 1 : 0) + "°", i - 6, Y(v) + 4); }
  x.textAlign = "center"; for (let t = Math.ceil(t0 / 20) * 20; t <= t0 + 118; t += w < 500 ? 40 : 20) x.fillText(num(t, 0) + " s", Math.max(i + 10, X(t)), h - 3);
  x.textAlign = "left"; x.fillText("Er", i + 5, 21); x.fillText("Br", i + 5, h - 24);
  for (const [k, c, g] of [[2, C.ola, 1.6], [1, C.osc, 2.4]]) { x.strokeStyle = c; x.lineWidth = g; x.lineJoin = "round"; traza(x, reg.map(q => [X(q[0]), Y(q[k])]), false); x.stroke(); }
}
function amplifica() {
  const [x, w, h] = lienzo("v-amp", 0.68, 230), i = 34, b = h - 36, tope = 8, X = r => i + r / 3 * (w - i - 10), Y = v => b - Math.min(v, tope) / tope * (b - 12);
  x.lineWidth = 1; x.fillStyle = C.gris; x.textAlign = "right"; for (let v = 0; v <= tope; v += 2) { x.strokeStyle = v ? C.raya : "#2C3539"; traza(x, [[i, Y(v)], [w - 10, Y(v)]], false); x.stroke(); x.fillText(v, i - 6, Y(v) + 4); }
  x.textAlign = "center"; for (let r = 0; r <= 3; r += 0.5) x.fillText(num(r, r % 1 ? 1 : 0), X(r), b + 16); x.fillText("Período de balance ÷ período de encuentro, Td / Te", i + (w - i) / 2, h - 4);
  x.strokeStyle = C.rojo; x.setLineDash([5, 4]); traza(x, [[X(1), 12], [X(1), b]], false); x.stroke(); x.setLineDash([]); x.textAlign = "left"; x.fillStyle = C.rojo; x.fillText("Sincronismo", X(1) + 7, 22);
  const l = []; for (let r = 0; r <= 3; r += 0.01) l.push([X(r), Y(Olas.relacion(r, 1, p.l1))]); x.save(); x.beginPath(); x.rect(i, 11, w, b); x.clip(); x.strokeStyle = C.osc; x.lineWidth = 2.6; traza(x, l, false); x.stroke(); x.restore();
  const r = Number.isFinite(d.Te) ? d.Td / d.Te : 0, v = Olas.relacion(d.Td, d.Te, p.l1), rx = X(Math.min(r, 3)), ry = Y(v); x.fillStyle = C.osc; x.strokeStyle = "#FFF"; x.lineWidth = 2; x.beginPath(); x.arc(rx, ry, 7, 0, 7); x.fill(); x.stroke();
  const t = v > 99 ? "× ∞" : "× " + num(v), der = rx > w - 70; x.font = "600 14px -apple-system,Roboto,sans-serif"; x.fillStyle = "#2C3539"; x.strokeStyle = "#FFF"; x.lineWidth = 4; x.textAlign = der ? "right" : "left"; const tx = rx + (der ? -12 : 12), ty = Math.max(40, ry - 8); x.strokeText(t, tx, ty); x.fillText(t, tx, ty); x.textAlign = "left";
}
const FRANJAS = [[5, "#E1EDF3", "menos de 5°"], [10, "#94C9E0", "5 a 10°"], [20, "#F0B849", "10 a 20°"], [1e9, "#C4402F", "más de 20°"]], VMAX = 18;
let mapa = null;
function rumbos() {
  const [x, w, h] = lienzo("v-rum", 0.9, 250), R = Math.min(w - 92, (h - 44) / 2), cx = (w - R) / 2, cy = h / 2; mapa = { cx, cy, R };
  const na = 90, nv = 45; for (let i = 0; i < na; i++) for (let j = 0; j < nv; j++) { const a = (i + 0.5) / na * Math.PI, v = (j + 0.5) / nv * VMAX * Olas.NUDO, q = Olas.ola(p.L, p.H, v, a), g = q.pend * Math.sin(a) * Olas.relacion(d.Td, Math.abs(q.Te), p.l1) * G;
    x.fillStyle = FRANJAS.find(f => g < f[0])?.[1] || FRANJAS[3][1]; const a0 = i / na * Math.PI - Math.PI / 2, a1 = (i + 1.08) / na * Math.PI - Math.PI / 2; x.beginPath(); x.arc(cx, cy, (j + 1.05) / nv * R, a0, Math.min(a1, Math.PI / 2)); x.arc(cx, cy, j / nv * R, Math.min(a1, Math.PI / 2), a0, true); x.fill(); }
  x.strokeStyle = "rgba(255,255,255,.8)"; x.lineWidth = 1; for (const v of [6, 12]) { x.beginPath(); x.arc(cx, cy, v / VMAX * R, -Math.PI / 2, Math.PI / 2); x.stroke(); } x.strokeStyle = "#9FB0B8"; x.beginPath(); x.arc(cx, cy, R, -Math.PI / 2, Math.PI / 2); x.closePath(); x.stroke();
  x.fillStyle = "#2C3539"; x.textAlign = "center"; x.fillText("Olas de proa, 0°", cx + 24, cy - R - 8); x.fillText("Olas de popa, 180°", cx + 24, cy + R + 17); x.textAlign = "left"; x.fillText("Través", cx + R + 6, cy + 4);
  x.textAlign = "right"; x.fillStyle = C.gris; for (const v of [6, 12, 18]) x.fillText(v + (v === 18 ? " nudos" : ""), cx - 6, cy - v / VMAX * R + 4); x.textAlign = "left";
  x.fillStyle = C.casco; x.beginPath(); x.moveTo(cx - 14, cy - 16); x.lineTo(cx - 8, cy - 5); x.lineTo(cx - 8, cy + 14); x.lineTo(cx - 20, cy + 14); x.lineTo(cx - 20, cy - 5); x.closePath(); x.fill();
  const a = p.a / G, r = p.vb / VMAX * R, X = cx + r * Math.sin(a), Y = cy - r * Math.cos(a), fx = cx + (R - 3) * Math.sin(a), fy = cy - (R - 3) * Math.cos(a);
  x.strokeStyle = "#17313F"; x.lineWidth = 1.6; x.setLineDash([4, 4]); traza(x, [[fx, fy], [X, Y]], false); x.stroke(); x.setLineDash([]); x.fillStyle = "#17313F"; x.strokeStyle = "#FFF"; x.lineWidth = 2.5; x.beginPath(); x.arc(X, Y, 8, 0, 7); x.fill(); x.stroke();
}

/* ---------- Textos ---------- */
const ZAFA = "Al hundirse, la zafa hidrostática suelta la balsa salvavidas y la radiobaliza, que suben solas a la superficie.";
function estado() {
  const r = d.Td / d.Te, rp = d.Tp / d.Te, rg = d.rol * G, cg = d.cab * G, b = $("estado"); let c = "", t;
  const sinc = r > 0.85 && r < 1.15 && d.sen > 0.05, sincP = rp > 0.85 && rp < 1.15 && Math.abs(d.cos) > 0.05;
  if (volcado) { c = "mal"; t = volcado === "vuelco" ? `<b>El buque da la vuelta.</b> El balance ha pasado de 50°. ${ZAFA} Cambia el rumbo o la velocidad y empieza de nuevo.` : `<b>El buque pasa por ojo:</b> clava la proa en la mar. ${ZAFA} Cambia el rumbo o la velocidad y empieza de nuevo.`; }
  else if (quieto) t = quieto === "q" ? "<b>Quebranto.</b> Con una ola tan larga como el buque y la cresta en el centro, el empuje domina en el centro y los pesos en los extremos. La cubierta trabaja a tracción y el fondo a compresión." : "<b>Arrufo.</b> Con el seno en el centro, el peso domina en el centro y el empuje en los extremos. La cubierta trabaja a compresión y el fondo a tracción.";
  else if (!p.H) t = "<b>Mar en calma.</b> Sin olas no hay balance.";
  else if (Math.abs(o.ve) < 0.25) t = "<b>El buque va a la velocidad de la ola.</b> Casi no se mueve respecto a ella: avanza cabalgando sobre la ola.";
  else if (sinc) { c = "aviso"; t = `<b>Sincronismo transversal.</b> El período de encuentro casi iguala al de balance. ${p.l1 ? `Cada ola empuja a compás y el balance crece hasta quedarse en unos ${num(rg)}°.` : "Sin resistencia, el balance crece sin parar."} Se sale cambiando de rumbo o de velocidad.`; }
  else if (sincP) { c = "aviso"; t = `<b>Sincronismo longitudinal.</b> El período de encuentro casi iguala al de cabeceo: las cabezadas llegan a unos ${num(cg)}° y puede haber pantocazos. Se sale cambiando de rumbo o de velocidad.`; }
  else if (d.sen <= 0.05) t = rp < 0.85 ? "<b>Cabeceo suave.</b> El período de encuentro es grande frente al de cabeceo y el buque va siguiendo la pendiente de la ola." : "<b>Olas cortas para este buque.</b> Pasan más deprisa de lo que el buque puede cabecear.";
  else t = r < 0.85 ? "<b>El buque sigue la ola.</b> Su período de balance es menor que el de encuentro: los palos van buscando la normal a la pendiente." : "<b>El buque no llega a seguir la ola.</b> Su período de balance es mayor que el de encuentro: se mantiene más quieto, pero puede embarcar agua más fácilmente.";
  if (o.ve < -0.25 && !volcado) t += " Va más rápido que las olas y las adelanta.";
  if (!volcado && !quieto && Math.max(rg, Math.abs(rol[0]) * G) > 12) t += " <span>Por encima de unos 10° la estabilidad inicial ya no es exacta: toma el ángulo como orientativo.</span>";
  if (b.dataset.t !== c + t) { b.dataset.t = c + t; b.className = c; b.innerHTML = t; }
}
function cifras() {
  const n = d.Te > 200 ? "∞" : num(d.Te) + " s", g = v => v * G > 90 ? "sin límite" : num(v * G) + "°";
  $("cifras").innerHTML = [["Velocidad de la ola", num(o.vw / Olas.NUDO) + " nudos"], ["Período de la ola, T", num(o.T) + " s"], ["Período de encuentro, Te", n], ["Período doble de balance, Td", num(d.Td) + " s"], ["Período doble de cabeceo, Tp", num(d.Tp) + " s"], ["Pendiente máxima de la ola", num(o.pend * G) + "°"], ["Balance forzado máximo", g(d.rol)], ["Cabeceo máximo", g(d.cab)]].map(([k, v]) => `<div>${k}<strong>${v}</strong></div>`).join("");
  const s = Olas.rumbo(o, p.vb * Olas.NUDO, d.Td);
  $("pasos").innerHTML = [[`V<sub>w</sub> = √(g · L / 2π) = √(9,81 · ${num(p.L, 0)} / 2π) = ${num(o.vw, 2)} m/s`, "(2.22)"], [`T = L / V<sub>w</sub> = ${num(o.T, 2)} s`, "(1.5)"], [`V<sub>e</sub> = V<sub>w</sub> + V<sub>b</sub> · cos α = ${num(o.vw, 2)} + ${num(p.vb * Olas.NUDO, 2)} · cos ${p.a}° = ${num(o.ve, 2)} m/s`, "(3.100)"], [`T<sub>e</sub> = L / V<sub>e</sub> = ${d.Te > 200 ? "∞" : num(o.Te, 2) + " s"}${o.ve < 0 ? ", negativo: el buque adelanta a las olas" : ""}`, "(3.103)"],
   [`T<sub>d</sub> = f · M / √GM = ${num(p.f, 2)} · ${num(d.b.manga, 2)} / √${num(p.gm, 2)} = ${num(d.Td, 2)} s`, "(3.99)"], [`θ<sub>M0</sub> = A · 2π / L = ${num(p.H / 2, 2)} · 2π / ${num(p.L, 0)} = ${num(o.pend * G, 2)}°`, "(3.28)"], [`θ<sub>M0 balance</sub> = θ<sub>M0</sub> · sen α = ${num(o.pend * d.sen * G, 2)}°`, "(3.104)"],
   [`θ / θ<sub>M0</sub> = 1 / √[(1 − T<sub>d</sub>² / T<sub>e</sub>²)² + (λ₁² / π²) · T<sub>d</sub>² / T<sub>e</sub>²] = ${d.rol * G > 1e4 ? "∞" : num(Olas.relacion(d.Td, d.Te, p.l1), 2)}`, "(3.98)"], [`T<sub>p</sub> = T<sub>d</sub> / 2 = ${num(d.Tp, 2)} s, el promedio que indica el libro`, "p. 158"], [`Período vertical, T<sub>H</sub> = 2π · √[D / (g · S<sub>F</sub> · γ)] = ${num(d.TH, 2)} s`, "(3.128)"],
   [p.vb ? s === null ? `Con ${num(p.vb)} nudos no hay ningún rumbo con sincronismo transversal` : `Sincronismo transversal a ${num(p.vb)} nudos: α = ${num(s * G, 0)}°` : "Con el buque parado, el período de encuentro es el de la ola en cualquier rumbo", "(3.107)"]].map(q => `<p>${q[0]}<em>${q[1]}</em></p>`).join("")
   + `<p style="white-space:normal" class="nota">Cabeceo: con la fórmula del libro sola, sin contar la eslora, saldría ${g(d.cabLibro)}. Aquí se toma la pendiente media de la ola a lo largo del buque, que lo deja en ${g(d.cab)}.</p>`;
}
function botones() {
  $("pausa").textContent = marcha ? "Pausa" : "En marcha";
  document.querySelectorAll("[data-b]").forEach(q => q.setAttribute("aria-pressed", q.dataset.b === p.buque)); document.querySelectorAll("[data-r]").forEach(q => q.setAttribute("aria-pressed", +q.dataset.r === ritmo)); document.querySelectorAll("[data-c]").forEach(q => q.setAttribute("aria-pressed", q.dataset.c === caso));
}
function refresca() {
  const tope = Math.min(15, Math.floor(p.L / 7 * 10) / 10); if (p.H > tope) p.H = tope;   // pendiente límite, 1/7 (p. 21)
  for (const [k, , , , , f] of MANDOS) { const e = $("m-" + k); if (k === "H") e.max = tope; if (k === "cm") { e.min = Math.max(1, d0().cm[0]); e.max = d0().cm.at(-1); } e.value = p[k]; $("o-" + k).textContent = f(p[k]); }
  calcula(); if (!$("v-cos").clientWidth) return; cifras(); amplifica(); rumbos(); botones(); estado(); pinta();   // oculto: se dibuja al abrir la pestaña
}
const d0 = () => BUQUES[p.buque];
function pinta() { costado(); proa(); registro(); }

/* ---------- Mandos ---------- */
const CASOS = {
  traves: ["Mar de través", () => Object.assign(p, { a: 90, vb: 0, L: Math.round(d0().epp * 1.3), H: Math.round(d0().epp * 0.35) / 10 })],
  sinT: ["Sincronismo transversal", () => { const L = Math.min(400, Math.max(20, Olas.longitudPara(Olas.balance(d0().manga, p.gm, p.f)))); Object.assign(p, { a: 90, vb: 0, L: Math.round(L), H: Math.max(0.5, Math.round(L / 6) / 10) }); }],
  proa: ["Mar de proa", () => Object.assign(p, { a: 0, vb: 10, L: Math.round(d0().epp * 2.6), H: Math.round(d0().epp * 0.6) / 10 })],
  sinL: ["Sincronismo longitudinal", () => { const L = Math.min(400, Olas.longitudProa(Olas.balance(d0().manga, p.gm, p.f) / 2, 10 * Olas.NUDO)); Object.assign(p, { a: 0, vb: 10, L: Math.round(L), H: Math.round(L / 6) / 10 }); }],
  q: ["Quebranto", () => foto("q")], a: ["Arrufo", () => foto("a")] };
function foto(cual) { const E = d0().epp; Object.assign(p, { a: 0, vb: 0, L: Math.round(E), H: Math.round(E / 2) / 10 }); }
MANDOS.forEach(([k, t, a, b, s]) => { const l = document.createElement("label"); l.innerHTML = `${t} <output id="o-${k}"></output><input type="range" id="m-${k}" min="${a}" max="${b}" step="${s}">`; $("mandos").append(l);
  l.querySelector("input").addEventListener("input", e => { p[k] = +e.target.value; caso = ""; if (quieto) cero(); if (volcado) cero(); refresca(); }); });
for (const b of Object.keys(BUQUES)) $("buques").insertAdjacentHTML("beforeend", `<button data-b="${b}">${b}</button>`);
for (const c in CASOS) $("casos").insertAdjacentHTML("beforeend", `<button data-c="${c}">${CASOS[c][0]}</button>`);
for (const r of [1, 2, 5]) $("ritmo").insertAdjacentHTML("beforeend", `<button data-r="${r}">${r === 1 ? "Tiempo real" : "× " + r}</button>`);
$("olas").addEventListener("click", e => { const q = e.target.closest("button"); if (!q) return;
  if (q.dataset.b) { p.buque = q.dataset.b; Object.assign(p, PARTIDA[p.buque]); if (caso) CASOS[caso][1](); cero(); }
  else if (q.dataset.c) { caso = q.dataset.c; CASOS[caso][1](); cero(); marcha = true; }
  else if (q.dataset.r) ritmo = +q.dataset.r;
  else if (q.id === "cero") { cero(); marcha = true; caso = "qa".includes(caso) ? "" : caso; }
  else if (q.id === "pausa") { marcha = !marcha; if (marcha && (volcado || quieto)) { cero(); caso = ""; } }
  if (caso && "qa".includes(caso)) { quieto = caso; fase = caso === "q" ? Math.PI : 0; marcha = false; }
  refresca(); });
const toca = e => { const r = $("v-rum").getBoundingClientRect(), x = Math.max(0, e.clientX - r.left - mapa.cx), y = mapa.cy - (e.clientY - r.top), v = Math.hypot(x, y) / mapa.R * VMAX; if (v > VMAX * 1.1) return; p.vb = Math.min(VMAX, Math.round(v * 2) / 2); if (v > 0.4) p.a = Math.round(Math.atan2(x, y) * G / 5) * 5; caso = ""; if (volcado || quieto) cero(); refresca(); };
$("v-rum").addEventListener("pointerdown", toca); $("v-rum").addEventListener("pointermove", e => { if (e.buttons && e.pointerType === "mouse") toca(e); });
$("ley-rum").innerHTML = FRANJAS.map(f => `<span><i style="background:${f[1]}"></i>${f[2]}</span>`).join("");
let antes = 0, cuenta = 0; function cuadro(t) { const dt = Math.min(0.05, (t - antes) / 1000); antes = t; if (marcha && $("v-cos").clientWidth) { avanza(dt * ritmo); dtAgua = dt; pinta(); if (++cuenta % 20 === 0) estado(); } else if (volcado && zafa && $("v-cos").clientWidth) { dtAgua = zafa.dt = dt; zafa.t += dt; costado(); proa(); } requestAnimationFrame(cuadro); }
cero(); caso = "traves"; CASOS.traves[1](); refresca(); requestAnimationFrame(cuadro);
new ResizeObserver(() => { if ($("v-cos").clientWidth) refresca(); window.ajustaMarco && ajustaMarco(); }).observe($("olas"));
window.__olas = () => ({ zafa, agua, p, d, o, rol: rol[0] * G, cab: cab[0] * G, reloj, volcado, max: Math.max(...reg.slice(-250).map(q => Math.abs(q[1]))) });
})();
