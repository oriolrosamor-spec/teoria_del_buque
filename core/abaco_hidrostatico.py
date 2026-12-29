import numpy as np
import plotly.graph_objects as go
import streamlit as st
from core.marco import titulo
from core.calados import interpolar_ch

def renderizar_abaco_hidrostatico(buque, df_ch, c_verano):
    titulo(f"Ábaco Interactivo de Curvas Hidrostáticas (Apéndice I) — {buque}")
    st.caption("Mueve el puntero del ratón sobre el ábaco para leer al instante cualquier calado medio (Cm) o fija un valor exacto con el deslizador.")

    c_min, c_max = float(df_ch["Cm"].min()), float(df_ch["Cm"].max())
    cm_sel = st.slider(
        "Calado Medio de Consulta Cm [m] (o pasa el ratón directamente por el gráfico):",
        min_value=c_min, max_value=c_max, value=float(c_verano), step=0.01, key="abaco_cm_slider"
    )

    # Malla fina de 200 puntos para interpolación suave al pasar el ratón
    cm_grid = np.linspace(c_min, c_max, 200)
    filas_interp = [interpolar_ch(df_ch, float(c)) for c in cm_grid]
    dato_actual = interpolar_ch(df_ch, cm_sel)

    # Definición de curvas con colores técnicos y escala visual normalizada (0 a 100%)
    curvas_cfg = [
        ("Despl", "Desplazamiento Δ (Tm)", "#0086C3", "solid", ",.1f"),
        ("Vol", "Volumen Carena ∇ (m³)", "#005A87", "dot", ",.1f"),
        ("Tc", "Toneladas/cm Tc (Tm/cm)", "#1F8A70", "solid", ".2f"),
        ("Mu", "Momento Unitario Mu (Tm·m/cm)", "#D97706", "solid", ".2f"),
        ("XF", "Centro Flotación ⊗F (m)", "#9E2A2B", "dash", "+.2f"),
        ("XC", "Centro Carena ⊗C (m)", "#7C3AED", "dashdot", "+.2f"),
        ("KC", "Altura Carena KC (m)", "#0D9488", "solid", ".2f"),
        ("KMT", "Metacentro Transv. KMT (m)", "#DC2626", "solid", ".2f"),
        ("KML", "Metacentro Long. KML (m)", "#4B5563", "dot", ".1f"),
        ("SF", "Sup. Flotación SF (m²)", "#2563EB", "dash", ",.1f"),
        ("Sm", "Sup. Maestra Sm (m²)", "#9333EA", "dot", ",.1f"),
        ("Cb", "Coeficiente Bloque δ (Cb)", "#059669", "dashdot", ".3f"),
    ]

    fig = go.Figure()

    for col, etiqueta, color, dash_style, fmt in curvas_cfg:
        if col not in df_ch.columns:
            continue
        vals = np.array([float(r[col]) for r in filas_interp])
        v_min, v_max = float(vals.min()), float(vals.max())
        # Escala normalizada [5, 95] para superponer todas las curvas estilo ábaco naval
        if abs(v_max - v_min) > 1e-6:
            x_norm = 5.0 + 90.0 * (vals - v_min) / (v_max - v_min)
            x_pt = 5.0 + 90.0 * (float(dato_actual[col]) - v_min) / (v_max - v_min)
        else:
            x_norm = np.full_like(vals, 50.0)
            x_pt = 50.0

        fig.add_trace(go.Scatter(
            x=x_norm,
            y=cm_grid,
            mode="lines",
            name=etiqueta,
            line=dict(color=color, width=2.2, dash=dash_style),
            customdata=vals,
            hovertemplate=f"<b>{etiqueta}:</b> %{{customdata:{fmt}}}<extra></extra>"
        ))

        # Marcador exacto en el calado seleccionado
        fig.add_trace(go.Scatter(
            x=[x_pt],
            y=[cm_sel],
            mode="markers",
            marker=dict(color=color, size=8, line=dict(color="#FFFFFF", width=1.5)),
            showlegend=False,
            hoverinfo="skip"
        ))

    # Línea horizontal de calado medio seleccionado
    fig.add_hline(
        y=cm_sel, line_width=2, line_dash="dash", line_color="#1E2428",
        annotation_text=f"  Cm = {cm_sel:.2f} m", annotation_position="top left"
    )

    fig.update_layout(
        height=560,
        hovermode="y unified",
        plot_bgcolor="#FBFDFF",
        paper_bgcolor="#F7F9FA",
        margin=dict(l=60, r=20, t=35, b=45),
        xaxis=dict(
            title="Escala Relativa del Ábaco (Pasa el ratón para leer el valor real de cada curva)",
            range=[0, 100], showticklabels=False, gridcolor="#E2E8F0", zeroline=False
        ),
        yaxis=dict(
            title="Calado Medio Cm (m)",
            range=[c_min, c_max], dtick=0.5, gridcolor="#CBD5E1",
            showspikes=True, spikemode="across", spikesnap="cursor",
            spikecolor="#0086C3", spikethickness=1.5
        ),
        font=dict(family="Maestra, Open Sans, verdana, arial, sans-serif"),
        legend=dict(orientation="v", yanchor="top", y=0.99, xanchor="left", x=1.01, font=dict(size=11))
    )

    st.plotly_chart(fig, width='stretch', config={'displayModeBar': True})

    # Panel completo de lectura instantánea (11 parámetros + PAD)
    st.markdown(f"#### Lectura Completa del Ábaco a Cm = {cm_sel:.2f} m")
    r1, r2, r3, r4, r5, r6 = st.columns(6)
    r1.metric("Desplazamiento (Δ)", f"{dato_actual['Despl']:,.1f} Tm")
    r2.metric("Volumen (∇)", f"{dato_actual.get('Vol', dato_actual['Despl']/1.025):,.1f} m³")
    r3.metric("Tc (Tm/cm)", f"{dato_actual['Tc']:.2f}")
    r4.metric("Momento Unit. (Mu)", f"{dato_actual['Mu']:.2f}")
    r5.metric("Centro Flot. (⊗F)", f"{dato_actual['XF']:+.2f} m")
    r6.metric("Centro Carena (⊗C)", f"{dato_actual.get('XC', 0.0):+.2f} m")

    st.write("")
    s1, s2, s3, s4, s5, s6 = st.columns(6)
    s1.metric("Altura Carena (KC)", f"{dato_actual['KC']:.2f} m")
    s2.metric("Metacentro (KMT)", f"{dato_actual['KMT']:.2f} m")
    s3.metric("Metac. Long. (KML)", f"{dato_actual.get('KML', 0.0):.1f} m")
    s4.metric("Sup. Flotación (SF)", f"{dato_actual.get('SF', 0.0):,.1f} m²")
    s5.metric("Coef. Bloque (Cb)", f"{dato_actual.get('Cb', 0.0):.3f}")
    pad_cm = dato_actual['Despl'] / (40.0 * dato_actual['Tc'])
    s6.metric("PAD (1.025→1.000)", f"{pad_cm:.1f} cm")
