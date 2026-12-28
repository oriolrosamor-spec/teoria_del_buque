import plotly.graph_objects as go
import numpy as np
import pandas as pd

def dibujar_buque_flotando(buque: str, cpp: float, cpr: float, epp: float, puntal: float, xf: float, kc: float, kg: float = None):
    """Dibuja el buque con estética vectorial plana (flat design) fiel a la silueta naval."""
    fig = go.Figure()
    L2 = epp / 2.0
    pendiente = (cpr - cpp) / epp
    cm = (cpp + cpr) / 2.0

    # 1. TIMÓN Y HÉLICE (Estilo vectorial plano en azul marino oscuro #1B2631)
    timon_x = list((-L2*1.02, -L2*0.95, -L2*0.96, -L2*1.01, -L2*1.02))
    timon_z = list((puntal*0.02, puntal*0.02, puntal*0.36, puntal*0.36, puntal*0.02))
    fig.add_trace(go.Scatter(x=timon_x, y=timon_z, fill="toself", fillcolor="#1B2631", line=dict(color="#1B2631", width=1), showlegend=False, hoverinfo="skip"))

    # Eje y palas de la hélice
    helice_x = list((-L2*0.92, -L2*0.86, -L2*0.86, -L2*0.92, -L2*0.92))
    helice_z = list((puntal*0.16, puntal*0.16, puntal*0.24, puntal*0.24, puntal*0.16))
    fig.add_trace(go.Scatter(x=helice_x, y=helice_z, fill="toself", fillcolor="#1B2631", line=dict(color="#1B2631", width=1), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=list((-L2*0.90, -L2*0.90)), y=list((puntal*0.06, puntal*0.34)), mode="lines", line=dict(color="#1B2631", width=4), showlegend=False, hoverinfo="skip"))

    # 2. CONTORNO DEL CASCO CON BULBO DE PROA Y BOVEDILLA
    if buque == "Buque Sirius":
        casco_x = list((-L2*1.06, -L2*1.06, -L2*0.68, -L2*0.66, L2*0.72, L2*0.74, L2*1.10, L2*1.03, L2*1.07, L2*1.05, L2*0.96, -L2*0.86, -L2*0.92, -L2*1.06))
        casco_z = list((puntal*0.65, puntal*1.12, puntal*1.10, puntal*1.00, puntal*1.02, puntal*1.24, puntal*1.32, puntal*0.42, puntal*0.26, puntal*0.04, 0.0, 0.0, puntal*0.40, puntal*0.65))
        borda_x = list((-L2*1.06, -L2*0.68, -L2*0.66, L2*0.72, L2*0.74, L2*1.10, L2*1.08, L2*0.73, L2*0.71, -L2*0.67, -L2*1.06))
        borda_z = list((puntal*1.12, puntal*1.10, puntal*1.00, puntal*1.02, puntal*1.24, puntal*1.32, puntal*1.20, puntal*1.14, puntal*0.92, puntal*0.90, puntal*1.02))
        bodegas_x = list((-L2*0.58, -L2*0.58, -L2*0.28, -L2*0.28, None, -L2*0.18, -L2*0.18, L2*0.60, L2*0.60))
        bodegas_z = list((puntal*1.00, puntal*1.18, puntal*1.18, puntal*1.00, None, puntal*1.01, puntal*1.20, puntal*1.20, puntal*1.02))
    else:
        casco_x = list((-L2*1.04, -L2*1.04, -L2*0.64, -L2*0.62, L2*0.78, L2*0.80, L2*1.08, L2*1.02, L2*1.06, L2*1.04, L2*0.95, -L2*0.88, -L2*0.94, -L2*1.04))
        casco_z = list((puntal*0.65, puntal*1.14, puntal*1.12, puntal*1.00, puntal*1.02, puntal*1.22, puntal*1.28, puntal*0.40, puntal*0.24, puntal*0.03, 0.0, 0.0, puntal*0.38, puntal*0.65))
        borda_x = list((-L2*1.04, -L2*0.64, -L2*0.62, L2*0.78, L2*0.80, L2*1.08, L2*1.06, L2*0.79, L2*0.77, -L2*0.63, -L2*1.04))
        borda_z = list((puntal*1.14, puntal*1.12, puntal*1.00, puntal*1.02, puntal*1.22, puntal*1.28, puntal*1.16, puntal*1.12, puntal*0.92, puntal*0.90, puntal*1.02))
        bodegas_x = list((-L2*0.54, -L2*0.54, -L2*0.20, -L2*0.20, None, -L2*0.06, -L2*0.06, L2*0.32, L2*0.32, None, L2*0.44, L2*0.44, L2*0.72, L2*0.72))
        bodegas_z = list((puntal*1.00, puntal*1.22, puntal*1.22, puntal*1.00, None, puntal*1.01, puntal*1.22, puntal*1.22, puntal*1.01, None, puntal*1.01, puntal*1.22, puntal*1.22, puntal*1.02))

    # Obra muerta (Gris pizarra #414B50) y franja superior azul (#0086C3)
    fig.add_trace(go.Scatter(x=casco_x, y=casco_z, fill="toself", fillcolor="#414B50", line=dict(color="#1B2631", width=1.8), name="Obra Muerta"))
    fig.add_trace(go.Scatter(x=borda_x, y=borda_z, fill="toself", fillcolor="#0086C3", line=dict(color="#1B2631", width=1.2), showlegend=False, hoverinfo="skip"))

    # Obra viva sumergida (recorte exacto debajo de la flotación en azul marino oscuro #1B2631)
    xs_ov = np.linspace(-L2*1.06, L2*1.10, 200)
    z_agua_ov = cm + pendiente * xs_ov
    z_quilla_ov = np.where(xs_ov < -L2*0.86, puntal*0.65 * ((-L2*0.86 - xs_ov)/(L2*0.20)), np.where(xs_ov > L2*0.96, puntal*0.42 * ((xs_ov - L2*0.96)/(L2*0.14)), 0.0))
    z_top_ov = np.minimum(z_agua_ov, puntal*1.05)
    mask = z_top_ov > z_quilla_ov
    if np.any(mask):
        xm, zt, zb = xs_ov[mask], z_top_ov[mask], z_quilla_ov[mask]
        fig.add_trace(go.Scatter(
            x=np.concatenate((xm, xm[::-1], np.array((xm.item(0),)))),
            y=np.concatenate((zt, zb[::-1], np.array((zt.item(0),)))),
            fill="toself", fillcolor="#1B2631", line=dict(color="#1B2631", width=1), name="Obra Viva (Carena)"
        ))

    # Brazolas / Contenedores en cubierta con detalle vectorial
    fig.add_trace(go.Scatter(x=bodegas_x, y=bodegas_z, fill="toself", fillcolor="#7F8C8D", line=dict(color="#1B2631", width=1.4), showlegend=False, hoverinfo="skip"))
    # 3. SUPERESTRUCTURA ESCALONADA, VENTANAS, BOTE SALVAVIDAS Y CHIMENEA
    puente_x = list((-L2*0.95, -L2*0.95, -L2*0.62, -L2*0.62, -L2*0.67, -L2*0.67, -L2*0.89, -L2*0.89))
    puente_z = list((puntal*1.11, puntal*1.52, puntal*1.52, puntal*1.10, puntal*1.52, puntal*1.90, puntal*1.90, puntal*1.52))
    fig.add_trace(go.Scatter(x=puente_x, y=puente_z, fill="toself", fillcolor="#D5DBDB", line=dict(color="#1B2631", width=1.6), name="Superestructura"))

    # Chimenea estilo flat (base oscura, franja azul, tope oscuro)
    fig.add_trace(go.Scatter(x=list((-L2*0.87, -L2*0.85, -L2*0.75, -L2*0.77)), y=list((puntal*1.90, puntal*2.26, puntal*2.26, puntal*1.90)), fill="toself", fillcolor="#1B2631", line=dict(color="#1B2631", width=1.2), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=list((-L2*0.86, -L2*0.855, -L2*0.755, -L2*0.76)), y=list((puntal*2.02, puntal*2.16, puntal*2.16, puntal*2.02)), fill="toself", fillcolor="#0086C3", line=dict(color="#0086C3", width=1), showlegend=False, hoverinfo="skip"))

    # Ventanas del puente y bote salvavidas
    win_x = np.linspace(-L2*0.86, -L2*0.70, 5)
    fig.add_trace(go.Scatter(x=win_x, y=np.full_like(win_x, puntal*1.76), mode="markers", marker=dict(symbol="square", size=5, color="#1B2631"), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=win_x, y=np.full_like(win_x, puntal*1.36), mode="markers", marker=dict(symbol="square", size=5, color="#1B2631"), showlegend=False, hoverinfo="skip"))
    # Bote salvavidas blanco con borde oscuro
    fig.add_trace(go.Scatter(x=list((-L2*0.84, -L2*0.72, -L2*0.74, -L2*0.82)), y=list((puntal*1.56, puntal*1.56, puntal*1.46, puntal*1.46)), fill="toself", fillcolor="#FFFFFF", line=dict(color="#1B2631", width=1.4), showlegend=False, hoverinfo="skip"))

    # Mástiles con crucetas y ancla en proa
    fig.add_trace(go.Scatter(x=list((-L2*0.65, -L2*0.65, None, L2*0.92, L2*0.92, None, L2*0.88, L2*0.96)), y=list((puntal*1.90, puntal*2.42, None, puntal*1.28, puntal*2.10, None, puntal*1.85, puntal*1.85)), mode="lines", line=dict(color="#1B2631", width=2), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=list((L2*0.96,)), y=list((puntal*0.98,)), mode="markers", marker=dict(symbol="triangle-up", size=9, color="#1B2631"), showlegend=False, hoverinfo="skip"))

    # 4. MAR Y OLAS FESTONEADAS BLANCAS (como en tu ilustración de referencia)
    x_mar = np.linspace(-L2*1.22, L2*1.22, 260)
    z_flot = cm + pendiente * x_mar
    ondas_blancas = z_flot + 0.032 * puntal * np.abs(np.sin(x_mar * (36.0 / epp)))

    fig.add_trace(go.Scatter(
        x=np.concatenate((x_mar, np.array((L2*1.22, -L2*1.22)))),
        y=np.concatenate((z_flot, np.array((-puntal*0.35, -puntal*0.35)))),
        fill="toself", fillcolor="rgba(0, 134, 195, 0.22)", line=dict(color="rgba(0,0,0,0)"), name="Mar"
    ))
    fig.add_trace(go.Scatter(x=x_mar, y=ondas_blancas, mode="lines", line=dict(color="#FFFFFF", width=2.2), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=list((-L2, L2)), y=list((cpp, cpr)), mode="lines", line=dict(color="#0086C3", width=1.4, dash="dot"), name="Línea Flotación"))

    # 5. PUNTOS HIDROSTÁTICOS (F, C y G) Y CALADOS
    for x_p, label, cal in ((-L2, f"Ppp {cpp:.2f}m", cpp), (L2, f"Ppr {cpr:.2f}m", cpr)):
        fig.add_vline(x=x_p, line_dash="dash", line_color="rgba(65, 75, 80, 0.4)", line_width=1)
        fig.add_trace(go.Scatter(x=list((x_p,)), y=list((cal,)), mode="markers+text", marker=dict(size=7, color="#0086C3"), text=list((label,)), textposition="bottom center", textfont=dict(size=11, color="#1B2631"), showlegend=False))

    fig.add_trace(go.Scatter(x=list((-xf,)), y=list((cm,)), mode="markers+text", marker=dict(size=10, color="#0086C3", symbol="diamond", line=dict(width=1.5, color="white")), text=list(("F",)), textposition="top center", name="C. Flotación (F)"))
    fig.add_trace(go.Scatter(x=(0,), y=(kc,), mode="markers+text", marker=dict(size=10, color="#FFFFFF", symbol="circle", line=dict(width=2, color="#0086C3")), text=list((f"C ({kc:.2f}m)",)), textposition="bottom right", textfont=dict(color="#FFFFFF", size=11), name="C. Carena (C)"))
    if kg is not None:
        fig.add_trace(go.Scatter(x=(0,), y=(kg,), mode="markers+text", marker=dict(size=11, color="#D9534F", symbol="x", line=dict(width=1.5, color="white")), text=list((f"G ({kg:.2f}m)",)), textposition="top left", name="C. Gravedad (G)"))

    fig.update_layout(
        title=f"Perfil Vectorial en Flotación — {buque}",
        xaxis_title="Eslora respecto a la Perpendicular Media [m]  (Popa ←  |  → Proa)",
        yaxis_title="Altura sobre Línea Base [m]",
        yaxis=dict(range=(-puntal*0.28, puntal*2.65), showgrid=True, gridcolor="#E5E9EC"),
        xaxis=dict(range=(-L2*1.20, L2*1.20), showgrid=True, gridcolor="#E5E9EC"),
        plot_bgcolor="#F2F0EC", height=430, margin=dict(l=40, r=30, t=55, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1)
    )
    return fig

