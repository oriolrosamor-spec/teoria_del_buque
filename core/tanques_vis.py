import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

COLORES_TIPO = {
    "Combustible": "#E67E22",
    "Lastre": "#0086C3",
    "Agua Dulce": "#27AE60",
    "Carga": "#5D6D7E",
    "Carga/Lastre": "#2980B9"
}

def obtener_geometria_compartimentos(buque: str, epp: float, manga: float, puntal: float) -> dict:
    """Devuelve coordenadas (x0, x1, z0, z1) en perfil y (x0, x1, y0, y1) en planta."""
    L2 = epp / 2.0
    M2 = manga / 2.0
    if buque == "Buque Sirius":
        return {
            "Tanque 0 Rasel Proa":    (-L2*0.98, -L2*0.86, puntal*0.25, puntal*1.15, -M2*0.35, M2*0.35),
            "Tanque 1 Central Lastre":(-L2*0.86, -L2*0.72, 0.0, puntal*0.35, -M2*0.45, M2*0.45),
            "Tanque 2 Br Lastre":     (-L2*0.72, -L2*0.42, 0.0, puntal*0.18, -M2*0.75, 0.0),
            "Tanque 2 Er Lastre":     (-L2*0.72, -L2*0.42, 0.0, puntal*0.18, 0.0, M2*0.75),
            "Tanque 3 Central Lastre":(-L2*0.42, -L2*0.08, 0.0, puntal*0.18, -M2*0.85, M2*0.85),
            "Tanque 4 Central Lastre":(-L2*0.08,  L2*0.22, 0.0, puntal*0.18, -M2*0.85, M2*0.85),
            "Tanque 5 Central GO":    ( L2*0.22,  L2*0.52, 0.0, puntal*0.18, -M2*0.65, M2*0.65),
            "Tanque 6 Br GO":         ( L2*0.52,  L2*0.68, 0.0, puntal*0.22, -M2*0.75, 0.0),
            "Tanque 6 Er GO":         ( L2*0.52,  L2*0.68, 0.0, puntal*0.22, 0.0, M2*0.75),
            "Tanque 10 Br GO":        ( L2*0.68,  L2*0.84, puntal*0.22, puntal*0.55, -M2*0.65, -M2*0.10),
            "Tanque 10 Er GO":        ( L2*0.68,  L2*0.84, puntal*0.22, puntal*0.55, M2*0.10, M2*0.65),
            "Tanque 11 Popa AD":      ( L2*0.84,  L2*0.98, puntal*0.45, puntal*0.95, -M2*0.45, M2*0.45),
            "Bodega N1":              (-L2*0.72,  L2*0.22, puntal*0.18, puntal*0.62, -M2*0.85, M2*0.85),
            "Entrepuente N1":         (-L2*0.72,  L2*0.22, puntal*0.62, puntal*1.00, -M2*0.88, M2*0.88),
            "Bodega N2 Refrig":       ( L2*0.22,  L2*0.52, puntal*0.18, puntal*0.62, -M2*0.80, M2*0.80),
            "Entrepuente N2 Refrig":  ( L2*0.22,  L2*0.52, puntal*0.62, puntal*1.00, -M2*0.85, M2*0.85),
        }
    else:
        return {
            "Pique de Proa":          (-L2*0.98, -L2*0.88, puntal*0.15, puntal*1.05, -M2*0.35, M2*0.35),
            "Deep Tank Central Br":   (-L2*0.12,  L2*0.04, 0.0, puntal*0.65, -M2*0.85, 0.0),
            "Deep Tank Central Er":   (-L2*0.12,  L2*0.04, 0.0, puntal*0.65, 0.0, M2*0.85),
            "Tanque 7 Agua Dulce":    ( L2*0.04,  L2*0.26, 0.0, puntal*0.18, -M2*0.85, 0.0),
            "Tanque 8 Agua Dulce":    ( L2*0.04,  L2*0.26, 0.0, puntal*0.18, 0.0, M2*0.85),
            "Tanque 11 Combustible":  ( L2*0.26,  L2*0.48, 0.0, puntal*0.18, -M2*0.85, 0.0),
            "Tanque 12 Combustible":  ( L2*0.26,  L2*0.48, 0.0, puntal*0.18, 0.0, M2*0.85),
            "Tanque 13 Combustible":  ( L2*0.48,  L2*0.88, 0.0, puntal*0.22, -M2*0.70, 0.0),
            "Tanque 14 Combustible":  ( L2*0.48,  L2*0.88, 0.0, puntal*0.22, 0.0, M2*0.70),
            "Tanque 15 Combustible":  ( L2*0.48,  L2*0.62, puntal*0.75, puntal*1.05, -M2*0.65, -M2*0.15),
            "Tanque 16 Combustible":  ( L2*0.48,  L2*0.62, puntal*0.75, puntal*1.05, M2*0.15, M2*0.65),
            "Pique de Popa":          ( L2*0.88,  L2*0.98, puntal*0.35, puntal*1.05, -M2*0.35, M2*0.35),
            "Bodega N1":              (-L2*0.75, -L2*0.44, puntal*0.18, puntal*0.62, -M2*0.82, M2*0.82),
            "Entrepuente N1":         (-L2*0.75, -L2*0.44, puntal*0.62, puntal*1.02, -M2*0.86, M2*0.86),
            "Bodega N2":              (-L2*0.44, -L2*0.12, puntal*0.18, puntal*0.62, -M2*0.88, M2*0.88),
            "Entrepuente N2":         (-L2*0.44, -L2*0.12, puntal*0.62, puntal*1.00, -M2*0.90, M2*0.90),
            "Bodega N3":              ( L2*0.04,  L2*0.48, puntal*0.18, puntal*0.62, -M2*0.88, M2*0.88),
            "Entrepuente N3":         ( L2*0.04,  L2*0.48, puntal*0.62, puntal*1.00, -M2*0.90, M2*0.90),
        }

