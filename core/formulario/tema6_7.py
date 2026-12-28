import streamlit as st

def render_tema_6_7():
    st.markdown("### Temas 6 y 7 — Calados, Asientos, Densidad/Río y Movimiento de G")
    st.caption("Fórmulas (6.1) a (6.12) y (7.1) a (7.6) — Joan Olivella Puig")

    with st.expander("Fórmulas (6.1) a (6.4) — Corrección por Asiento (CA) y Calado Medio (Cm)", expanded=True):
        st.latex(r"C_A = \frac{A \cdot \otimes F}{E_{pp}} \qquad C_m = C_{pm} + C_A")
        c1, c2, c3, c4 = st.columns(4)
        cpp = c1.number_input("Cpp (m):", 0.0, 30.0, 6.10, 0.01, key="t6_1_cpp")
        cpr = c2.number_input("Cpr (m):", 0.0, 30.0, 5.50, 0.01, key="t6_1_cpr")
        epp = c3.number_input("Epp (m):", 1.0, 500.0, 110.0, 0.1, key="t6_1_epp")
        xf = c4.number_input("⊗F (+Popa / -Proa) [m]:", -50.0, 50.0, 1.22, 0.01, key="t6_1_xf")
        asiento = cpp - cpr
        ca = (asiento * xf) / epp
        m1, m2, m3 = st.columns(3)
        m1.metric("Asiento A", f"{asiento:+.3f} m")
        m2.metric("Corrección CA", f"{ca:+.4f} m")
        m3.metric("Calado Medio Cm", f"{((cpp + cpr)/2.0) + ca:.4f} m")

    with st.expander("Fórmulas (6.5) a (6.8) — Toneladas por Centímetro (Tc), Pulgada (Tp) e Inmersión"):
        st.latex(r"T_c = \frac{S_F \cdot \gamma}{100} \qquad T_p = 2,54 \cdot T_c \qquad I_{\text{cm}} = \frac{p}{T_c}")
        c1, c2, c3 = st.columns(3)
        sf = c1.number_input("Sup. flotación SF (m²):", 1.0, 50000.0, 1555.0, 5.0, key="t6_5_sf")
        dens = c2.number_input("Densidad γ (Tm/m³):", 0.9, 1.2, 1.025, 0.001, format="%.3f", key="t6_5_g")
        peso = c3.number_input("Peso cargado/descargado p (Tm):", -5000.0, 5000.0, 150.0, 5.0, key="t6_5_p")
        tc = (sf * dens) / 100.0
        m1, m2, m3 = st.columns(3)
        m1.metric("(6.5) Tc", f"{tc:.3f} Tm/cm")
        m2.metric("(6.6) Tp", f"{tc * 2.54:.3f} Tm/pulg")
        m3.metric("(6.7) Inmersión/Emersión", f"{peso / tc:+.2f} cm")

    with st.expander("Fórmulas (6.9) a (6.11) — Variación de Calado por Cambio de Densidad"):
        st.latex(r"\Delta C_{\text{cm}} = PAD \cdot \frac{\gamma_1 - \gamma_2}{0,025}")
        c1, c2, c3, c4 = st.columns(4)
        desp = c1.number_input("Desplazamiento Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t6_9_d")
        tc_d = c2.number_input("Tc agua salada (Tm/cm):", 0.5, 200.0, 15.79, 0.01, key="t6_9_tc")
        g1 = c3.number_input("Densidad γ1:", 1.000, 1.030, 1.025, 0.001, format="%.3f", key="t6_9_g1")
        g2 = c4.number_input("Densidad γ2:", 1.000, 1.030, 1.005, 0.001, format="%.3f", key="t6_9_g2")
        pad = desp / (40.0 * tc_d)
        dc_cm = pad * ((g1 - g2) / 0.025)
        st.metric("(6.10) Variación Calado ΔC", f"{dc_cm:+.2f} cm", f"{dc_cm/100:+.4f} m")

    with st.expander("Fórmulas (7.1) a (7.6) — Movimiento de G por Carga, Descarga y Traslado"):
        st.latex(r"KG_f = \frac{\Delta \cdot KG_i \pm p \cdot kg}{\Delta \pm p} \qquad GG' = \frac{p \cdot d}{\Delta}")
        c1, c2, c3, c4 = st.columns(4)
        desp_g = c1.number_input("Δ inicial (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t7_d")
        kgi = c2.number_input("KGi inicial (m):", 0.0, 40.0, 6.20, 0.01, key="t7_kgi")
        p_g = c3.number_input("Peso p (+carga / -descarga) [Tm]:", -5000.0, 5000.0, 200.0, 5.0, key="t7_p")
        kg_p = c4.number_input("Altura kg peso (m):", 0.0, 40.0, 9.50, 0.05, key="t7_kgp")
        desp_f = desp_g + p_g
        kg_f = (desp_g * kgi + p_g * kg_p) / desp_f if desp_f > 0 else 0.0
        st.metric("(7.2) Nuevo KGf", f"{kg_f:.4f} m", f"ΔKG = {kg_f - kgi:+.4f} m")
