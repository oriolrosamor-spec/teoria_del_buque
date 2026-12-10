import math
import streamlit as st

def render_despejes_inversos():
    st.markdown("### Despejes Inversos de Examen (Cálculo de Pesos, Distancias y Volúmenes)")
    st.caption("Resuelve la incógnita inversa a partir de un resultado objetivo (escora, asiento, calado o coeficiente).")

    with st.expander("1. Despejar Peso (p) o Traslado Transversal (dy) para una Escora Objetivo (θ)", expanded=True):
        st.latex(r"p \cdot d_y = \Delta \cdot GM \cdot \tan\theta \implies p = \frac{\Delta \cdot GM \cdot \tan\theta}{d_y} \quad | \quad d_y = \frac{\Delta \cdot GM \cdot \tan\theta}{p}")
        c1, c2, c3 = st.columns(3)
        desp = c1.number_input("Desplazamiento Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="inv_esc_d")
        gm = c2.number_input("Altura metacéntrica GM (m):", 0.01, 20.0, 1.10, 0.01, key="inv_esc_gm")
        ang = c3.number_input("Escora objetivo θ (°):", 0.1, 45.0, 4.5, 0.1, key="inv_esc_ang")

        mom_req = desp * gm * math.tan(math.radians(ang))
        c4, c5 = st.columns(2)
        dy_conocido = c4.number_input("Si conoces la distancia dy (m), calcula peso p:", 0.1, 50.0, 12.0, 0.5, key="inv_esc_dy")
        p_conocido = c5.number_input("Si conoces el peso p (Tm), calcula traslado dy:", 0.1, 5000.0, 65.0, 1.0, key="inv_esc_p")

        m1, m2, m3 = st.columns(3)
        m1.metric("Momento Escorante Necesario", f"{mom_req:,.2f} Tm·m")
        m2.metric("Peso p necesario", f"{mom_req / dy_conocido:,.2f} Tm")
        m3.metric("Distancia dy necesaria", f"{mom_req / p_conocido:.3f} m")

    with st.expander("2. Despejar Peso (p) o Distancia Longitudinal (dx) para una Alteración Objetivo (a)"):
        st.latex(r"p \cdot d_x = a_{\text{cm}} \cdot M_u \implies p = \frac{a_{\text{cm}} \cdot M_u}{d_x} \quad | \quad d_x = \frac{a_{\text{cm}} \cdot M_u}{p}")
        c1, c2 = st.columns(2)
        mu = c1.number_input("Momento Unitario Mu (Tm·m/cm):", 1.0, 2000.0, 110.2, 0.1, key="inv_alt_mu")
        alt_cm = c2.number_input("Alteración deseada a (cm) [+Apopante / -Aproante]:", -500.0, 500.0, 25.0, 1.0, key="inv_alt_a")

        mom_l_req = alt_cm * mu
        c3, c4 = st.columns(2)
        dx_con = c3.number_input("Si conoces distancia dx (m), calcula peso p:", -150.0, 150.0, 35.0, 1.0, key="inv_alt_dx")
        p_con = c4.number_input("Si conoces peso p (Tm), calcula distancia dx:", 0.1, 5000.0, 80.0, 1.0, key="inv_alt_p")

        r1, r2, r3 = st.columns(3)
        r1.metric("Momento Longitudinal Req.", f"{mom_l_req:,.1f} Tm·m")
        r2.metric("Peso p necesario", f"{mom_l_req / dx_con:,.2f} Tm" if abs(dx_con) > 0.01 else "—")
        r3.metric("Distancia dx necesaria", f"{mom_l_req / p_con:+.2f} m")

    with st.expander("3. Despejar Volumen de Carena (∇) o Calado (C) desde Coeficiente de Bloque (δ)"):
        st.latex(r"\nabla = \delta \cdot E \cdot M \cdot C \qquad C = \frac{\nabla}{\delta \cdot E \cdot M}")
        c1, c2, c3, c4 = st.columns(4)
        delta = c1.number_input("Coeficiente de bloque δ:", 0.30, 0.95, 0.725, 0.005, format="%.3f", key="inv_cb_d")
        e = c2.number_input("Eslora E (m):", 1.0, 500.0, 110.0, 0.1, key="inv_cb_e")
        m = c3.number_input("Manga M (m):", 1.0, 100.0, 17.30, 0.1, key="inv_cb_m")
        c_o_v = c4.number_input("Calado C (m) [para hallar ∇]:", 0.5, 30.0, 5.80, 0.05, key="inv_cb_c")
        vol_calc = delta * e * m * c_o_v
        st.metric("Volumen Carena Despejado (∇)", f"{vol_calc:,.2f} m³", f"Despl. Salada: {vol_calc * 1.025:,.1f} Tm")
