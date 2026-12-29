import streamlit as st
from core.calados import interpolar_ch
from core.marco import AJUSTE, incrusta, titulo


def _render_disco_plimsoll(buque, c_verano, pad_cm, lleva_ani):
    pad_m = pad_cm / 100.0
    delta_ti = c_verano / 48.0
    c_v, c_d = c_verano, c_verano + pad_m
    c_t, c_td = c_verano + delta_ti, c_verano + delta_ti + pad_m
    c_i, c_ani = c_verano - delta_ti, c_verano - delta_ti - 0.05
    y_v, y_t, y_i, y_ani, y_d, y_td = 155.0, 126.0, 184.0, 212.0, 95.0, 66.0

    # La marca de invierno en el Atlántico Norte es para buques de hasta 100 m de eslora
    marca_ani = f'''<line x1="385" y1="{y_ani:.1f}" x2="430" y2="{y_ani:.1f}" stroke="#FFFFFF" stroke-width="4.5"/>
        <text x="438" y="{y_ani + 4:.1f}" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="start">ANI — Atl. Norte Inv. ({c_ani:.3f} m)</text>''' if lleva_ani else ""
    y_pie = y_ani if lleva_ani else y_i

    html = f"""
    <div style="font-family:sans-serif; background:#F7F9FA; border:1px solid #DCE4E8; border-radius:8px; padding:10px;">
      <div style="font-size:14px; font-weight:700; color:#414B50; margin-bottom:6px; text-align:center;">
        Marca de Francobordo (Disco Plimsoll) y Peine de Líneas de Carga — {buque}
      </div>
      <svg viewBox="0 0 680 265" style="display:block;width:100%;" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="660" height="{y_v - 10:.1f}" fill="#1E2428" rx="4"/>
        <rect x="10" y="{y_v:.1f}" width="660" height="{255 - y_v:.1f}" fill="#9E2A2B" rx="4"/>
        <line x1="10" y1="{y_v:.1f}" x2="670" y2="{y_v:.1f}" stroke="#FFFFFF" stroke-width="1" stroke-opacity="0.35"/>
        <line x1="65" y1="30" x2="195" y2="30" stroke="#FFFFFF" stroke-width="4.5"/>
        <text x="130" y="22" font-size="10.5" fill="#DCE4E8" text-anchor="middle" font-weight="bold">LÍNEA DE CUBIERTA</text>
        <circle cx="155" cy="{y_v:.1f}" r="44" fill="none" stroke="#FFFFFF" stroke-width="5"/>
        <line x1="90" y1="{y_v:.1f}" x2="220" y2="{y_v:.1f}" stroke="#FFFFFF" stroke-width="5"/>
        <text x="80" y="{y_v - 8:.1f}" font-size="16" font-weight="bold" fill="#FFFFFF" text-anchor="end">L</text>
        <text x="230" y="{y_v - 8:.1f}" font-size="16" font-weight="bold" fill="#FFFFFF" text-anchor="start">R</text>
        <text x="155" y="{y_v + 62:.1f}" font-size="11" fill="#FFD166" text-anchor="middle" font-weight="bold">DISCO PLIMSOLL (V = {c_v:.2f} m)</text>
        <line x1="255" y1="{y_v:.1f}" x2="255" y2="{y_d:.1f}" stroke="#FFD166" stroke-width="2" stroke-dasharray="3,2"/>
        <text x="262" y="{(y_v + y_d)/2 + 4:.1f}" font-size="11" font-weight="bold" fill="#FFD166">PAD = {pad_cm:.1f} cm</text>
        <line x1="385" y1="{y_td:.1f}" x2="385" y2="{y_pie:.1f}" stroke="#FFFFFF" stroke-width="4.5"/>
        <line x1="340" y1="{y_td:.1f}" x2="385" y2="{y_td:.1f}" stroke="#FFFFFF" stroke-width="4.5"/>
        <text x="332" y="{y_td + 4:.1f}" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="end">TD ({c_td:.3f} m)</text>
        <line x1="340" y1="{y_d:.1f}" x2="385" y2="{y_d:.1f}" stroke="#FFFFFF" stroke-width="4.5"/>
        <text x="332" y="{y_d + 4:.1f}" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="end">D ({c_d:.3f} m)</text>
        <line x1="385" y1="{y_t:.1f}" x2="430" y2="{y_t:.1f}" stroke="#FFFFFF" stroke-width="4.5"/>
        <text x="438" y="{y_t + 4:.1f}" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="start">T — Tropical ({c_t:.3f} m)</text>
        <line x1="385" y1="{y_v:.1f}" x2="430" y2="{y_v:.1f}" stroke="#FFD166" stroke-width="5"/>
        <text x="438" y="{y_v + 4:.1f}" font-size="12" font-weight="bold" fill="#FFD166" text-anchor="start">V — Verano ({c_v:.3f} m)</text>
        <line x1="385" y1="{y_i:.1f}" x2="430" y2="{y_i:.1f}" stroke="#FFFFFF" stroke-width="4.5"/>
        <text x="438" y="{y_i + 4:.1f}" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="start">I — Invierno ({c_i:.3f} m)</text>
        {marca_ani}
      </svg>
    </div>
    """
    incrusta(html + AJUSTE, height=295)


