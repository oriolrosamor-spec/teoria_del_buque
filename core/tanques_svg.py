import base64, os
from html import escape
import streamlit.components.v1 as components
from core.contornos import ECHO_PERFIL, ECHO_PLANTA, SIRIUS_PERFIL, SIRIUS_PLANTA
from core.marco import AJUSTE

# Carga en tonos cálidos, aguas en azules y aceites en grises
COLORES_TIPO = {
    "Combustible": "#3F3F46", "Lubricante": "#8A8580", "Agua dulce": "#22A7D0",
    "Bodegas": "#CF5C3C", "Entrepuentes": "#F2B84B", "Lastre": "#1D4ED8",
}

# Lámina, alto y ajuste (x0, kx, y0, ky) de los contornos a un ancho de 1.400
VISTAS = {
    "echo": [("echo_perfil.png", 441.3, ECHO_PERFIL, (0, 1, 0, 1)),
             ("echo_plantas_orig.png", 460.8, ECHO_PLANTA, (-5.4, 1.01238, -7.57, 1.01216))],
    "sirius": [("sirius_perfil.png", 347.2, SIRIUS_PERFIL, (0, 1, 0, 1)),
               ("sirius_planta.png", 362.3, SIRIUS_PLANTA, (0, 1, 0, 1))],
}

def _color(t):
    """La carga se separa en bodegas (con los deep tanks) y entrepuentes."""
    if t["tipo"] == "Carga":
        return COLORES_TIPO["Entrepuentes" if t["nombre"].startswith("Entrepuente") else "Bodegas"]
    return COLORES_TIPO[t["tipo"]]

def _b64(nombre):
    ruta = os.path.join(os.path.dirname(__file__), "..", "assets", nombre)
    return base64.b64encode(open(ruta, "rb").read()).decode()

def _vista(idx, lamina, alto, contornos, ajuste, tanques):
    x0, kx, y0, ky = ajuste
    # Los tanques de babor y estribor comparten contorno en el perfil: se pintan una sola vez
    grupos = {}
    for t in tanques:
        if t["nombre"] in contornos:
            grupos.setdefault(tuple(contornos[t["nombre"]]), []).append(t)

    pintura, zonas = [], []
    for n, (contorno, grupo) in enumerate(grupos.items()):
        pts = [(x0 + kx * x, y0 + ky * y) for x, y in contorno]
        puntos = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        maximo = sum(t["max"] for t in grupo)
        if idx == 0:
            # En el perfil, el color sube con el nivel y se recorta con el contorno
            y_min, y_max = min(y for _, y in pts), max(y for _, y in pts)
            pintura.append(f'<clipPath id="v{idx}c{n}"><polygon points="{puntos}"/></clipPath>')
            suelo = y_max
            for color in dict.fromkeys(_color(t) for t in grupo):
                h = (y_max - y_min) * sum(t["act"] for t in grupo if _color(t) == color) / maximo
                suelo -= h
                if h > 0:
                    pintura.append(f'<rect x="0" y="{suelo:.1f}" width="1400" height="{h:.1f}" fill="{color}" fill-opacity="0.6" clip-path="url(#v{idx}c{n})"/>')
        else:
            pct = grupo[0]["act"] / maximo
            if pct > 0:
                pintura.append(f'<polygon points="{puntos}" fill="{_color(grupo[0])}" fill-opacity="{0.2 + 0.4 * pct:.2f}"/>')
        tip = escape(" · ".join(t["texto"] for t in grupo), quote=True)
        zonas.append(f'<polygon class="tq" points="{puntos}" data-t="{tip}"><title>{tip}</title></polygon>')

    return f"""<svg viewBox="0 0 1400 {alto}" style="display:block;width:100%;max-height:400px;background:#FFF;border-radius:6px;margin-bottom:8px;" xmlns="http://www.w3.org/2000/svg">
      <image href="data:image/png;base64,{_b64(lamina)}" x="0" y="0" width="1400" height="{alto}" preserveAspectRatio="none"/>
      <g style="mix-blend-mode:multiply">{"".join(pintura)}</g>{"".join(zonas)}
    </svg>"""

def renderizar_tanques_svg(buque, df_editado):
    tanques = []
    for _, r in df_editado.iterrows():
        p_max = float(r["Peso_Max_Tm"])
        p_act = min(max(float(r["Peso_Actual_Tm"]), 0.0), p_max)
        tanques.append({
            "nombre": str(r["Compartimento"]).strip(), "tipo": str(r["Tipo"]), "max": p_max, "act": p_act,
            "texto": f"{r['Compartimento']} ({r['Tipo']}): {p_act:.1f} de {p_max:.1f} Tm, {100 * p_act / p_max:.0f} %, KG {r['KG_m']:.2f} m, ⊗G {r['XG_m']:+.2f} m",
        })

    vistas = "".join(_vista(i, *v, tanques) for i, v in enumerate(VISTAS["echo" if "Echo" in buque else "sirius"]))
    leyenda = "".join(f'<span style="white-space:nowrap;"><b style="color:{c};">■</b> {t}</span>' for t, c in COLORES_TIPO.items())
    components.html(f"""<div style="font-family:Maestra,sans-serif;background:#F7F9FA;border:1px solid #DCE4E8;border-radius:8px;padding:12px;">
    <style>.tq{{fill:transparent;stroke:transparent;cursor:pointer;}}.tq:hover{{stroke:#0086C3;stroke-width:3;fill:rgba(0,134,195,0.12);}}</style>
    <div style="display:flex;flex-wrap:wrap;gap:4px 14px;margin-bottom:8px;font-size:13px;font-weight:700;color:#414B50;">
      <span style="margin-right:auto;">Tanques y bodegas: {buque}</span>{leyenda}
    </div>
    {vistas}<div id="tq-info" style="padding:6px 10px;background:#E2E8F0;border-radius:5px;font-size:13px;font-weight:600;color:#1E2428;">Pasa el ratón o toca un tanque para ver sus datos.</div>
    <script>
      const info = document.getElementById("tq-info");
      document.querySelectorAll(".tq").forEach(z => ["mouseover", "click"].forEach(e => z.addEventListener(e, () => info.textContent = z.dataset.t)));
    </script></div>{AJUSTE}""", height=850 if "Echo" in buque else 780)
