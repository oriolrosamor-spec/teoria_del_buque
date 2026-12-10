import math
import streamlit as st

def render_tema_10():
    st.markdown("### Tema 10 — Estabilidad Inicial Transversal y Longitudinal")
    st.caption("Fórmulas (10.1) a (10.20) — BM, GM, Escora, Balance y Mu")

    with st.expander("Fórmulas (10.5), (10.6), (10.9) y (10.11) — BM, KM, GM, BML y GML", expanded=True):
        st.latex(r"BM = \frac{I_T}{\nabla} \qquad GM = KC + BM - KG \qquad BM_L = \frac{I_L}{\nabla} \qquad GM_L = KC + BM_L - KG")
        c1, c2, c3 = st.columns(3)
        vol = c1.number_input("Volumen ∇ (m³):", 10.0, 1e6, 8000.0, 10.0, key="t10_v")
        it = c2.number_input("Inercia Transv. IT (m⁴):", 10.0, 1e7, 34500.0, 100.0, key="t10_it")
        il = c3.number_input("Inercia Long. IL (m⁴):", 100.0, 1e9, 1280000.0, 1000.0, key="t10_il")
        c4, c5 = st.columns(2)
        kc = c4.number_input("KC (m):", 0.1, 30.0, 3.12, 0.01, key="t10_kc")
        kg = c5.number_input("KG (m):", 0.1, 40.0, 6.35, 0.01, key="t10_kg")
        bm, bml = it / vol, il / vol
        r1, r2, r3, r4 = st.columns(4)
        r1.metric("(10.5) BM", f"{bm:.3f} m")
        r2.metric("(10.6) GM", f"{kc + bm - kg:+.3f} m")
        r3.metric("(10.9) BML", f"{bml:.2f} m")
        r4.metric("(10.11) GML", f"{kc + bml - kg:.2f} m")

    with st.expander("Fórmulas (10.12) a (10.15) — Escora, Experiencia Estabilidad y Período Balance"):
        st.latex(r"\tan\theta = \frac{p \cdot d_y}{\Delta \cdot GM} \qquad GM_{\text{exp}} = \frac{p \cdot d}{\Delta \cdot \tan\theta} \qquad GM_{\text{bal}} = \left(\frac{2 k M}{T_b}\right)^2")
        c1, c2, c3 = st.columns(3)
        desp = c1.number_input("Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t10_13_d")
        gm_e = c2.number_input("GM (m):", 0.01, 20.0, 1.08, 0.01, key="t10_13_gm")
        mom_e = c3.number_input("Momento escorante p·dy (Tm·m):", -50000.0, 50000.0, 650.0, 10.0, key="t10_13_m")
        c4, c5, c6 = st.columns(3)
        tb = c4.number_input("Período doble balance Tb (s):", 1.0, 60.0, 13.5, 0.1, key="t10_15_tb")
        manga = c5.number_input("Manga M (m):", 1.0, 100.0, 17.30, 0.1, key="t10_15_m")
        k_bal = c6.number_input("Coef. k (0.38–0.44):", 0.30, 0.55, 0.40, 0.01, key="t10_15_k")
        m1, m2 = st.columns(2)
        m1.metric("(10.13) Escora θ", f"{math.degrees(math.atan(mom_e / (desp * gm_e))):+.2f}°")
        m2.metric("(10.15) GM por Balance", f"{((2.0 * k_bal * manga) / tb) ** 2:.3f} m")

    with st.expander("Fórmulas (10.18) a (10.20) — Momento Unitario (Mu) y Alteración"):
        st.latex(r"M_u = \frac{\Delta \cdot GM_L}{100 \cdot E_{pp}} \qquad a_{\text{cm}} = \frac{p \cdot d_x}{M_u}")
        c1, c2, c3, c4 = st.columns(4)
        desp_u = c1.number_input("Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t10_18_d")
        gml_u = c2.number_input("GML (m):", 1.0, 1000.0, 148.0, 1.0, key="t10_18_gml")
        epp_u = c3.number_input("Epp (m):", 1.0, 500.0, 110.0, 0.1, key="t10_18_epp")
        mom_l = c4.number_input("Momento long. p·dx (Tm·m):", -200000.0, 200000.0, 3500.0, 50.0, key="t10_18_ml")
        mu = (desp_u * gml_u) / (100.0 * epp_u)
        m1, m2 = st.columns(2)
        m1.metric("(10.18) Mu", f"{mu:.2f} Tm·m/cm")
        m2.metric("(10.19) Alteración a", f"{mom_l / mu:+.2f} cm")
