"""Disposición general del Sirius: perfil y planta del Apéndice I, con los datos de cada tanque y bodega."""
from html import escape

from core.contornos import SIRIUS_PERFIL, SIRIUS_PLANTA
from core.marco import AJUSTE, incrusta
from core.plano_echo import ESTILO, GUION, _img_b64, render_tabla

# Capacidades en m³ (p. 285); el libro no da la del tanque de uso diario
VOLUMEN = {
    "Tanque 5, central": 20.4, "Tanque 6, babor": 8.8, "Tanque 6, estribor": 8.8, "Tanque 7, central": 0.8,
    "Tanque 10, babor": 3.63, "Tanque 10, estribor": 3.63, "Tanque 8, babor": 2.5, "Tanque 8, estribor": 2.5,
    "Tanque 9, central": 2.12, "Tanque 11, popa": 10.2, "Tanque de compensación": 0.5, "Bodega 1": 632, "Entrepuente 1": 583,
    "Bodega 2, refrigerada": 108.6, "Entrepuente 2, refrigerado": 97.74, "Tanque 0, rasel de proa": 32, "Tanque 1, central": 49.3,
    "Tanque 2, babor": 17.15, "Tanque 2, estribor": 17.15, "Tanque 3, babor": 17.9, "Tanque 3, estribor": 17.9, "Tanque 3, central": 21,
    "Tanque 4, babor": 18.75, "Tanque 4, estribor": 18.75, "Tanque 4, central": 21, "Tanque 5, babor": 12.7, "Tanque 5, estribor": 12.7,
}
COLORES = [
    ("agua", "Lastre y agua dulce", "2,132,199", "#0284C7"), ("comb", "Combustible y lubricante", "63,63,70", "#3F3F46"),
    ("carga", "Bodegas", "207,92,60", "#A8452A"), ("ent", "Entrepuentes", "242,184,75", "#B07A14"),
]
CLASE = {"Lastre": "agua", "Agua dulce": "agua", "Combustible": "comb", "Lubricante": "comb"}
GRUPO = {"Fijo": "CONDICIÓN ROSCA", "Combustible": "COMBUSTIBLE G.O.", "Lubricante": "LUBRICANTE", "Agua dulce": "AGUA DULCE A.D.",
         "Consumos": "CONSUMOS", "Carga": "CARGA", "Lastre": "AGUA DE LASTRE A.L."}


def _n(v, decimales=3, signo=False):
    return f"{v:{'+' if signo else ''},.{decimales}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _zonas(contornos, filas):
    """Un polígono por contorno: en el perfil, los tanques de babor, centro y estribor comparten el suyo."""
    grupos = {}
    for nombre, puntos in contornos.items():
        grupos.setdefault(tuple(puntos), []).append(nombre)
    salida = []
    for puntos, nombres in grupos.items():
        tipos = [filas[n]["Tipo"] for n in nombres]
        # El doble fondo del nº 5 junta combustible en el centro y lastre en los lados: manda el rótulo del plano, lastre
        tipo = "Lastre" if "Lastre" in tipos else tipos[0]
        clase = CLASE.get(tipo) or ("ent" if nombres[0].startswith("Entrepuente") else "carga")
        datos = "<br>".join(
            f"{n}: {_n(VOLUMEN[n], 2)} m³, {_n(filas[n]['Peso_Max_Tm'], 2)} Tm, KG {_n(filas[n]['KG_m'], 2)} m, ⊗ {_n(filas[n]['XG_m'], 2, True)} m"
            for n in nombres)
        titulo = nombres[0] if len(nombres) == 1 else nombres[0].split(",")[0] if len({n.split(',')[0] for n in nombres}) == 1 else tipo
        salida.append(f'<polygon class="hz hz-{clase}" data-t="{escape(titulo)}" data-d="{escape(datos)}" points="{" ".join(f"{x},{y}" for x, y in puntos)}"/>')
    return "".join(salida)


def _linea(x, y1, y2, titulo, texto):
    return f'<line class="hl" data-t="{titulo}" data-d="{texto}" x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="transparent" stroke-width="9" style="cursor:help"/>'


