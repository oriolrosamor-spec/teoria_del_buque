import sys
from pathlib import Path

# Streamlit Cloud actualiza los archivos sin reiniciar: si core/ ha cambiado, se olvidan los módulos viejos
_version = max(f.stat().st_mtime_ns for f in (Path(__file__).parent / "core").rglob("*.py"))
if getattr(sys, "_version_core", None) != _version:
    for _nombre in [n for n in sys.modules if n == "core" or n.startswith("core.")]:
        sys.modules.pop(_nombre, None)
    sys._version_core = _version

from core.marco import MAESTRA, coma_decimal, titulo
from core.libro_online import renderizar_libro_online
from core.abaco_hidrostatico import renderizar_abaco_hidrostatico
from core.simulador_web import renderizar_lamina_curvas, renderizar_simulador
from core.informes import renderizar_exportador_sidebar
from core.formulario import renderizar_tab_formulario
from core.densidad_rio import renderizar_tab_densidad_rio
from core.escora_svg import renderizar_vista_frontal_svg
from core.tanques_svg import renderizar_tanques_svg
from core.buque_svg import renderizar_buque_svg
import base64
import math
from core.tanques_vis import dibujar_perfil_y_planta_tanques
import os
import pandas as pd
import streamlit as st
from core.calados import cargar_hidrostaticas, interpolar_ch, calcular_asiento_y_cm
from core.sonda import aplicar_sonda
from core.estabilidad import calcular_calados_desde_carga, CurvaGZ, evaluar_criterio_imo
from core.graficos import dibujar_buque_flotando, dibujar_curvas_hidrostaticas, dibujar_curvas_kn_apendice, dibujar_curva_gz

st.markdown("""
<style>
html, body, [class*="css"], .stApp, button, input, select, textarea, label, p, h1, h2, h3, h4, span, div {
    font-family: Maestra,'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
}
[data-testid="stMetricValue"], code, pre {
    font-family: 'JetBrains Mono', monospace !important;
}
[data-testid="stIconMaterial"] { font-family: 'Material Symbols Rounded' !important; }
</style>
""", unsafe_allow_html=True)
st.markdown(MAESTRA, unsafe_allow_html=True)

st.set_page_config(page_title="Teoría del Buque - Joan Olivella Puig", layout="wide")
coma_decimal()

