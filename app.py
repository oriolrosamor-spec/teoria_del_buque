from core.libro_online import renderizar_libro_online
from core.abaco_hidrostatico import renderizar_abaco_hidrostatico
from core.informes import renderizar_exportador_sidebar
from core.formulario import renderizar_tab_formulario
from core.densidad_rio import renderizar_tab_densidad_rio
from core.escora_svg import renderizar_vista_frontal_svg
from core.tanques_svg import renderizar_tanques_svg
from core.buque_svg import renderizar_buque_svg
import math
from core.tanques_vis import dibujar_perfil_y_planta_tanques
import os
import pandas as pd
import streamlit as st
from core.calados import cargar_hidrostaticas, interpolar_ch, calcular_asiento_y_cm
from core.estabilidad import calcular_calados_desde_carga, calcular_curva_gz, evaluar_criterio_imo
from core.graficos import dibujar_buque_flotando, dibujar_curvas_hidrostaticas, dibujar_curvas_kn_apendice, dibujar_curva_gz

st.markdown("""
<style>
@import url('https://googleapis.com');

html, body, [class*="css"], .stApp, button, input, select, textarea, label, p, h1, h2, h3, h4, span, div {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
}
[data-testid="stMetricValue"], code, pre {
    font-family: 'JetBrains Mono', monospace !important;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Teoría del Buque - Joan Olivella Puig", layout="wide")

st.markdown("""
<style>
    [data-testid="stSidebar"] { background-color: #414B50; }
    [data-testid="stSidebar"] * { color: #FFFFFF !important; }
    [data-testid="stSidebar"] input, [data-testid="stSidebar"] div[data-baseweb="select"] * { color: #2C3539 !important; }
    header[data-testid="stHeader"] { border-top: 5px solid #0086C3; }
    [data-testid="stMetricValue"] {
        font-size: 1.30rem !important;
        color: #0086C3 !important;
        white-space: nowrap !important;
        overflow: visible !important;
    }
    [data-testid="stMetricLabel"] {
        font-size: 0.85rem !important;
        color: #414B50 !important;
        font-weight: 600 !important;
    }
    div[data-testid="metric-container"] {
        background-color: #F7F9FA;
        border-left: 4px solid #0086C3;
        padding: 10px 14px;
        border-radius: 4px;
    }
</style>
""", unsafe_allow_html=True)

ruta_logo = None
if ruta_logo:
    st.sidebar.image(ruta_logo, width='stretch')
else:
    st.sidebar.markdown("### POLITEXT / NÁUTICA")

st.sidebar.markdown("---")
st.sidebar.subheader("Buque de Referencia (Apéndice I)")
modo_vista = st.sidebar.radio(
    "Navegación:",
    ["Suite de Cálculo y Formulario", "Libro Online (Manual Teórico)"],
    label_visibility="collapsed",
    key="nav_libro_sidebar"
)
st.sidebar.markdown("---")
buque = st.sidebar.selectbox("Selecciona embarcación:", ["Buque Sirius", "Buque Echo"])

if buque == "Buque Sirius":
    df_ch = cargar_hidrostaticas("data/sirius_ch.csv")
    df_kn = pd.read_csv("data/sirius_kn.csv")
    df_tanques = pd.read_csv("data/sirius_tanques.csv")
    epp, manga, puntal, c_verano = 50.90, 9.50, 5.35, 4.20
else:
    df_ch = cargar_hidrostaticas("data/echo_ch.csv")
    df_kn = pd.read_csv("data/echo_kn.csv")
    df_tanques = pd.read_csv("data/echo_tanques.csv")
    epp, manga, puntal, c_verano = 110.00, 17.30, 8.90, 5.80

st.sidebar.markdown(f"""
**Características Principales:**
* **Epp:** {epp:.2f} m
* **Manga:** {manga:.2f} m
* **Puntal:** {puntal:.2f} m
* **Calado Verano:** {c_verano:.2f} m
""")

st.markdown("""
<div style="text-align: center; margin-bottom: 0.4rem;">
  <h1 style="margin: 0; font-size: 2.45rem; font-weight: 800; line-height: 1.15; letter-spacing: 0.04em; text-transform: uppercase; color: #1E2428;">TEORÍA DEL BUQUE</h1>
  <h2 style="margin: 0.2rem 0 0 0; font-size: 1.35rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #0086C3;">FLOTABILIDAD Y ESTABILIDAD</h2>
</div>
""", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #64748B; font-size: 0.9rem; margin-bottom: 1.2rem;'>Basado en la obra de Joan Olivella Puig (Edicions UPC) | Apéndice I</p>", unsafe_allow_html=True)

if modo_vista == "Libro Online (Manual Teórico)":
    renderizar_libro_online()
else:
    tab_planos, tab_formas, tab_abaco, tab2, tab3, tab4, tab5 = st.tabs([
        "Disposición General",
        "Plano de Formas",
        "Curvas Hidrostáticas",
        "Simulador de Calados y Asientos",
        "Condición de Carga, Calados Finales y Curva GZ",
        "Permiso de Río y Densidad",
        "Formulario"
    ])

    with tab_planos:
        if "Echo" in buque:
            from core.plano_echo import render_plano_echo
            render_plano_echo()
        else:
            st.info(f"Has seleccionado **{buque}**. El plano interactivo apaisado completo está disponible al seleccionar **Buque Echo (Tipo «E»)** en el menú de la izquierda.")

    with tab_formas:
        from core.plano_formas_graf import render_plano_formas_completo
        render_plano_formas_completo(buque)

    with tab_abaco:
        if "Echo" in buque:
            from core.curvas_echo_a3 import render_curvas_echo_a3
            render_curvas_echo_a3()
        renderizar_abaco_hidrostatico(buque, df_ch, c_verano)

    with tab2:
        st.subheader(f"Simulación de Flotación por Calados Leídos — {buque}")
        c_in1, c_in2, m1, m2, m3, m4 = st.columns((1.1, 1.1, 1, 1, 1, 1.1))
        with c_in1:
            cpp = st.number_input("Calado Popa (Cpp) [m]:", min_value=1.0, max_value=puntal, value=round(c_verano + 0.25, 2), step=0.05)
        with c_in2:
            cpr = st.number_input("Calado Proa (Cpr) [m]:", min_value=1.0, max_value=puntal, value=round(c_verano - 0.25, 2), step=0.05)

        cpm_aprox = (cpp + cpr) / 2.0
        interp_asiento = interpolar_ch(df_ch, cpm_aprox)
        res_calados = calcular_asiento_y_cm(cpp, cpr, epp, interp_asiento["XF"])

        m1.metric("Asiento (A)", f"{res_calados['Asiento']:+.3f} m")
        m2.metric("Corrección CA", f"{res_calados['CA']:+.3f} m")
        m3.metric("Calado Cm", f"{res_calados['Cm']:.3f} m")
        m4.metric("Desplazamiento", f"{interp_asiento['Despl']:,.1f} Tm")

        st.write("")
        renderizar_buque_svg(
            buque, cpp, cpr, epp, puntal,
            interp_asiento["XF"], interp_asiento["KC"]
        )

    with tab3:
        st.subheader(f"Cuadro de Momentos, Calados Finales (Mu) y Estabilidad GZ — {buque}")
        st.markdown("Edita los pesos en **Peso_Actual_Tm** para calcular automáticamente los calados finales y la curva GZ:")

        df_sim = df_tanques.copy()
        df_sim["Peso_Actual_Tm"] = df_sim.apply(lambda r: 0.0 if r["Tipo"] == "Lastre" else r["Peso_Max_Tm"], axis=1)

        df_editado = st.data_editor(
            df_sim[["Compartimento", "Tipo", "Peso_Max_Tm", "Peso_Actual_Tm", "KG_m", "XG_m", "YG_m", "FSM_max"]],
            disabled=["Compartimento", "Tipo", "Peso_Max_Tm", "KG_m", "XG_m", "YG_m", "FSM_max"],
            width='stretch',
            hide_index=True,
            height=260
        )

        # 1. Cuadro de Momentos
        despl_total = df_editado["Peso_Actual_Tm"].sum()
        mom_vertical = (df_editado["Peso_Actual_Tm"] * df_editado["KG_m"]).sum()
        mom_long = (df_editado["Peso_Actual_Tm"] * df_editado["XG_m"]).sum()

        # Superficies libres (solo tanques parcialmente llenos: 0 < Peso < Peso_Max)
        parciales = df_editado[(df_editado["Peso_Actual_Tm"] > 0) & (df_editado["Peso_Actual_Tm"] < df_editado["Peso_Max_Tm"])]
        suma_fsm = parciales["FSM_max"].sum()
        ggv = suma_fsm / despl_total if despl_total > 0 else 0.0

        kg_sin_corr = mom_vertical / despl_total if despl_total > 0 else 0.0
        kg_corr = kg_sin_corr + ggv
        xg_final = mom_long / despl_total if despl_total > 0 else 0.0

        # 2. Calados finales con Mu y Asiento
        res_final = calcular_calados_desde_carga(despl_total, xg_final, df_ch, epp)
        gm_corr = res_final["KMT"] - kg_corr

        st.markdown("#### 1. Resultados de Flotabilidad y Calados Finales (vía Mu)")
        k1, k2, k3, k4, k5 = st.columns(5)
        k1.metric("Desplazamiento (Δ)", f"{despl_total:,.1f} Tm")
        k2.metric("Calado Popa (Cpp)", f"{res_final['Cpp']:.3f} m")
        k3.metric("Calado Proa (Cpr)", f"{res_final['Cpr']:.3f} m")
        k4.metric("Asiento Final (A)", f"{res_final['Asiento']:+.3f} m")
        k5.metric("Mu Interpolado", f"{res_final['Mu']:.2f}")

        st.write("")
        g1, g2, g3, g4 = st.columns(4)
        g1.metric("KG Sólido", f"{kg_sin_corr:.3f} m")
        g2.metric("Corrección Sup. Libres (GGv)", f"+{ggv:.3f} m")
        g3.metric("KG Corregido", f"{kg_corr:.3f} m")
        g4.metric("GM Corregido", f"{gm_corr:.3f} m")

        # Cálculo de Escora Transversal por asimetría de tanques (Cap. 10)
        mom_transv = (df_editado["Peso_Actual_Tm"] * df_editado["YG_m"]).sum()
        yg_final = mom_transv / despl_total if despl_total > 0 else 0.0
        escora_deg = math.degrees(math.atan(yg_final / gm_corr)) if gm_corr > 0 else 0.0
        banda = "Estribor (Er)" if escora_deg > 0.01 else ("Babor (Br)" if escora_deg < -0.01 else "Adrizado")
        col_eq1, col_eq2 = st.columns((1.1, 1.35))
        with col_eq1:
            st.info(f"**Equilibrio Transversal (Vista desde Proa):**\n\n* **Posición ℄G:** {yg_final:+.3f} m\n* **GM Corregido:** {gm_corr:.3f} m\n* **Escora resultante:** {abs(escora_deg):.2f}° a **{banda}**")
        with col_eq2:
            renderizar_vista_frontal_svg(buque, escora_deg, gm_corr, yg_final)

        renderizar_tanques_svg(
            buque, df_editado, res_final["Cpp"], res_final["Cpr"], epp, manga, puntal, kg_corr
        )

        # 3. Curva de Estabilidad Estática GZ y Criterio IMO
        st.markdown("#### 2. Curva de Estabilidad Estática (GZ) y Criterio IMO (Cap. 12)")
        df_gz = calcular_curva_gz(despl_total, kg_corr, df_kn)
        criterio = evaluar_criterio_imo(df_gz, gm_corr)

        col_gz_graf, col_gz_imo = st.columns([1.4, 1])
        with col_gz_graf:
            fig_gz = dibujar_curva_gz(df_gz, buque, gm_corr)
            st.plotly_chart(fig_gz, use_container_width=True, config={'displayModeBar': True})

        with col_gz_imo:
            st.markdown("**Verificación Criterios IMO (Buques < 100 m / General):**")
            tabla_imo = pd.DataFrame({
                "Criterio IMO": [
                    "Área bajo GZ (0° - 30°) ≥ 0,055 m·rad",
                    "Área bajo GZ (0° - 40°) ≥ 0,090 m·rad",
                    "Área bajo GZ (30° - 40°) ≥ 0,030 m·rad",
                    "Brazo GZ máximo ≥ 0,20 m (en θ ≥ 25°)",
                    "Altura Metacéntrica GM₀ ≥ 0,15 m"
                ],
                "Valor Calculado": [
                    f"{criterio['Area_0_30']:.4f} m·rad",
                    f"{criterio['Area_0_40']:.4f} m·rad",
                    f"{criterio['Area_30_40']:.4f} m·rad",
                    f"{criterio['GZ_max']:.3f} m (a {criterio['Ang_GZ_max']:.1f}°)",
                    f"{criterio['GM_corr']:.3f} m"
                ],
                "Estado": [
                    "CUMPLE" if criterio["Cumple_0_30"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_0_40"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_30_40"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_GZ_max"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_GM"] else "NO CUMPLE"
                ]
            })
            st.dataframe(tabla_imo, width='stretch', hide_index=True)
            st.markdown("**Tabla de Brazos GZ Calculados:**")
            st.dataframe(df_gz[["Escora_deg", "KN_m", "GZ_m"]], width='stretch', hide_index=True, height=200)


    with tab4:
        renderizar_tab_densidad_rio(buque, df_ch, c_verano)

    with tab5:
        renderizar_tab_formulario()

    renderizar_exportador_sidebar(buque, epp, manga, puntal, c_verano, df_ch, df_tanques)