def render_plano_sirius(df):
    filas = df.set_index("Compartimento").to_dict("index")
    leyenda = "".join(
        f'<span><span style="display:inline-block;width:11px;height:11px;background:rgba({c},0.45);border:1.5px solid {b};border-radius:2px;margin-right:5px;"></span>{t}</span>'
        for _, t, c, b in COLORES)
    popa = "Referencia vertical en popa, a 25,45 m de la maestra. Las distancias a popa son positivas."
    proa = "Referencia vertical en proa, a 25,45 m de la maestra. Las distancias a proa son negativas."
    maestra = "Sección media entre perpendiculares (50,90 m). Origen de las distancias longitudinales."
    incrusta(f"""<div style="font-family:Maestra,'Plus Jakarta Sans',sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:12px;padding:14px;">
{ESTILO}<style>#echo-tip {{ max-width:330px; }}</style>
<div style="text-align:center;font-weight:800;font-size:15px;letter-spacing:.04em;color:#0F172A;margin-bottom:8px;">DISPOSICIÓN GENERAL DEL BUQUE «SIRIUS»</div>
<svg viewBox="0 0 1400 347.2" style="display:block;width:100%;" xmlns="http://www.w3.org/2000/svg">
  <image href="data:image/png;base64,{_img_b64("assets/sirius_perfil.png")}" width="1400" height="347.2" preserveAspectRatio="none"/>
  {_zonas(SIRIUS_PERFIL, filas)}
  {_linea(103, 140, 347, "Perpendicular de popa (Ppp)", popa)}{_linea(726.5, 160, 347, "Cuaderna maestra (⊗)", maestra)}{_linea(1350, 100, 347, "Perpendicular de proa (Ppr)", proa)}
</svg>
<svg viewBox="0 0 1400 362.3" style="display:block;width:100%;margin-top:6px;" xmlns="http://www.w3.org/2000/svg">
  <image href="data:image/png;base64,{_img_b64("assets/sirius_planta.png")}" width="1400" height="362.3" preserveAspectRatio="none"/>
  {_zonas(SIRIUS_PLANTA, filas)}{_linea(744.5, 25, 340, "Cuaderna maestra (⊗)", maestra)}
</svg>
<div style="display:flex;justify-content:center;gap:14px;flex-wrap:wrap;margin-top:8px;font-size:10.5px;font-weight:700;color:#334155;">{leyenda}</div>
{GUION}
</div>{AJUSTE}""", height=560)

    datos = []
    for nombre, f in filas.items():
        p, z, x, y = f["Peso_Max_Tm"], f["KG_m"], f["XG_m"], f["YG_m"]
        datos.append((GRUPO[f["Tipo"]], nombre, _n(VOLUMEN[nombre]) if nombre in VOLUMEN else "—", _n(p), _n(z), _n(p * z),
                      _n(x, 3, True), _n(p * x, 3, True), _n(y, 3, True) if y else "—", _n(p * y, 3, True) if y else "—",
                      _n(f["FSM_max"], 2) if f["FSM_max"] else "—"))
    # La condición de verano, después de la carga, como en la tabla del Echo
    v = df[df["Tipo"] != "Lastre"]
    p, mz, mx = v["Peso_Max_Tm"].sum(), (v["Peso_Max_Tm"] * v["KG_m"]).sum(), (v["Peso_Max_Tm"] * v["XG_m"]).sum()
    datos.insert(len(v), ("DESPLAZ. VERANO", "Condición Desplazamiento Verano", "—", _n(p), _n(mz / p), _n(mz),
                          _n(mx / p, 3, True), _n(mx, 3, True), "—", "—", "—"))
    render_tabla("Buque «Sirius»", [
        ("Eslora entre perpendiculares", "50,90 m"), ("Manga de trazado", "9,50 m"), ("Puntal", "5,35 m"),
        ("Desplazamiento de verano", f"{_n(p, 2)} Tm"), ("Peso muerto", f"{_n(p - filas['Buque en rosca']['Peso_Max_Tm'], 2)} Tm"), ("Calado de verano", "4,20 m"),
    ], datos, "Mom. sup. libre<br>(Tm·m)", "filtro_tabla_sirius")
