import streamlit as st

def render_tema_8_9():
    st.markdown("### Temas 8 y 9 — Isocarenas y Centro de Carena")
    st.caption("Fórmulas (8.1) a (8.9) y (9.1) a (9.12) — Joan Olivella Puig")

    with st.expander("Fórmulas (9.6) a (9.12) — Variación del Centro de Carena (KC y XC)", expanded=True):
        st.latex(r"\delta KC = \frac{\delta \nabla}{\nabla} (C - KC) \qquad \delta XC = \frac{\delta \nabla}{\nabla} (\otimes F - XC)")
        c1, c2, c3, c4 = st.columns(4)
        vol = c1.number_input("Volumen carena ∇ (m³):", 10.0, 1e6, 8000.0, 10.0, key="t9_v")
        d_vol = c2.number_input("Incremento δ∇ (m³):", -5000.0, 5000.0, 250.0, 10.0, key="t9_dv")
        cal = c3.number_input("Calado C (m):", 0.1, 40.0, 5.80, 0.05, key="t9_c")
        kc_i = c4.number_input("KC inicial (m):", 0.1, 30.0, 3.12, 0.01, key="t9_kc")
        dkc = (d_vol / vol) * (cal - kc_i)
        m1, m2 = st.columns(2)
        m1.metric("(9.9) Variación δKC", f"{dkc:+.4f} m")
        m2.metric("Nuevo KC final", f"{kc_i + dkc:.4f} m")