def dibujar_perfil_y_planta_tanques(buque: str, df_editado: pd.DataFrame, cpp: float, cpr: float, epp: float, manga: float, puntal: float):
    """Dibuja en dos paneles (Perfil y Planta) el estado de llenado de todos los tanques y bodegas."""
    L2 = epp / 2.0
    M2 = manga / 2.0
    # Convención del Apéndice I (Pág 3 y 10): Proa a la izquierda (-X), Popa a la derecha (+X)
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=(
            f"Perfil Longitudinal y Niveles de Llenado — {buque} (Proa ← | → Popa)",
            "Vista en Planta de Tanques y Bodegas (Babor ↑ | ↓ Estribor)"
        ),
        vertical_spacing=0.14,
        row_heights=(0.54, 0.46)
    )

    # 1. Contorno del casco en Perfil (Row 1)
    casco_x = list((-L2*1.06, -L2*0.92, L2*0.92, L2*1.04, L2*1.04, -L2*1.06, -L2*1.06))
    casco_z = list((puntal*1.25, 0.0, 0.0, puntal*0.65, puntal*1.12, puntal*1.25, puntal*1.25))
    fig.add_trace(go.Scatter(x=casco_x, y=casco_z, mode="lines", line=dict(color="#2C3539", width=2.2), showlegend=False), row=1, col=1)

    # Agua en Perfil (Proa izquierda = Cpr, Popa derecha = Cpp)
    fig.add_trace(go.Scatter(
        x=list((-L2*1.15, -L2, L2, L2*1.15, L2*1.15, -L2*1.15)),
        y=list((cpr, cpr, cpp, cpp, -0.8, -0.8)),
        fill="toself", fillcolor="rgba(0, 134, 195, 0.14)",
        line=dict(color="#0086C3", width=2, dash="dash"),
        name="Línea de Flotación"
    ), row=1, col=1)

    # 2. Contorno del casco en Planta (Row 2)
    planta_x = list((-L2*1.05, -L2*0.75, L2*0.85, L2*1.03, L2*1.03, L2*0.85, -L2*0.75, -L2*1.05))
    planta_y = list((0.0, M2, M2, M2*0.45, -M2*0.45, -M2, -M2, 0.0))
    fig.add_trace(go.Scatter(x=planta_x, y=planta_y, mode="lines", line=dict(color="#2C3539", width=2.2), showlegend=False), row=2, col=1)
    fig.add_hline(y=0, line_dash="dot", line_color="#7F8C8D", line_width=1, row=2, col=1)

    # 3. Dibujar cada compartimento en Perfil y Planta
    geom = obtener_geometria_compartimentos(buque, epp, manga, puntal)
    leyendas_mostradas = set()

    for _, fila in df_editado.iterrows():
        nombre = fila["Compartimento"]
        if nombre not in geom:
            continue
        x0, x1, z0, z1, y0, y1 = geom[nombre]
        p_act = float(fila["Peso_Actual_Tm"])
        p_max = float(fila["Peso_Max_Tm"])
        pct = min(max(p_act / p_max, 0.0), 1.0) if p_max > 0 else 0.0
        tipo = fila["Tipo"]
        color_base = COLORES_TIPO.get(tipo, "#7F8C8D")
        estado_sl = " [SUP. LIBRE]" if (0 < pct < 1.0 and tipo != "Carga") else ""
        hover = f"<b>{nombre}</b><br>Tipo: {tipo}<br>Carga: {p_act:.1f} / {p_max:.1f} Tm ({pct*100:.0f}%){estado_sl}"

        # Caja vacía (contorno) en Perfil
        fig.add_trace(go.Scatter(
            x=list((x0, x1, x1, x0, x0)), y=list((z0, z0, z1, z1, z0)),
            mode="lines", line=dict(color="#414B50", width=1),
            showlegend=False, hoverinfo="skip"
        ), row=1, col=1)

        # Nivel de llenado en Perfil
        if pct > 0:
            z_nivel = z0 + (z1 - z0) * pct
            mostrar_leyenda = tipo not in leyendas_mostradas
            leyendas_mostradas.add(tipo)
            fig.add_trace(go.Scatter(
                x=list((x0, x1, x1, x0, x0)), y=list((z0, z0, z_nivel, z_nivel, z0)),
                fill="toself", fillcolor=color_base, opacity=0.82,
                line=dict(color=color_base, width=1),
                name=tipo, legendgroup=tipo, showlegend=mostrar_leyenda,
                text=hover, hoverinfo="text"
            ), row=1, col=1)

        # Compartimento en Planta (opacidad según llenado)
        fig.add_trace(go.Scatter(
            x=list((x0, x1, x1, x0, x0)), y=list((y0, y0, y1, y1, y0)),
            fill="toself", fillcolor=color_base if pct > 0 else "#FFFFFF",
            opacity=0.25 + 0.65 * pct if pct > 0 else 0.6,
            line=dict(color="#2C3539", width=1),
            legendgroup=tipo, showlegend=False,
            text=hover, hoverinfo="text"
        ), row=2, col=1)

    fig.update_yaxes(title_text="Altura [m]", range=(-0.5, puntal * 1.45), row=1, col=1)
    fig.update_yaxes(title_text="Manga [m] (Er ↓ | ↑ Br)", range=(-M2 * 1.2, M2 * 1.2), row=2, col=1)
    fig.update_xaxes(range=(-L2 * 1.15, L2 * 1.15), showgrid=True, gridcolor="#E5E9EC")
    fig.update_layout(
        height=640, plot_bgcolor="#F7F9FA",
        margin=dict(l=45, r=30, t=55, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.04, xanchor="right", x=1)
    )
    return fig