def _casco_svg(x_off, y_agua, y_marca_v=None):
    marca = f'<line x1="108" y1="{y_marca_v:.1f}" x2="128" y2="{y_marca_v:.1f}" stroke="#FFD166" stroke-width="2.5"/>' if y_marca_v else ""
    return f"""
    <g transform="translate({x_off}, 0)">
      <rect x="44" y="42" width="12" height="16" fill="#0086C3" stroke="#1E2428" stroke-width="1.2"/>
      <rect x="44" y="42" width="12" height="4" fill="#1E2428"/>
      <polygon points="34,58 76,58 82,82 30,82" fill="#FFFFFF" stroke="#1E2428" stroke-width="1.5"/>
      <rect x="40" y="63" width="32" height="5" fill="#414B50"/>
      <line x1="195" y1="82" x2="195" y2="54" stroke="#1E2428" stroke-width="2"/>
      <path d="M 16,80 L 195,80 L 228,70 L 210,152 L 26,152 Q 12,120 16,80 Z" fill="#1E2428"/>
      <path d="M 15,{y_agua:.1f} L 220,{y_agua:.1f} L 210,152 L 26,152 Q 15,134 15,{y_agua:.1f} Z" fill="#9E2A2B"/>
      <path d="M 16,80 L 195,80 L 228,70" fill="none" stroke="#FFFFFF" stroke-width="1.8"/>
      {marca}
    </g>
    """


def _render_rio_mar(c_muelle, c_mar, dens_rio, sobrecarga_tm, permiso_cm):
    y_rio = max(86.0, min(134.0, 152.0 - (c_muelle * 11.0)))
    y_mar = max(92.0, min(138.0, 152.0 - (c_mar * 11.0)))
    html = f"""
    <div style="font-family:sans-serif; background:#F7F9FA; border:1px solid #DCE4E8; border-radius:8px; padding:8px;">
      <svg viewBox="0 0 640 190" style="display:block;width:100%;" xmlns="http://www.w3.org/2000/svg">
        <rect x="0" y="0" width="640" height="190" fill="#FBFDFF" rx="6"/>
        <text x="18" y="22" font-size="12" font-weight="bold" fill="#1F8A70">1. MUELLE DE RÍO (δ = {dens_rio:.3f})</text>
        <text x="18" y="37" font-size="11" fill="#414B50">Calado salida: {c_muelle:.3f} m (+{sobrecarga_tm:.1f} Tm)</text>
        {_casco_svg(45, y_rio, y_mar)}
        <rect x="10" y="{y_rio:.1f}" width="290" height="{182 - y_rio:.1f}" fill="#48BFE3" fill-opacity="0.32"/>
        <line x1="10" y1="{y_rio:.1f}" x2="300" y2="{y_rio:.1f}" stroke="#1F8A70" stroke-width="2.5"/>
        <rect x="10" y="74" width="24" height="108" fill="#6C7A89"/>
        <line x1="306" y1="105" x2="332" y2="105" stroke="#0086C3" stroke-width="3"/>
        <polygon points="332,99 344,105 332,111" fill="#0086C3"/>
        <text x="352" y="22" font-size="12" font-weight="bold" fill="#005A87">2. SALIDA A LA MAR (δ = 1.025)</text>
        <text x="352" y="37" font-size="11" fill="#414B50">Calado bocana: {c_mar:.3f} m (PAD: {permiso_cm:.1f} cm)</text>
        {_casco_svg(360, y_mar, y_mar)}
        <rect x="350" y="{y_mar:.1f}" width="280" height="{182 - y_mar:.1f}" fill="#0077B6" fill-opacity="0.32"/>
        <line x1="350" y1="{y_mar:.1f}" x2="630" y2="{y_mar:.1f}" stroke="#005A87" stroke-width="2.5"/>
      </svg>
    </div>
    """
    incrusta(html + AJUSTE, height=205)


