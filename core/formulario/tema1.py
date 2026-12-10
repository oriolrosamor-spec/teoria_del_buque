import math
import streamlit as st

def render_tema_1():
    st.markdown("### Tema 1 — Definiciones, Calados y Coeficientes de Formas")
    st.caption("Fórmulas (1.1) a (1.20) — Joan Olivella Puig")

    with st.expander("Fórmula (1.1) — Coeficiente de flotabilidad", expanded=True):
        st.latex(r"\text{Coef. flotabilidad} = \frac{\text{Obra muerta}}{\text{Obra viva}}")
        c1, c2, c3 = st.columns(3)
        om = c1.number_input("Obra muerta (m³):", 0.0, 1e6, 4500.0, 10.0, key="t1_1_om")
        ov = c2.number_input("Obra viva / Carena (m³):", 0.1, 1e6, 8000.0, 10.0, key="t1_1_ov")
        c3.metric("Coef. Flotabilidad", f"{om / ov:.4f}")

    with st.expander("Fórmulas (1.2) a (1.6) — Desplazamiento (Δ) y Factor de Estiba (FE)"):
        st.latex(r"\Delta = \nabla \cdot \gamma \quad | \quad \Delta_{LT,sal} = \frac{\nabla}{35} \quad | \quad \Delta_{LT,dul} = \frac{\nabla}{35,84} \quad | \quad \gamma = \frac{1}{FE \ (\text{m}^3/\text{Tm})}")
        c1, c2, c3, c4 = st.columns(4)
        vol = c1.number_input("Volumen ∇ (m³):", 0.0, 1e6, 8000.0, 10.0, key="t1_2_v")
        dens = c2.number_input("Densidad γ (Tm/m³):", 0.5, 1.5, 1.025, 0.001, format="%.3f", key="t1_2_g")
        c3.metric("(1.2) Desplazamiento Δ", f"{vol * dens:,.2f} Tm")
        c4.metric("(1.6) FE Métrico", f"{1.0 / dens:.4f} m³/Tm", f"{(1.0 / dens) * 35.84:.2f} ft³/LT")

    with st.expander("Fórmulas (1.7) a (1.11) — Asiento (A), Alteración (a) y Calado en el Medio (Cpm)"):
        st.latex(r"A = C_{pp} - C_{pr} \qquad a = A_f - A_i \qquad C_{pm} = \frac{C_{pp} + C_{pr}}{2}")
        c1, c2, c3, c4 = st.columns(4)
        cpp_i = c1.number_input("Cpp inicial (m):", 0.0, 30.0, 5.90, 0.01, key="t1_7_1")
        cpr_i = c2.number_input("Cpr inicial (m):", 0.0, 30.0, 5.50, 0.01, key="t1_7_2")
        cpp_f = c3.number_input("Cpp final (m):", 0.0, 30.0, 6.10, 0.01, key="t1_7_3")
        cpr_f = c4.number_input("Cpr final (m):", 0.0, 30.0, 5.80, 0.01, key="t1_7_4")
        ai, af = cpp_i - cpr_i, cpp_f - cpr_f
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("(1.9) Asiento Ai", f"{ai:+.3f} m")
        m2.metric("(1.10) Asiento Af", f"{af:+.3f} m")
        m3.metric("(1.8) Alteración a", f"{af - ai:+.3f} m")
        m4.metric("(1.11) Cpm Final", f"{(cpp_f + cpr_f)/2:.3f} m")

    with st.expander("Fórmulas (1.12) a (1.19) — Coeficientes de Afinamiento (δ, α, β, φ, φpopa, φproa, φv)"):
        st.latex(r"\delta = \frac{\nabla}{E \cdot M \cdot C} \quad \alpha = \frac{S_F}{E \cdot M} \quad \beta = \frac{S_m}{M \cdot C} \quad \varphi = \frac{\nabla}{S_m \cdot E} = \frac{\delta}{\beta} \quad \varphi_v = \frac{\nabla}{S_F \cdot C}")
        c1, c2, c3 = st.columns(3)
        e = c1.number_input("Eslora E (m):", 1.0, 500.0, 110.0, 0.1, key="t1_12_e")
        m = c2.number_input("Manga M (m):", 1.0, 100.0, 17.3, 0.1, key="t1_12_m")
        c = c3.number_input("Calado C (m):", 0.1, 40.0, 5.8, 0.05, key="t1_12_c")
        c4, c5, c6 = st.columns(3)
        vol = c4.number_input("Volumen ∇ (m³):", 1.0, 1e6, 8000.0, 10.0, key="t1_12_v")
        sf = c5.number_input("Sup. Flotación SF (m²):", 1.0, 50000.0, 1555.0, 5.0, key="t1_12_sf")
        sm = c6.number_input("Sup. Maestra Sm (m²):", 1.0, 5000.0, 96.5, 0.5, key="t1_12_sm")
        r1, r2, r3, r4, r5 = st.columns(5)
        r1.metric("(1.12) Bloque δ", f"{vol / (e*m*c):.4f}")
        r2.metric("(1.13) Superf. α", f"{sf / (e*m):.4f}")
        r3.metric("(1.14) Maestra β", f"{sm / (m*c):.4f}")
        r4.metric("(1.15) Prism. φ", f"{vol / (sm*e):.4f}")
        r5.metric("(1.19) Prism. V. φv", f"{vol / (sf*c):.4f}")

    with st.expander("Fórmula (1.20) — Astilla Muerta"):
        st.latex(r"\tan \alpha = \frac{a}{M / 2}")
        c1, c2, c3 = st.columns(3)
        am = c1.number_input("Astilla muerta a (m):", 0.0, 5.0, 0.15, 0.01, key="t1_20_a")
        m_am = c2.number_input("Manga M (m):", 0.1, 100.0, 17.3, 0.1, key="t1_20_m")
        c3.metric("Ángulo α", f"{math.degrees(math.atan(am / (m_am/2.0))):.2f}°", f"tan α = {am / (m_am/2.0):.5f}")
