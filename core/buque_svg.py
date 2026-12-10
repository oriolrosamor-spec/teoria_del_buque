import base64, os
import streamlit.components.v1 as components

def renderizar_buque_svg(buque, cpp, cpr, epp, puntal, xf, kc):
    x_pp, x_pr, y_q = 120.0, 680.0, 215.0
    l_px, x_mid = x_pr - x_pp, (x_pp + x_pr) / 2.0
    es_echo = "Echo" in buque
    u_pp, u_pr, v_cub, v_q = (0.068, 0.956, 0.505, 0.765) if es_echo else (0.085, 0.965, 0.525, 0.955)

    w_img = l_px / (u_pr - u_pp)
    h_img = w_img * (0.285 if es_echo else 0.255)
    x_img, y_img = x_pp - u_pp * w_img, y_q - v_q * h_img
    escala_y = ((v_q - v_cub) * h_img) / puntal

    y_ap, y_ar, y_kc = y_q - cpp * escala_y, y_q - cpr * escala_y, y_q - kc * escala_y
    x_xf = x_mid + (xf / epp) * l_px

    ruta = os.path.join(os.path.dirname(__file__), "..", "assets", "echo_perfil.png" if es_echo else "sirius_perfil.png")
    b64 = base64.b64encode(open(ruta, "rb").read()).decode()

    html = f"""<div style="font-family:sans-serif;background:#F7F9FA;border:1px solid #DCE4E8;border-radius:8px;padding:10px;">
    <svg viewBox="0 0 800 280" width="100%" height="270" xmlns="http://w3.org">
      <rect width="800" height="280" fill="#FFF" rx="6"/>
      <image href="data:image/png;base64,{b64}" x="{x_img:.1f}" y="{y_img:.1f}" width="{w_img:.1f}" height="{h_img:.1f}" preserveAspectRatio="none"/>
      <polygon points="15,{y_ap:.1f} 785,{y_ar:.1f} 785,268 15,268" fill="#0086C3" fill-opacity="0.28"/>
      <line x1="15" y1="{y_ap:.1f}" x2="785" y2="{y_ar:.1f}" stroke="#0086C3" stroke-width="2.5"/>
      <circle cx="{x_mid:.1f}" cy="{y_kc:.1f}" r="4.5" fill="#FFD166" stroke="#1E2428"/>
      <circle cx="{x_xf:.1f}" cy="{(y_ap+y_ar)/2:.1f}" r="4.5" fill="#0086C3" stroke="#FFF"/>
      <rect x="18" y="{y_ap-11:.1f}" width="84" height="20" rx="4" fill="#0086C3"/>
      <text x="60" y="{y_ap+3:.1f}" font-size="11" font-weight="bold" fill="#FFF" text-anchor="middle">Cpp: {cpp:.2f} m</text>
      <rect x="698" y="{y_ar-11:.1f}" width="84" height="20" rx="4" fill="#0086C3"/>
      <text x="740" y="{y_ar+3:.1f}" font-size="11" font-weight="bold" fill="#FFF" text-anchor="middle">Cpr: {cpr:.2f} m</text>
    </svg></div>"""
    components.html(html, height=300)