def _render_mar_rio(c_sal_mar, c_fin_rio, c_lim_puerto, dens_rio, margen_m):
    y_mar = max(90.0, min(136.0, 152.0 - (c_sal_mar * 11.0)))
    y_rio = max(86.0, min(134.0, 152.0 - (c_fin_rio * 11.0)))
    y_lim = max(84.0, min(138.0, 152.0 - (c_lim_puerto * 11.0)))
    color = "#1F8A70" if margen_m >= 0 else "#C0392B"
    estado = f"SEGURO (+{margen_m*100:.1f} cm)" if margen_m >= 0 else f"EXCESO ({margen_m*100:.1f} cm)"
    html = f"""
    <div style="font-family:sans-serif; background:#F7F9FA; border:1px solid #DCE4E8; border-radius:8px; padding:8px;">
      <svg viewBox="0 0 640 190" style="display:block;width:100%;" xmlns="http://www.w3.org/2000/svg">
        <rect x="0" y="0" width="640" height="190" fill="#FBFDFF" rx="6"/>
        <text x="18" y="22" font-size="12" font-weight="bold" fill="#005A87">1. ZARPA DE MAR (δ = 1.025)</text>
        <text x="18" y="37" font-size="11" fill="#414B50">Calado salida: {c_sal_mar:.3f} m</text>
        {_casco_svg(25, y_mar)}
        <rect x="10" y="{y_mar:.1f}" width="280" height="{182 - y_mar:.1f}" fill="#0077B6" fill-opacity="0.32"/>
        <line x1="10" y1="{y_mar:.1f}" x2="290" y2="{y_mar:.1f}" stroke="#005A87" stroke-width="2.5"/>
        <line x1="296" y1="105" x2="322" y2="105" stroke="#0086C3" stroke-width="3"/>
        <polygon points="322,99 334,105 322,111" fill="#0086C3"/>
        <text x="345" y="22" font-size="12" font-weight="bold" fill="{color}">2. LLEGADA A RÍO: {estado}</text>
        <text x="345" y="37" font-size="11" fill="#414B50">Calado final: {c_fin_rio:.3f} m | Límite: {c_lim_puerto:.2f} m</text>
        {_casco_svg(350, y_rio)}
        <rect x="340" y="{y_rio:.1f}" width="290" height="{182 - y_rio:.1f}" fill="#48BFE3" fill-opacity="0.32"/>
        <line x1="340" y1="{y_rio:.1f}" x2="630" y2="{y_rio:.1f}" stroke="#1F8A70" stroke-width="2.5"/>
        <line x1="345" y1="{y_lim:.1f}" x2="598" y2="{y_lim:.1f}" stroke="#C0392B" stroke-width="2" stroke-dasharray="6,4"/>
        <rect x="606" y="74" width="24" height="108" fill="#6C7A89"/>
      </svg>
    </div>
    """
    incrusta(html + AJUSTE, height=205)


AVISO_TABLAS = "Ese calado se sale de las tablas, que van de {:.2f} a {:.2f} m: el resultado usa el límite de la tabla y no es fiable."


