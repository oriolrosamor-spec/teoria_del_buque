/* Ola trocoidal, balance y cabeceo según los capítulos 1 a 3 de «Ola trocoidal, movimientos y esfuerzo».
   Longitudes en metros, tiempos en segundos, ángulos en radianes. Escora positiva a estribor; cabeceo positivo
   con la proa arriba. Las olas llegan por estribor: a = 0 de proa, 90° de través y 180° de popa. */
const Olas = (() => {
  const g = 9.81, NUDO = 1852 / 3600, dos = 2 * Math.PI;

  function ola(L, H, vb, a) {
    const vw = Math.sqrt(g * L / dos), ve = vw + vb * Math.cos(a);           // (2.22) y (3.100)
    return { L, H, a, vw, ve, T: L / vw, Te: L / ve, r: H / 2, R: L / dos,     // (3.101), (3.103), (1.48) y (1.49)
      we: dos * ve / L, pend: H / 2 * dos / L, sube: (H / 2) ** 2 * Math.PI / L }; // (3.28) y (2.48)
  }

  /** Elevación sobre el mar en calma en un punto cuya fase es u = kx + ωt; u = 0 en el seno (1.50 y 1.51). */
  function perfil(o, u, hondo = 0) {
    const r = o.r * Math.exp(-hondo / o.R), q = o.r / o.R;
    let s = u;
    for (let i = 0; i < 14; i++) s = u - q * Math.sin(s);
    return o.sube * (hondo ? 0 : 1) - hondo - r * Math.cos(s);
  }

  const balance = (manga, gm, f) => f * manga / Math.sqrt(gm);                // (3.99)
  const vertical = (D, sf) => dos * Math.sqrt(D / (g * sf * 1.025));          // (3.128)

  /** Relación entre el ángulo forzado y la pendiente máxima (3.98). */
  function relacion(T, Te, l1) {
    const c = Number.isFinite(Te) ? (T / Te) ** 2 : 0;
    return 1 / Math.sqrt((1 - c) ** 2 + (l1 / Math.PI) ** 2 * c);
  }

  /** Parte de la pendiente que llega al cabeceo cuando la ola no es mucho más larga que el buque. No está en el libro:
      es la pendiente media de la ola sobre una flotación rectangular. */
  function eslora(epp, L, cos) {
    const u = Math.PI * epp * Math.abs(cos) / L;
    return u < 0.02 ? 1 : 3 * (Math.sin(u) - u * Math.cos(u)) / u ** 3;
  }

  /** Avanza dt la ecuación con resistencia (3.57) con la pendiente de la ola como fuerza: (ángulo, velocidad). */
  function paso(e, T, l1, fuerza, fase, we, dt) {
    const w2 = (dos / T) ** 2, c = 2 * l1 / T;
    const ac = (x, v, t) => w2 * (fuerza * Math.sin(fase + we * t) - x) - c * v;
    const a1 = ac(e[0], e[1], 0), v2 = e[1] + a1 * dt / 2, a2 = ac(e[0] + e[1] * dt / 2, v2, dt / 2),
      v3 = e[1] + a2 * dt / 2, a3 = ac(e[0] + v2 * dt / 2, v3, dt / 2), v4 = e[1] + a3 * dt, a4 = ac(e[0] + v3 * dt, v4, dt);
    return [e[0] + dt / 6 * (e[1] + 2 * v2 + 2 * v3 + v4), e[1] + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4)];
  }

  const longitudPara = T => g * T * T / dos;                                  // (2.23), de través
  /** Longitud de ola que, recibida de proa a la velocidad vb, tiene T de período de encuentro. */
  function longitudProa(T, vb) {
    const c = Math.sqrt(g / dos);
    return ((c * T + Math.sqrt(c * c * T * T + 4 * T * vb)) / 2) ** 2;
  }
  /** Ángulo de la ola con el que hay sincronismo (3.107); null si con esa velocidad no lo hay. */
  function rumbo(o, vb, T) {
    const c = vb ? (o.L / T - o.vw) / vb : NaN;
    return Math.abs(c) <= 1 ? Math.acos(c) : null;
  }
  return { g, NUDO, ola, perfil, balance, vertical, relacion, eslora, paso, longitudPara, longitudProa, rumbo };
})();
if (typeof module !== "undefined") module.exports = Olas;