def dibujar_curvas_hidrostaticas(df: pd.DataFrame, calado_actual: float, interp: dict):
    from scipy.interpolate import PchipInterpolator
    from plotly.subplots import make_subplots
    fig = make_subplots(
        rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.12,
        subplot_titles=("1. Desplazamiento Δ [Tm] vs Calado", "2. Altura Metacéntrica KMT y Centro de Carena KC [m]")
    )
    cm_fino = np.linspace(df["Cm"].min(), df["Cm"].max(), 180)
    despl_fino = PchipInterpolator(df["Cm"].values, df["Despl"].values)(cm_fino)
    kmt_fino = PchipInterpolator(df["Cm"].values, df["KMT"].values)(cm_fino)
    kc_fino = PchipInterpolator(df["Cm"].values, df["KC"].values)(cm_fino)

    # Panel 1: Desplazamiento
    fig.add_trace(go.Scatter(x=cm_fino, y=despl_fino, mode="lines", name="Desplazamiento Δ [Tm]", line=dict(color="#0086C3", width=3)), row=1, col=1)
    fig.add_trace(go.Scatter(x=list((calado_actual,)), y=list((interp["Despl"],)), mode="markers+text", text=list((f"{interp['Despl']:,.0f} Tm",)), textposition="top left", marker=dict(size=10, color="#D9534F"), showlegend=False), row=1, col=1)

    # Panel 2: KMT y KC
    fig.add_trace(go.Scatter(x=cm_fino, y=kmt_fino, mode="lines", name="KMT [m]", line=dict(color="#1B2631", width=2.8)), row=2, col=1)
    fig.add_trace(go.Scatter(x=cm_fino, y=kc_fino, mode="lines", name="KC [m]", line=dict(color="#5B9BD5", width=2.5, dash="dash")), row=2, col=1)
    fig.add_trace(go.Scatter(x=list((calado_actual, calado_actual)), y=list((interp["KMT"], interp["KC"])), mode="markers", marker=dict(size=9, color="#D9534F"), showlegend=False), row=2, col=1)

    fig.add_vline(x=calado_actual, line_dash="dot", line_color="#D9534F", line_width=1.5)
    fig.update_yaxes(title_text="Tm", showgrid=True, gridcolor="#E5E9EC", row=1, col=1)
    fig.update_yaxes(title_text="Metros [m]", showgrid=True, gridcolor="#E5E9EC", row=2, col=1)
    fig.update_xaxes(title_text="Calado Medio (Cm) [m]", showgrid=True, gridcolor="#E5E9EC", row=2, col=1)
    fig.update_layout(height=470, plot_bgcolor="#F2F0EC", margin=dict(l=45, r=20, t=65, b=40), legend=dict(orientation="h", yanchor="bottom", y=1.06, xanchor="right", x=1))
    return fig

