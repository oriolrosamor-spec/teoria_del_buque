import math
import streamlit as st

def render_tema_13():
    st.markdown("### Tema 13 — Carga, Descarga, Traslado de Pesos, Puntos Indiferentes y Grano")
    st.caption("Fórmulas (13.1) a (13.8) — Joan Olivella Puig")

    with st.expander("Fórmula (13.6) — Reparto de Carga (P) entre Dos Bodegas", expanded=True):
        st.latex(r"p_1 + p_2 = P \qquad p_1 \cdot x_1 + p_2 \cdot x_2 = M_{\text{long,req}}")
        c1, c2, c3, c4 = st.columns(4)
        p_tot = c1.number_input("Peso total a embarcar P (Tm):", 1.0, 10000.0, 600.0, 10.0, key="t13_6_p")
        x1 = c2.number_input("Posición Bodega 1 x1 (+Pp / -Pr) [m]:", -100.0, 100.0, -28.5, 0.5, key="t13_6_x1")
        x2 = c3.number_input("Posición Bodega 2 x2 (+Pp / -Pr) [m]:", -100.0, 100.0, 24.0, 0.5, key="t13_6_x2")
        m_req = c4.number_input("Momento long. requerido (Tm·m):", -200000.0, 200000.0, -2500.0, 50.0, key="t13_6_m")
        if abs(x1 - x2) > 0.001:
            p1 = (m_req - p_tot * x2) / (x1 - x2)
            p2 = p_tot - p1
            m1, m2 = st.columns(2)
            m1.metric("Cargar en Bodega 1 (p1)", f"{p1:,.2f} Tm")
            m2.metric("Cargar en Bodega 2 (p2)", f"{p2:,.2f} Tm")

    with st.expander("Fórmulas (13.7.1) y (13.7.2) — Puntos Indiferentes y Toneladas en Cabeza"):
        st.latex(r"d_{\text{indif,pp}} = \frac{M_u \cdot E_{pp}}{T_c \cdot (\frac{E}{2} - \otimes F)} \qquad d_{\text{indif,pr}} = \frac{M_u \cdot E_{pp}}{T_c \cdot (\frac{E}{2} + \otimes F)}")
        c1, c2, c3, c4 = st.columns(4)
        mu = c1.number_input("Momento Unitario Mu (Tm·m/cm):", 1.0, 2000.0, 110.2, 0.1, key="t13_7_mu")
        tc = c2.number_input("Tc (Tm/cm):", 0.5, 200.0, 15.94, 0.01, key="t13_7_tc")
        epp = c3.number_input("Epp (m):", 1.0, 500.0, 110.0, 0.1, key="t13_7_epp")
        xf = c4.number_input("⊗F (+Popa / -Proa) [m]:", -50.0, 50.0, 1.22, 0.01, key="t13_7_xf")

        dist_pp_f, dist_pr_f = (epp / 2.0) - xf, (epp / 2.0) + xf
        d_ind_pp = (mu * epp) / (tc * dist_pp_f)
        d_ind_pr = (mu * epp) / (tc * dist_pr_f)
        ton_cab_pp = 1.0 / ((1.0 / tc) + (dist_pp_f ** 2) / (mu * epp))
        ton_cab_pr = 1.0 / ((1.0 / tc) + (dist_pr_f ** 2) / (mu * epp))

        r1, r2, r3, r4 = st.columns(4)
        r1.metric("Punto Indif. Popa", f"{-d_ind_pp:+.2f} m desde F")
        r2.metric("Punto Indif. Proa", f"{+d_ind_pr:+.2f} m desde F")
        r3.metric("Ton. Cabeza Popa", f"{ton_cab_pp:.2f} Tm/cm")
        r4.metric("Ton. Cabeza Proa", f"{ton_cab_pr:.2f} Tm/cm")

    with st.expander("Fórmulas (13.8.4) a (13.8.6) — Carga de Grano a Granel"):
        st.latex(r"\lambda_0 = \frac{M_{\text{vol}}}{\Delta \cdot FE} \qquad \tan\theta_{\text{grano}} = \frac{M_{\text{vol}}}{\Delta \cdot FE \cdot GM_0}")
        c1, c2, c3, c4 = st.columns(4)
        m_vol = c1.number_input("Mvol escorante (m⁴):", 0.0, 50000.0, 1850.0, 10.0, key="t13_8_mv")
        fe = c2.number_input("FE grano (m³/Tm):", 0.5, 5.0, 1.35, 0.01, key="t13_8_fe")
        desp_gr = c3.number_input("Desplazamiento Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t13_8_d")
        gm_gr = c4.number_input("GM inicial (m):", 0.1, 20.0, 1.25, 0.01, key="t13_8_gm")
        mom_esc_gr = m_vol / fe
        brazo_l0 = mom_esc_gr / desp_gr
        ang_gr = math.degrees(math.atan(brazo_l0 / gm_gr))
        m1, m2, m3 = st.columns(3)
        m1.metric("Momento Escorante", f"{mom_esc_gr:,.1f} Tm·m")
        m2.metric("Brazo λ0 (0°)", f"{brazo_l0:.4f} m")
        m3.metric("Escora Estática θ", f"{ang_gr:.2f}°", "Límite IMO ≤ 12°")
