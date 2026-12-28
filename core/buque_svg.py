import base64, os
import streamlit.components.v1 as components
from core.marco import AJUSTE

# Medidas sobre la lámina, en píxeles de 1.400 de ancho: alto, perpendiculares, quilla,
# cubierta, metros de quilla a cubierta y borde superior del dibujo, sin el título
LAMINA = {
    "echo": (441.3, 90.0, 1336.0, 343.0, 237.0, 8.90, 47),
    "sirius": (347.2, 103.0, 1350.0, 330.0, 207.0, 5.35, 12),
}

def renderizar_buque_svg(buque, cpp, cpr, epp, xf, xc, kc):
    nombre = "echo" if "Echo" in buque else "sirius"
    alto, x_pp, x_pr, y_q, y_cub, puntal, y_sup = LAMINA[nombre]
    px_m, x_mid = (y_q - y_cub) / puntal, (x_pp + x_pr) / 2.0

    def y_agua(x):
        """La flotación pasa por Cpp en la perpendicular de popa y por Cpr en la de proa."""
        return y_q - (cpp + (cpr - cpp) * (x - x_pp) / (x_pr - x_pp)) * px_m

    # En la lámina la popa queda a la izquierda, y ⊗F y ⊗C son positivos hacia popa
    x_f, x_c = (x_mid - d / epp * (x_pr - x_pp) for d in (xf, xc))
    y_izq, y_der, y_c, fondo = y_agua(0), y_agua(1400), y_q - kc * px_m, y_q + 26

    ruta = os.path.join(os.path.dirname(__file__), "..", "assets", f"{nombre}_perfil.png")
    b64 = base64.b64encode(open(ruta, "rb").read()).decode()

    html = f"""<div style="font-family:Maestra,sans-serif;background:#F7F9FA;border:1px solid #DCE4E8;border-radius:8px;padding:10px;">
    <svg viewBox="0 {y_sup - 8} 1400 {fondo + 52 - y_sup:.0f}" style="display:block;width:100%;max-height:330px;" xmlns="http://www.w3.org/2000/svg">
      <defs><clipPath id="sin-cotas"><rect x="0" y="{y_sup}" width="1400" height="{y_q + 4 - y_sup:.0f}"/></clipPath></defs>
      <rect y="{y_sup - 8}" width="1400" height="{fondo + 52 - y_sup:.0f}" fill="#FFF" rx="8"/>
      <image href="data:image/png;base64,{b64}" x="0" y="0" width="1400" height="{alto}" preserveAspectRatio="none" clip-path="url(#sin-cotas)"/>
      <polygon points="0,{y_izq:.1f} 1400,{y_der:.1f} 1400,{fondo:.1f} 0,{fondo:.1f}" fill="#0086C3" fill-opacity="0.26"/>
      <line x1="0" y1="{y_izq:.1f}" x2="1400" y2="{y_der:.1f}" stroke="#0086C3" stroke-width="3"/>
      <line x1="{x_pp}" y1="{y_agua(x_pp):.1f}" x2="{x_pp}" y2="{y_q}" stroke="#0369A1" stroke-width="2" stroke-dasharray="5,4"/>
      <line x1="{x_pr}" y1="{y_agua(x_pr):.1f}" x2="{x_pr}" y2="{y_q}" stroke="#0369A1" stroke-width="2" stroke-dasharray="5,4"/>
      <g font-size="17" font-weight="bold" stroke-width="2">
        <circle cx="{x_c:.1f}" cy="{y_c:.1f}" r="7" fill="#0F766E" stroke="#FFF"/>
        <text x="{x_c + 13:.1f}" y="{y_c + 6:.1f}" fill="#0F766E" stroke="#FFF" paint-order="stroke">C</text>
        <circle cx="{x_f:.1f}" cy="{y_agua(x_f):.1f}" r="7" fill="#0369A1" stroke="#FFF"/>
        <text x="{x_f - 13:.1f}" y="{y_agua(x_f) - 9:.1f}" fill="#0369A1" stroke="#FFF" paint-order="stroke" text-anchor="end">F</text>
      </g>
      <g font-size="20" font-weight="bold" fill="#0369A1">
        <text x="16" y="{fondo + 29:.0f}">Cpp: {cpp:.2f} m</text>
        <text x="700" y="{fondo + 29:.0f}" text-anchor="middle" font-size="16" font-weight="normal" fill="#475569">C, centro de carena · F, centro de flotación</text>
        <text x="1384" y="{fondo + 29:.0f}" text-anchor="end">Cpr: {cpr:.2f} m</text>
      </g>
    </svg></div>{AJUSTE}"""
    components.html(html, height=370)