def dibujar_curvas_kn_apendice(df_kn: pd.DataFrame, despl_actual: float, buque: str):
    from scipy.interpolate import PchipInterpolator
    fig = go.Figure()
    despl_fino = np.linspace(df_kn["Despl"].min(), df_kn["Despl"].max(), 150)
    angulos = (10, 20, 30, 40, 50, 60, 75)
    colores = ("#95A5A6", "#5D6D7E", "#0086C3", "#1B2631", "#27AE60", "#E67E22", "#D9534F")

    for ang, col in zip(angulos, colores):
        kn_fino = PchipInterpolator(df_kn["Despl"].values, df_kn[f"KN_{ang}"].values)(despl_fino)
        fig.add_trace(go.Scatter(x=despl_fino, y=kn_fino, mode="lines", name=f"{ang}°", line=dict(color=col, width=2.2)))

    fig.add_vline(x=despl_actual, line_dash="dash", line_color="#D9534F", line_width=1.8, annotation_text=f"Δ = {despl_actual:,.0f} Tm", annotation_position="top right")
    fig.update_layout(title=f"Curvas de Brazos KN — {buque} (Apéndice I)", xaxis_title="Desplazamiento [Tm]", yaxis_title="Brazos KN [m]", plot_bgcolor="#F2F0EC", height=340, margin=dict(l=45, r=20, t=55, b=40), legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    return fig

def dibujar_curva_gz(df_gz: pd.DataFrame, buque: str, gm_corr: float, inundacion: float):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_gz["Escora_deg"], y=df_gz["GZ_m"], mode="lines", fill="tozeroy", fillcolor="rgba(0, 134, 195, 0.20)", line=dict(color="#0086C3", width=3), name="Brazo Adrizante GZ [m]"))
    fig.add_trace(go.Scatter(x=list((0, 57.3)), y=list((0, gm_corr)), mode="lines", line=dict(color="#D9534F", width=1.8, dash="dash"), name=f"Tangente inicial (GM = {gm_corr:.2f} m)"))
    fig.add_hline(y=0, line_color="#2C3539", line_width=1.5)
    fig.add_vline(x=inundacion, line_dash="dot", line_color="#0369A1", line_width=1.6, annotation_text=f"Inundación {inundacion:.1f}°", annotation_position="bottom right")
    fig.update_layout(title=f"Curva de Estabilidad Estática GZ — {buque}", xaxis_title="Ángulo de Escora θ [grados]", yaxis_title="Brazo Adrizante GZ [m]", xaxis=dict(tickmode="linear", tick0=0, dtick=10, range=(0, 90)), yaxis=dict(range=(max(float(df_gz["GZ_m"].min()), -0.6) * 1.1, max(float(df_gz["GZ_m"].max()), 0.1) * 1.15)), plot_bgcolor="#F7F9FA", height=390, margin=dict(l=40, r=40, t=50, b=40), legend=dict(orientation="h", yanchor="top", y=-0.2, xanchor="left", x=0))
    return fig
