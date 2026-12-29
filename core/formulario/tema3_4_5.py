import math
import streamlit as st

def render_tema_3_4_5():
    st.markdown("### Temas 3, 4 y 5 — Integración (Trapecios / Simpson), Arqueo IMO 69 y Francobordo")
    st.caption("Fórmulas de integración numérica (Cap. 3), Convenio Arqueo IMO 1969 (Cap. 4) y Líneas de Carga (Cap. 5)")

    with st.expander("Fórmulas (3.3) y (3.4) — Integración Aproximada: Regla de Trapecios y 1ª Regla de Simpson", expanded=True):
        st.latex(r"S_{\text{Trap}} = h \left(\frac{y_0}{2} + y_1 + y_2 + \dots + \frac{y_n}{2}\right) \qquad S_{\text{Simp}} = \frac{h}{3} \left(y_0 + 4y_1 + 2y_2 + 4y_3 + \dots + y_n\right)")
        c1, c2 = st.columns([1, 2])
        h = c1.number_input("Intervalo común h (m):", 0.01, 100.0, 11.0, 0.1, key="t3_h")
        ords_txt = c2.text_input("Ordenadas y0, y1, y2... separadas por comas (para Simpson, número impar de ordenadas):", "0.0, 3.2, 6.8, 8.5, 8.65, 8.65, 8.4, 6.1, 2.5, 0.4, 0.0", key="t3_ords")
        try:
            ys = [float(x.strip()) for x in ords_txt.split(",") if x.strip()]
            n = len(ys) - 1
            if n >= 1:
                s_trap = h * (0.5 * ys[0] + sum(ys[1:-1]) + 0.5 * ys[-1])
                m1, m2 = st.columns(2)
                m1.metric("(3.3) Área Semi-manga (Trapecios)", f"{s_trap:,.3f} m²", f"Total (×2): {2*s_trap:,.3f} m²")
                if n >= 2 and n % 2 == 0:
                    pesos = [1] + [4 if i % 2 == 1 else 2 for i in range(1, n)] + [1]
                    s_simp = (h / 3.0) * sum(p * y for p, y in zip(pesos, ys))
                    m2.metric("(3.4) Área Semi-manga (1ª Simpson)", f"{s_simp:,.3f} m²", f"Total (×2): {2*s_simp:,.3f} m²")
                else:
                    m2.warning("Para 1ª Regla de Simpson introduce un número IMPAR de ordenadas (n par).")
        except ValueError:
            st.error("Revisa que todas las ordenadas sean números separados por comas.")

    with st.expander("Fórmulas (4.1) a (4.4) — Convenio Internacional de Arqueo IMO 1969 (GT y NT)"):
        st.latex(r"GT = K_1 \cdot V \quad (K_1 = 0,2 + 0,02 \log_{10} V) \qquad NT = K_2 \cdot V_c \left(\frac{4d}{3D}\right)^2 + K_3 \left(N_1 + \frac{N_2}{10}\right)")
        c1, c2, c3 = st.columns(3)
        v_tot = c1.number_input("Volumen total espacios cerrados V (m³):", 10.0, 1e6, 9500.0, 50.0, key="t4_v")
        v_c = c2.number_input("Volumen espacios de carga Vc (m³):", 0.0, 1e6, 6200.0, 50.0, key="t4_vc")
        d_cal = c3.number_input("Calado de trazado d (m):", 0.5, 40.0, 5.80, 0.05, key="t4_d")
        c4, c5, c6 = st.columns(3)
        D_pun = c4.number_input("Puntal de trazado D (m):", 0.5, 50.0, 8.90, 0.05, key="t4_D")
        n1 = c5.number_input("Pasajeros camarote ≤8 lit. (N1):", 0, 5000, 0, 1, key="t4_n1")
        n2 = c6.number_input("Demás pasajeros (N2):", 0, 5000, 0, 1, key="t4_n2")

        k1 = 0.2 + 0.02 * math.log10(v_tot)
        gt = k1 * v_tot
        k2 = 0.2 + 0.02 * math.log10(max(v_c, 1.0))
        k3 = 1.25 * ((gt + 10000.0) / 10000.0)
        factor_d = min((4.0 * d_cal) / (3.0 * D_pun), 1.0) ** 2
        # Límites de la p. 87: el término de la carga no baja de 0,25 GT, NT no baja de 0,30 GT
        # y con menos de 13 pasajeros no se cuentan
        pasaje = k3 * (n1 + n2 / 10.0) if n1 + n2 >= 13 else 0.0
        nt = max(max(k2 * v_c * factor_d, 0.25 * gt) + pasaje, 0.30 * gt)
        r1, r2 = st.columns(2)
        r1.metric("Arqueo Bruto (GT)", f"{int(gt):,}", f"K1 = {k1:.5f}")
        r2.metric("Arqueo Neto (NT)", f"{int(nt):,}", f"K2 = {k2:.5f} | K3 = {k3:.4f}")

    with st.expander("Fórmulas (5.1) a (5.4) — Líneas de Máxima Carga (PAD, T, I, ANI)"):
        st.latex(r"PAD = \frac{\Delta}{40 \cdot T_c} \ (\text{cm}) \qquad \Delta C_{T/I} = \frac{C_v}{48} \qquad C_{ANI} = C_I - 0,05\text{ m}")
        c1, c2, c3 = st.columns(3)
        cv = c1.number_input("Calado de Verano Cv (m):", 0.5, 30.0, 5.80, 0.01, key="t5_cv")
        desp = c2.number_input("Desplazamiento Verano Δ (Tm):", 10.0, 5e5, 8200.0, 10.0, key="t5_desp")
        tc = c3.number_input("Tc Verano (Tm/cm):", 0.5, 200.0, 15.79, 0.01, key="t5_tc")
        pad_m = (desp / (40.0 * tc)) / 100.0
        d_ti = cv / 48.0
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Dulce (D)", f"{cv + pad_m:.3f} m", f"PAD: +{pad_m*100:.1f} cm")
        m2.metric("Tropical (T)", f"{cv + d_ti:.3f} m", f"+{d_ti*100:.1f} cm")
        m3.metric("Invierno (I)", f"{cv - d_ti:.3f} m", f"-{d_ti*100:.1f} cm")
        m4.metric("Atl. Norte Inv. (ANI)", f"{cv - d_ti - 0.05:.3f} m")
