import math
import streamlit.components.v1 as components

def renderizar_vista_frontal_svg(buque: str, escora_deg: float, gm_corr: float, yg_final: float):
    """Dibuja la vista frontal desde proa (Er a la izquierda, Br a la derecha) con LC fija y sector de escora."""
    cx, y_quilla, y_mar = 260.0, 215.0, 178.0
    # En vista desde proa: escora a Estribor (+) inclina hacia la izquierda (-deg en SVG); Babor (-) hacia la derecha (+deg)
    rot_svg = -escora_deg
    # Escala visual del arco si la escora es pequeña para que se aprecie el sector con claridad
    r_arco = 135.0
    rad = math.radians(rot_svg)
    x_fin = cx + r_arco * math.sin(rad)
    y_fin = y_quilla - r_arco * math.cos(rad)

    if abs(escora_deg) > 0.02:
        es_er = escora_deg > 0
        col_sector = "rgba(39, 174, 96, 0.14)" if es_er else "rgba(217, 83, 79, 0.14)"
        col_borde = "#27AE60" if es_er else "#D9534F"
        sweep = 0 if es_er else 1
        sector_svg = f"""
            <path d="M {cx},{y_quilla} L {cx},{y_quilla - r_arco} A {r_arco},{r_arco} 0 0,{sweep} {x_fin:.1f},{y_fin:.1f} Z"
                  fill="{col_sector}" stroke="{col_borde}" stroke-width="0.8"/>
            <path d="M {cx},{y_quilla - 75} A 75,75 0 0,{sweep} {cx + 75*math.sin(rad):.1f},{y_quilla - 75*math.cos(rad):.1f}"
                  fill="none" stroke="#D9534F" stroke-width="1.6"/>
            <text x="{cx + (-26 if es_er else 26)}" y="{y_quilla - 84}" fill="#D9534F" font-size="11.5" font-weight="bold" text-anchor="middle">θ = {abs(escora_deg):.2f}°</text>
        """
    else:
        sector_svg = f'<text x="{cx + 55}" y="{y_quilla - 95}" fill="#27AE60" font-size="11" font-weight="bold">θ = 0.00° (Adrizado)</text>'

    ondas_d = "M 30,178 " + "".join(f"Q {x_w+9},173 {x_w+18},178 " for x_w in range(30, 490, 18))

    html_svg = f"""
    <div style="background:#F2F0EC; border-radius:10px; padding:12px 16px; border:1px solid #DCD8D0; font-family:-apple-system,BlinkMacSystemFont,sans-serif;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
        <span style="font-weight:700; color:#1B2631; font-size:14px;">Vista Frontal desde Proa (Escora Transversal)</span>
        <span style="font-size:11.5px; color:#414B50;">
          <b style="color:#27AE60;">■</b> Sector Er &nbsp; <b style="color:#D9534F;">■</b> Sector Br
        </span>
      </div>
      <svg viewBox="0 0 520 265" width="100%" height="auto" style="display:block; background:#F2F0EC;">
        <defs><clipPath id="clip-mar-frente"><rect x="25" y="{y_mar}" width="470" height="80"/></clipPath></defs>

        <!-- Etiquetas de Banda (Visto desde Proa) -->
        <text x="65" y="34" fill="#27AE60" font-size="11.5" font-weight="700" text-anchor="middle">ESTRIBOR (Er)</text>
        <text x="455" y="34" fill="#D9534F" font-size="11.5" font-weight="700" text-anchor="middle">BABOR (Br)</text>

        <!-- Sector sombreado tenue de escora -->
        {sector_svg}

        <!-- BUQUE ESCORADO -->
        <g transform="translate({cx}, {y_quilla}) rotate({rot_svg})">
          <!-- Quilla -->
          <rect x="-3" y="-2" width="6" height="5" fill="#1B2631"/>
          <!-- Casco transversal (Obra muerta + franja azul) -->
          <path d="M -52,-58 L 52,-58 L 48,-16 Q 45,0 0,0 Q -45,0 -48,-16 Z" fill="#414B50" stroke="#1B2631" stroke-width="1.8"/>
          <path d="M -52,-58 L 52,-58 L 50.5,-47 L -50.5,-47 Z" fill="#0086C3" stroke="#1B2631" stroke-width="1.2"/>
          <!-- Brazola de bodega -->
          <rect x="-26" y="-67" width="52" height="9" fill="#7F8C8D" stroke="#1B2631" stroke-width="1.4"/>
          <!-- Superestructura y puente -->
          <rect x="-32" y="-88" width="64" height="21" fill="#D5DBDB" stroke="#1B2631" stroke-width="1.5"/>
          <rect x="-38" y="-104" width="76" height="16" fill="#E5E9EC" stroke="#1B2631" stroke-width="1.5"/>
          <!-- Ventanas puente -->
          <rect x="-28" y="-99" width="7" height="5" fill="#1B2631"/><rect x="-15" y="-99" width="7" height="5" fill="#1B2631"/>
          <rect x="-3.5" y="-99" width="7" height="5" fill="#1B2631"/><rect x="8" y="-99" width="7" height="5" fill="#1B2631"/>
          <rect x="21" y="-99" width="7" height="5" fill="#1B2631"/>
          <!-- Chimenea frontal -->
          <rect x="-9" y="-122" width="18" height="18" fill="#1B2631"/>
          <rect x="-9" y="-116" width="18" height="6" fill="#0086C3"/>
          <!-- Mástil -->
          <line x1="0" y1="-122" x2="0" y2="-142" stroke="#1B2631" stroke-width="1.8"/>
          <line x1="-12" y1="-134" x2="12" y2="-134" stroke="#1B2631" stroke-width="1.3"/>
          <!-- Plano de Línea Central (LC) solidario con el buque -->
          <line x1="0" y1="8" x2="0" y2="-156" stroke="#D9534F" stroke-width="1.7" stroke-dasharray="5,3"/>
          <rect x="-15" y="-175" width="30" height="16" rx="3" fill="#D9534F"/>
          <text x="0" y="-163.5" fill="#FFFFFF" font-size="10" font-weight="bold" text-anchor="middle">LC</text>
        </g>

        <!-- Obra viva sumergida en azul marino oscuro -->
        <g clip-path="url(#clip-mar-frente)">
          <rect x="25" y="{y_mar}" width="470" height="75" fill="rgba(0, 134, 195, 0.20)"/>
          <g transform="translate({cx}, {y_quilla}) rotate({rot_svg})">
            <path d="M -52,-58 L 52,-58 L 48,-16 Q 45,0 0,0 Q -45,0 -48,-16 Z" fill="#1B2631"/>
          </g>
        </g>

        <!-- Mar y Olas Blancas -->
        <path d="{ondas_d}" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>
        <line x1="30" y1="{y_mar}" x2="490" y2="{y_mar}" stroke="#0086C3" stroke-width="1.2" stroke-dasharray="6,4"/>

        <!-- VERTICAL VERDADERA (Plomada) en negro suave con puntos -->
        <line x1="{cx}" y1="18" x2="{cx}" y2="245" stroke="#1B2631" stroke-width="1.3" stroke-dasharray="2,4" opacity="0.75"/>
      </svg>
    </div>"""
    components.html(html_svg, height=315)