def renderizar_tab_densidad_rio(buque, df_ch, c_verano):
    titulo(f"Permiso de Río, Consumos y Corrección por Densidad — {buque}")
    hidro_v = interpolar_ch(df_ch, c_verano)
    despl_v, tc_v = float(hidro_v["Despl"]), float(hidro_v["Tc"])
    pad_cm = despl_v / (40.0 * tc_v) if tc_v > 0 else 0.0

    b1, b2, b3, b4 = st.columns(4)
    b1.metric("Calado Verano (Cv)", f"{c_verano:.2f} m")
    b2.metric("Desplazamiento Verano (Δ)", f"{despl_v:,.1f} Tm")
    b3.metric("Tc en Verano", f"{tc_v:.2f} Tm/cm")
    b4.metric("Permiso Agua Dulce (PAD)", f"{pad_cm:.2f} cm", f"{pad_cm/100:.3f} m")

    _render_disco_plimsoll(buque, c_verano, pad_cm, "Echo" not in buque)
    st.markdown("---")

    col_izq, col_der = st.columns(2)
    with col_izq:
        st.markdown("### 1. Del Puerto de Río a la Mar")
        c_lim_mar = st.number_input("Calado máximo permitido en la mar (m):", 1.0, 15.0, float(c_verano), 0.01, key=f"rm_c_{buque}")
        dens_sal = st.number_input("Densidad del agua en puerto de río (Tm/m³):", 1.000, 1.025, 1.006, 0.001, format="%.3f", key=f"rm_d_{buque}")
        cons_rio = st.number_input("Consumo hasta salir a la mar (Tm):", 0.0, 2000.0, 35.0, 1.0, key=f"rm_cons_{buque}")

        h_lim = interpolar_ch(df_ch, c_lim_mar)
        tc_l, despl_l = float(h_lim["Tc"]), float(h_lim["Despl"])
        permiso_rio_cm = (despl_l / (40.0 * tc_l)) * ((1.025 - dens_sal) / 0.025)
        tm_dens = permiso_rio_cm * tc_l
        sobrecarga_tm = tm_dens + cons_rio
        c_muelle = c_lim_mar + (sobrecarga_tm / tc_l) / 100.0

        if h_lim["fuera_de_rango"]:
            st.warning(AVISO_TABLAS.format(df_ch["Cm"].min(), df_ch["Cm"].max()))
        r1, r2 = st.columns(2)
        r1.metric("Permiso de Río", f"{permiso_rio_cm:.2f} cm", f"+{permiso_rio_cm/100:.3f} m")
        r2.metric("Sobrecarga Admitida", f"{sobrecarga_tm:,.1f} Tm", f"Densidad: {tm_dens:.1f} Tm")
        st.success(f"**Calado máximo al desatracar en río:** **{c_muelle:.3f} m**")
        _render_rio_mar(c_muelle, c_lim_mar, dens_sal, sobrecarga_tm, permiso_rio_cm)

    with col_der:
        st.markdown("### 2. De la Mar al Puerto de Río")
        c_sal_mar = st.number_input("Calado medio al zarpar de mar (m):", 1.0, 15.0, float(round(c_verano - 0.15, 2)), 0.01, key=f"mr_c_{buque}")
        dens_lleg = st.number_input("Densidad en puerto de destino (Tm/m³):", 1.000, 1.025, 1.004, 0.001, format="%.3f", key=f"mr_d_{buque}")
        cons_trav = st.number_input("Consumo en travesía hasta atracar (Tm):", 0.0, 5000.0, 120.0, 5.0, key=f"mr_cons_{buque}")
        sonda_max = st.number_input("Calado máximo autorizado en río (m):", 1.0, 15.0, float(c_verano), 0.01, key=f"mr_max_{buque}")

        h_sal = interpolar_ch(df_ch, c_sal_mar)
        tc_s, despl_s = float(h_sal["Tc"]), float(h_sal["Despl"])
        emer_cm = cons_trav / tc_s
        inmer_cm = ((despl_s - cons_trav) / (40.0 * tc_s)) * ((1.025 - dens_lleg) / 0.025)
        c_fin_rio = c_sal_mar + ((inmer_cm - emer_cm) / 100.0)
        margen_m = sonda_max - c_fin_rio

        if h_sal["fuera_de_rango"]:
            st.warning(AVISO_TABLAS.format(df_ch["Cm"].min(), df_ch["Cm"].max()))
        m1, m2 = st.columns(2)
        m1.metric("Variación Neta", f"{(inmer_cm - emer_cm):+.2f} cm", f"Cons: -{emer_cm:.1f} | Río: +{inmer_cm:.1f}")
        m2.metric("Calado Final en Río", f"{c_fin_rio:.3f} m", f"Margen: {margen_m:+.3f} m")
        if margen_m >= 0:
            st.success(f"**Entrada segura:** Sobran **{margen_m*100:.1f} cm** respecto al límite.")
        else:
            st.error(f"**Exceso de calado:** Superas en **{abs(margen_m)*100:.1f} cm** (aligerar **{abs(margen_m*100)*tc_s:.1f} Tm**).")
        _render_mar_rio(c_sal_mar, c_fin_rio, sonda_max, dens_lleg, margen_m)