st.markdown("""
<style>
    [data-testid="stSidebar"] { background-color: #414B50; }
    [data-testid="stSidebar"] * { color: #FFFFFF !important; }
    [data-testid="stSidebar"] [data-testid="stDownloadButton"] button { background-color: transparent; border: 1px solid #A9B4BA; }
    [data-testid="stSidebar"] [data-testid="stDownloadButton"] button:hover { background-color: #0086C3; border-color: #0086C3; }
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

# Portada del libro: en la barra lateral y, en el móvil, sobre el título
PORTADA = "data:image/jpeg;base64," + base64.b64encode(open("assets/portada_libro.jpg", "rb").read()).decode()
ALT_PORTADA = "Portada de Teoría del buque. Flotabilidad y estabilidad, de Joan Olivella Puig"
st.sidebar.markdown(f'<img src="{PORTADA}" alt="{ALT_PORTADA}" style="display:block;width:180px;margin:0 auto;border:1px solid #7B868C;">', unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.subheader("Buque de Referencia (Apéndice I)")
modo_vista = st.sidebar.radio(
    "Navegación:",
    ["Suite de Cálculo y Formulario", "Simulador de Calados", "Libro Online (Manual Teórico)"],
    label_visibility="collapsed",
    key="nav_libro_sidebar"
)
st.sidebar.markdown("---")

# El buque elegido se conserva al pasar por el simulador, que lleva su propio selector
st.session_state["buque_sel"] = st.session_state.get("buque_sel", "Buque Sirius")
if modo_vista == "Simulador de Calados":
    renderizar_simulador()
    st.stop()

buque = st.sidebar.selectbox("Selecciona embarcación:", ["Buque Sirius", "Buque Echo"], key="buque_sel")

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

st.markdown(f"""
<style>.portada-movil {{ display: none; }} @media (max-width: 767px) {{ .portada-movil {{ display: block; width: 150px; margin: 0 auto 1rem; }} }}</style>
<div style="text-align: center; margin-bottom: 0.4rem;">
  <img class="portada-movil" src="{PORTADA}" alt="{ALT_PORTADA}">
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
            from core.plano_sirius import render_plano_sirius
            render_plano_sirius(df_tanques)

    with tab_formas:
        from core.plano_formas_graf import render_plano_formas_completo
        render_plano_formas_completo(buque)

    with tab_abaco:
        renderizar_lamina_curvas(buque)
        if "Echo" in buque:
            from core.curvas_echo_a3 import render_curvas_echo_a3
            render_curvas_echo_a3()
        renderizar_abaco_hidrostatico(buque, df_ch, c_verano)

    with tab2:
        titulo(f"Simulación de Flotación por Calados Leídos — {buque}")
        c_in1, c_in2, m1, m2, m3, m4 = st.columns((1.1, 1.1, 1, 1, 1, 1.1))
        with c_in1:
            cpp = st.number_input("Calado Popa (Cpp) [m]:", min_value=1.0, max_value=puntal, value=round(c_verano + 0.25, 2), step=0.05)
        with c_in2:
            cpr = st.number_input("Calado Proa (Cpr) [m]:", min_value=1.0, max_value=puntal, value=round(c_verano - 0.25, 2), step=0.05)

        xf_medio = interpolar_ch(df_ch, (cpp + cpr) / 2.0)["XF"]
        res_calados = calcular_asiento_y_cm(cpp, cpr, epp, xf_medio)
        # Con el calado medio ya corregido por asiento se entra en las tablas
        interp_asiento = interpolar_ch(df_ch, res_calados["Cm"])

        m1.metric("Asiento (A)", f"{res_calados['Asiento']:+.3f} m")
        m2.metric("Corrección CA", f"{res_calados['CA']:+.3f} m")
        m3.metric("Calado Cm", f"{res_calados['Cm']:.3f} m")
        m4.metric("Desplazamiento", f"{interp_asiento['Despl']:,.1f} Tm")

        if interp_asiento["fuera_de_rango"]:
            st.warning(f"El calado medio se sale de las tablas, que van de {df_ch['Cm'].min():.2f} a {df_ch['Cm'].max():.2f} m. El desplazamiento es el del límite de la tabla.")

        st.write("")
        renderizar_buque_svg(
            buque, cpp, cpr, epp,
            interp_asiento["XF"], interp_asiento["XC"], interp_asiento["KC"]
        )

    with tab3:
        titulo(f"Cuadro de Momentos, Calados Finales (Mu) y Estabilidad GZ — {buque}")
        st.markdown("Edita los pesos en **Peso_Actual_Tm** para calcular automáticamente los calados finales y la curva GZ:")

        df_sim = df_tanques.copy()
        df_sim["Peso_Actual_Tm"] = df_sim.apply(lambda r: 0.0 if r["Tipo"] == "Lastre" else r["Peso_Max_Tm"], axis=1)

        df_editado = st.data_editor(
            df_sim[["Compartimento", "Tipo", "Peso_Max_Tm", "Peso_Actual_Tm", "KG_m", "XG_m", "YG_m", "FSM_max"]],
            disabled=["Compartimento", "Tipo", "Peso_Max_Tm", "KG_m", "XG_m", "YG_m", "FSM_max"],
            width='stretch',
            hide_index=True,
            height=260,
            column_config={"Peso_Actual_Tm": st.column_config.NumberColumn(min_value=0.0)}
        )
        # Ningún compartimento lleva más de lo que cabe, y el buque en rosca pesa siempre lo mismo
        escrito, tope = df_editado["Peso_Actual_Tm"].fillna(0.0), df_editado["Peso_Max_Tm"]
        df_editado["Peso_Actual_Tm"] = escrito.clip(0.0, tope).where(df_editado["Tipo"] != "Fijo", tope)
        cambiados = df_editado.loc[(df_editado["Peso_Actual_Tm"] - escrito).abs() > 1e-6]
        if len(cambiados):
            st.warning("Peso fuera de lo posible. Se calcula con: " + "; ".join(f"{c}, {p:,.2f} Tm" for c, p in zip(cambiados["Compartimento"], cambiados["Peso_Actual_Tm"])) + ".")

        # Los tanques 2, 6, 10 y 11 del Sirius a medio llenar, con sus curvas de sonda
        if "Sirius" in buque:
            df_editado = aplicar_sonda(df_editado)
            por_sonda = df_editado[df_editado["Sonda_m"].notna()]
            if len(por_sonda):
                st.caption("A medio llenar, según las curvas de sonda del libro (pp. 289 y 290). La tabla de arriba da los valores del tanque lleno; el cálculo usa estos:")
                st.dataframe(
                    por_sonda[["Compartimento", "Peso_Actual_Tm", "Sonda_m", "KG_m", "XG_m", "YG_m"]],
                    width='stretch', hide_index=True,
                    column_config={c: st.column_config.NumberColumn(format="%.3f") for c in ("Sonda_m", "KG_m", "XG_m", "YG_m")}
                )

        # 1. Cuadro de Momentos
        despl_total = df_editado["Peso_Actual_Tm"].sum()
        mom_vertical = (df_editado["Peso_Actual_Tm"] * df_editado["KG_m"]).sum()
        mom_long = (df_editado["Peso_Actual_Tm"] * df_editado["XG_m"]).sum()

        # Superficies libres (solo tanques parcialmente llenos: 0 < Peso < Peso_Max)
        parciales = df_editado[(df_editado["Peso_Actual_Tm"] > 0) & (df_editado["Peso_Actual_Tm"] < df_editado["Peso_Max_Tm"])]
        # El libro exceptúa en el Sirius los tanques cuyo momento a 30° no llega a D mínimo/100 (pp. 286 y 287)
        if "Sirius" in buque:
            exceptuados = parciales["Compartimento"].str.match(r"Tanque (?:(?:0|6|7|8|9|10|11),|5, (?:babor|estribor))")
            if exceptuados.any():
                st.caption("Sin superficie libre, por estar exceptuados de la corrección (Msl < D mínimo/100): " + "; ".join(parciales.loc[exceptuados, "Compartimento"]) + ".")
            parciales = parciales[~exceptuados]
        suma_fsm = parciales["FSM_max"].sum()
        df_editado["SL_Tm_m"] = parciales["FSM_max"].reindex(df_editado.index).fillna(0.0)
        ggv = suma_fsm / despl_total if despl_total > 0 else 0.0

        kg_sin_corr = mom_vertical / despl_total if despl_total > 0 else 0.0
        kg_corr = kg_sin_corr + ggv
        xg_final = mom_long / despl_total if despl_total > 0 else 0.0

        # 2. Calados finales con Mu y Asiento
        res_final = calcular_calados_desde_carga(despl_total, xg_final, df_ch, epp)
        gm_corr = res_final["KMT"] - kg_corr
        yg_final = (df_editado["Peso_Actual_Tm"] * df_editado["YG_m"]).sum() / despl_total if despl_total > 0 else 0.0
        curva_gz = CurvaGZ(despl_total, kg_corr, df_kn, res_final["KMT"], yg_final)

        avisos = []
        if res_final["Cm"] > c_verano + 0.005:
            avisos.append(f"El buque pasa del calado de verano: {res_final['Cm']:.2f} m sobre {c_verano:.2f} m.")
        if res_final["fuera_de_rango"] or curva_gz.fuera_de_rango:
            avisos.append("Esta carga se sale de las tablas del libro: los resultados están extrapolados y no son fiables.")
        for aviso in avisos:
            st.warning(aviso)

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

        # Escora de equilibrio: donde GZ se anula, también con GM negativo
        lado = -1.0 if yg_final < 0 else 1.0
        escora_deg = lado * curva_gz.equilibrio if curva_gz.equilibrio is not None else None
        if escora_deg is None:
            texto_escora = "sin ángulo de equilibrio: el buque zozobra"
        elif abs(escora_deg) < 0.01:
            texto_escora = "0.00°, adrizado"
        elif abs(yg_final) < 5e-5:
            texto_escora = f"{abs(escora_deg):.2f}° a una u otra banda, por GM negativo"
        else:
            texto_escora = f"{abs(escora_deg):.2f}° a **{'Estribor (Er)' if escora_deg > 0 else 'Babor (Br)'}**"
        col_eq1, col_eq2 = st.columns((1.1, 1.35))
        with col_eq1:
            st.info(f"**Equilibrio Transversal (Vista desde Proa):**\n\n* **Posición ℄G:** {yg_final:+.3f} m\n* **GM Corregido:** {gm_corr:.3f} m\n* **Escora resultante:** {texto_escora}")
        with col_eq2:
            renderizar_vista_frontal_svg(buque, escora_deg if escora_deg is not None else lado * 75.0, gm_corr, yg_final)

        renderizar_tanques_svg(buque, df_editado)

        # 3. Curva de Estabilidad Estática GZ y Criterio IMO
        st.markdown("#### 2. Curva de Estabilidad Estática (GZ) y Criterio IMO (Cap. 12)")
        df_gz = curva_gz.tabla()
        criterio = evaluar_criterio_imo(curva_gz, gm_corr)
        limite = f"{criterio['Limite']:.1f}".rstrip("0").rstrip(".").replace(".", ",")

        col_gz_graf, col_gz_imo = st.columns([1.4, 1])
        with col_gz_graf:
            fig_gz = dibujar_curva_gz(curva_gz.tabla(1), buque, gm_corr, curva_gz.inundacion)
            st.plotly_chart(fig_gz, width='stretch', config={'displayModeBar': True})

        with col_gz_imo:
            st.markdown("**Verificación Criterios IMO (Buques < 100 m / General):**")
            tabla_imo = pd.DataFrame({
                "Criterio IMO": [
                    "Área bajo GZ (0° - 30°) ≥ 0,055 m·rad",
                    f"Área bajo GZ (0° - {limite}°) ≥ 0,090 m·rad",
                    f"Área bajo GZ (30° - {limite}°) ≥ 0,030 m·rad",
                    "Brazo GZ ≥ 0,20 m (en θ ≥ 30°)",
                    "Ángulo del GZ máximo ≥ 25°",
                    "Altura Metacéntrica GM₀ ≥ 0,15 m"
                ],
                "Valor Calculado": [
                    f"{criterio['Area_0_30']:.4f} m·rad",
                    f"{criterio['Area_0_40']:.4f} m·rad",
                    f"{criterio['Area_30_40']:.4f} m·rad",
                    f"{criterio['GZ_30']:.3f} m",
                    f"{criterio['Ang_GZ_max']:.1f}° ({criterio['GZ_max']:.3f} m)",
                    f"{criterio['GM_corr']:.3f} m"
                ],
                "Estado": [
                    "CUMPLE" if criterio["Cumple_0_30"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_0_40"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_30_40"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_GZ_30"] else "NO CUMPLE",
                    "CUMPLE" if criterio["Cumple_Ang"] else "NO CUMPLE",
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

    condicion = {
        "Desplazamiento": f"{despl_total:,.1f} Tm", "Calado de popa": f"{res_final['Cpp']:.3f} m",
        "Calado de proa": f"{res_final['Cpr']:.3f} m", "Asiento": f"{res_final['Asiento']:+.3f} m",
        "KG corregido": f"{kg_corr:.3f} m", "GM corregido": f"{gm_corr:.3f} m",
        "Escora": texto_escora.replace("*", ""),
    }
    renderizar_exportador_sidebar(buque, epp, manga, puntal, c_verano, df_ch, df_editado, condicion, {
        "medidas": (epp, manga, puntal, c_verano), "res": res_final, "curva": curva_gz, "criterio": criterio, "df": df_editado,
        "kg": kg_sin_corr, "ggv": ggv, "gm": gm_corr, "xg": xg_final, "yg": yg_final,
        "escora": texto_escora.replace("*", "").replace(".", ","), "avisos": avisos,
    })
