import math
import streamlit as st

def render_tema_11_12():
    st.markdown("### Temas 11 y 12 — Grandes Escoras, Superficies Libres, Peso Suspendido y Dinámica")
    st.caption("Fórmulas (11.2) a (11.13) y (12.1) a (12.5) — Joan Olivella Puig")

    with st.expander("Fórmulas (11.3) a (11.5) — Brazo Adrizante GZ con Curvas KN y YG", expanded=True):
        st.latex(r"GZ = KN - KG \cdot \sin\theta - Y_G \cdot \cos\theta")
        c1, c2, c3, c4 = st.columns(4)
        kn = c1.number_input("Valor tabular KN (m):", 0.0, 20.0, 3.85, 0.01, key="t11_kn")
        kg = c2.number_input("KG corregido (m):", 0.0, 30.0, 6.45, 0.01, key="t11_kg")
        yg = c3.number_input("Desvío transversal YG (m):", -10.0, 10.0, 0.00, 0.01, key="t11_yg")
        ang = c4.number_input("Ángulo de escora θ (°):", 0.0, 90.0, 30.0, 1.0, key="t11_ang")
        rad = math.radians(ang)
        st.metric("(11.5) Brazo Adrizante GZ", f"{kn - kg * math.sin(rad) - yg * math.cos(rad):+.4f} m")

    with st.expander("Fórmula (11.6) — Corrección por Superficies Libres (GG')"):
        st.latex(r"GG'_v = \frac{\sum i_t \cdot \gamma_{\text{liq}}}{\Delta} = \frac{\sum FSM}{\Delta} \qquad GM_{\text{corr}} = GM_0 - GG'_v")
        c1, c2, c3, c4 = st.columns(4)
        it_tq = c1.number_input("Inercia libre tanque it (m⁴):", 0.0, 50000.0, 320.0, 5.0, key="t11_6_it")
        dens_liq = c2.number_input("Densidad líquido (Tm/m³):", 0.5, 2.0, 0.920, 0.01, format="%.3f", key="t11_6_d")
        desp_sl = c3.number_input("Desplazamiento Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t11_6_desp")
        gm0 = c4.number_input("GM sólido inicial (m):", -5.0, 20.0, 1.15, 0.01, key="t11_6_gm")
        fsm = it_tq * dens_liq
        ggv = fsm / desp_sl
        m1, m2, m3 = st.columns(3)
        m1.metric("Momento FSM", f"{fsm:,.2f} Tm·m")
        m2.metric("Pérdida virtual GG'v", f"{ggv:.4f} m")
        m3.metric("GM Corregido", f"{gm0 - ggv:+.4f} m")

    with st.expander("Fórmulas (11.7) a (11.10) — Buque de Costados Verticales y Ángulo de Espera (GM < 0)"):
        st.latex(r"GZ = \sin\theta \left(GM + \frac{1}{2} BM \tan^2\theta\right) \qquad \tan\theta_{\text{espera}} = \sqrt{\frac{-2 \cdot GM}{BM}}")
        c1, c2, c3 = st.columns(3)
        gm_cv = c1.number_input("GM (negativo para espera) [m]:", -5.0, 10.0, -0.18, 0.01, key="t11_9_gm")
        bm_cv = c2.number_input("Radio metacéntrico BM (m):", 0.1, 30.0, 4.10, 0.05, key="t11_9_bm")
        ang_cv = c3.number_input("Ángulo θ pared vertical (°):", 0.0, 60.0, 15.0, 1.0, key="t11_9_ang")
        rad_cv = math.radians(ang_cv)
        gz_cv = math.sin(rad_cv) * (gm_cv + 0.5 * bm_cv * (math.tan(rad_cv) ** 2))
        m1, m2 = st.columns(2)
        m1.metric("(11.7) GZ Costados Verticales", f"{gz_cv:+.4f} m")
        if gm_cv < 0:
            ang_esp = math.degrees(math.atan(math.sqrt((-2.0 * gm_cv) / bm_cv)))
            m2.metric("(11.9) Ángulo de Espera θ0", f"±{ang_esp:.2f}°")
        else:
            m2.info("GM ≥ 0: El buque permanece adrizado (θ0 = 0°).")

    with st.expander("Fórmula (11.13) — Efecto de un Peso Suspendido (Pluma / Grúa)"):
        st.latex(r"GG'_v = \frac{p \cdot (z_{\text{penol}} - z_{\text{peso}})}{\Delta}")
        c1, c2, c3, c4 = st.columns(4)
        p_sus = c1.number_input("Peso suspendido p (Tm):", 0.1, 2000.0, 25.0, 1.0, key="t11_13_p")
        z_pen = c2.number_input("Altura penol pluma (m):", 1.0, 80.0, 22.0, 0.5, key="t11_13_zp")
        z_pes = c3.number_input("Altura inicial peso (m):", 0.0, 50.0, 4.0, 0.5, key="t11_13_zw")
        desp_sus = c4.number_input("Desplazamiento Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t11_13_d")
        st.metric("(11.13) Elevación virtual GG'v", f"{(p_sus * (z_pen - z_pes)) / desp_sus:.4f} m")

    with st.expander("Fórmulas (12.1) a (12.4) — Estabilidad Dinámica y Par Escorante por Viento"):
        st.latex(r"e_{\text{din}} \approx \frac{1}{2} GM \cdot \theta_{\text{rad}}^2 \qquad M_{\text{viento}} = P \cdot A_v \cdot Z_v \cdot \cos^2\theta")
        c1, c2, c3, c4 = st.columns(4)
        p_v = c1.number_input("Presión viento P (Tm/m²):", 0.001, 0.200, 0.0514, 0.001, format="%.4f", key="t12_p")
        a_v = c2.number_input("Área vélica lateral Av (m²):", 10.0, 20000.0, 980.0, 10.0, key="t12_av")
        z_v = c3.number_input("Brazo viento Zv (m):", 0.5, 50.0, 8.20, 0.1, key="t12_zv")
        desp_v = c4.number_input("Desplazamiento Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t12_d")
        mom_v = p_v * a_v * z_v
        m1, m2 = st.columns(2)
        m1.metric("(12.4) Par Escorante Viento (0°)", f"{mom_v:,.2f} Tm·m")
        m2.metric("Brazo Escorante lw1", f"{mom_v / desp_v:.4f} m")
