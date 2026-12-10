import base64, os
import streamlit.components.v1 as components

COLORES_TIPO = {"Combustible": "#C68B59", "Consumos": "#38BDF8", "Lastre": "#1D4ED8", "Carga": "#4ADE80", "Fijo": "#94A3B8"}

def _b64(nombre):
    ruta = os.path.join(os.path.dirname(__file__), "..", "assets", nombre)
    return base64.b64encode(open(ruta, "rb").read()).decode() if os.path.exists(ruta) else ""

# Polígonos ajustados al marco real de cada compartimento (x,y normalizados 0..1)
POLY_ECHO_PERF = {
    "Pique de Popa": [(0.068,0.505),(0.114,0.505),(0.114,0.765),(0.095,0.765),(0.088,0.650),(0.072,0.610)],
    "Tanque 13 Combustible": [(0.114,0.722),(0.308,0.722),(0.308,0.765),(0.114,0.765)],
    "Tanque 14 Combustible": [(0.114,0.722),(0.308,0.722),(0.308,0.765),(0.114,0.765)],
    "Tanque 15 Combustible": [(0.308,0.505),(0.344,0.505),(0.344,0.565),(0.308,0.565)],
    "Tanque 16 Combustible": [(0.308,0.505),(0.344,0.505),(0.344,0.565),(0.308,0.565)],
    "Entrepuente N3": [(0.344,0.505),(0.510,0.505),(0.510,0.565),(0.344,0.565)],
    "Bodega N3": [(0.308,0.565),(0.510,0.565),(0.510,0.722),(0.308,0.722)],
    "Tanque 11 Combustible": [(0.308,0.722),(0.405,0.722),(0.405,0.765),(0.308,0.765)],
    "Tanque 12 Combustible": [(0.308,0.722),(0.405,0.722),(0.405,0.765),(0.308,0.765)],
    "Tanque 7 Agua Dulce": [(0.405,0.722),(0.510,0.722),(0.510,0.765),(0.405,0.765)],
    "Tanque 8 Agua Dulce": [(0.405,0.722),(0.510,0.722),(0.510,0.765),(0.405,0.765)],
    "Deep Tank Central Br": [(0.510,0.565),(0.575,0.565),(0.575,0.722),(0.510,0.722)],
    "Deep Tank Central Er": [(0.510,0.565),(0.575,0.565),(0.575,0.722),(0.510,0.722)],
    "Tanque 5 Lastre Br": [(0.510,0.722),(0.575,0.722),(0.575,0.765),(0.510,0.765)],
    "Tanque 6 Lastre Er": [(0.510,0.722),(0.575,0.722),(0.575,0.765),(0.510,0.765)],
    "Entrepuente N2": [(0.575,0.505),(0.716,0.505),(0.716,0.565),(0.575,0.565)],
    "Bodega N2": [(0.575,0.565),(0.716,0.565),(0.716,0.722),(0.575,0.722)],
    "Tanque 3 Lastre Br": [(0.575,0.722),(0.716,0.722),(0.716,0.765),(0.575,0.765)],
    "Tanque 4 Lastre Er": [(0.575,0.722),(0.716,0.722),(0.716,0.765),(0.575,0.765)],
    "Entrepuente N1": [(0.716,0.495),(0.850,0.495),(0.850,0.565),(0.716,0.565)],
    "Bodega N1": [(0.716,0.565),(0.850,0.565),(0.850,0.722),(0.716,0.722)],
    "Tanque 1 Lastre Br": [(0.716,0.722),(0.850,0.722),(0.850,0.765),(0.716,0.765)],
    "Tanque 2 Lastre Er": [(0.716,0.722),(0.850,0.722),(0.850,0.765),(0.716,0.765)],
    "Deep Tank Proa": [(0.850,0.565),(0.906,0.565),(0.906,0.765),(0.850,0.765)],
    "Pique de Proa": [(0.906,0.490),(0.972,0.490),(0.945,0.765),(0.906,0.765)]
}
POLY_ECHO_PLAN = {
    "Tanque 9 Agua Dulce": [(0.305,0.105),(0.326,0.105),(0.326,0.185),(0.305,0.185)],
    "Tanque 15 Combustible": [(0.305,0.185),(0.344,0.185),(0.344,0.275),(0.305,0.275)],
    "Tanque 16 Combustible": [(0.305,0.275),(0.344,0.275),(0.344,0.365),(0.305,0.365)],
    "Tanque 10 Agua Dulce": [(0.305,0.365),(0.326,0.365),(0.326,0.445),(0.305,0.445)],
    "Entrepuente N3": [(0.344,0.108),(0.510,0.102),(0.510,0.448),(0.344,0.442)],
    "Entrepuente N2": [(0.510,0.102),(0.712,0.108),(0.712,0.442),(0.510,0.448)],
    "Entrepuente N1": [(0.712,0.108),(0.875,0.165),(0.875,0.385),(0.712,0.442)],
    "Pique de Popa": [(0.080,0.680),(0.105,0.650),(0.105,0.830),(0.080,0.800)],
    "Bodega N3": [(0.305,0.555),(0.510,0.548),(0.510,0.932),(0.305,0.925)],
    "Deep Tank Central Br": [(0.510,0.548),(0.575,0.548),(0.575,0.740),(0.510,0.740)],
    "Deep Tank Central Er": [(0.510,0.740),(0.575,0.740),(0.575,0.932),(0.510,0.932)],
    "Bodega N2": [(0.575,0.548),(0.712,0.562),(0.712,0.918),(0.575,0.932)],
    "Bodega N1": [(0.712,0.562),(0.842,0.625),(0.842,0.855),(0.712,0.918)],
    "Deep Tank Proa": [(0.842,0.625),(0.895,0.665),(0.895,0.815),(0.842,0.855)],
    "Pique de Proa": [(0.895,0.665),(0.965,0.740),(0.895,0.815)]
}
POLY_SIRIUS_PERF = {
    "Tanque 11 Popa AD": [(0.078,0.635),(0.148,0.635),(0.148,0.840),(0.105,0.840),(0.088,0.740)],
    "Tanque 10 Br GO": [(0.156,0.655),(0.212,0.655),(0.212,0.875),(0.156,0.855)],
    "Tanque 10 Er GO": [(0.156,0.655),(0.212,0.655),(0.212,0.875),(0.156,0.855)],
    "Entrepuente N2 Refrig": [(0.312,0.585),(0.426,0.585),(0.426,0.730),(0.312,0.730)],
    "Bodega N2 Refrig": [(0.312,0.730),(0.426,0.730),(0.426,0.895),(0.312,0.895)],
    "Tanque 5 Central GO": [(0.312,0.898),(0.440,0.898),(0.440,0.952),(0.312,0.952)],
    "Entrepuente N1": [(0.426,0.585),(0.848,0.578),(0.848,0.730),(0.426,0.730)],
    "Bodega N1": [(0.426,0.730),(0.848,0.730),(0.848,0.895),(0.426,0.895)],
    "Tanque 4 Central Lastre": [(0.440,0.898),(0.575,0.898),(0.575,0.952),(0.440,0.952)],
    "Tanque 3 Central Lastre": [(0.575,0.898),(0.715,0.898),(0.715,0.952),(0.575,0.952)],
    "Tanque 2 Br Lastre": [(0.715,0.898),(0.852,0.898),(0.852,0.952),(0.715,0.952)],
    "Tanque 2 Er Lastre": [(0.715,0.898),(0.852,0.898),(0.852,0.952),(0.715,0.952)],
    "Tanque 1 Central Lastre": [(0.852,0.555),(0.898,0.550),(0.898,0.950),(0.852,0.950)],
    "Tanque 0 Rasel Proa": [(0.898,0.515),(0.968,0.505),(0.915,0.945),(0.898,0.945)]
}
POLY_SIRIUS_PLAN = {
    "Tanque 11 Popa AD": [(0.145,0.525),(0.212,0.440),(0.212,0.720),(0.145,0.635)],
    "Tanque 10 Br GO": [(0.216,0.440),(0.275,0.398),(0.275,0.522),(0.216,0.522)],
    "Tanque 10 Er GO": [(0.216,0.635),(0.275,0.635),(0.275,0.758),(0.216,0.715)],
    "Tanque 9 Agua Dulce Ctro": [(0.216,0.522),(0.248,0.522),(0.248,0.635),(0.216,0.635)],
    "Tanque 8 Lubricante Br": [(0.275,0.460),(0.318,0.460),(0.318,0.578),(0.275,0.578)],
    "Tanque 8 Lubricante Er": [(0.275,0.578),(0.318,0.578),(0.318,0.695),(0.275,0.695)],
    "Tanque 6 Br GO": [(0.292,0.392),(0.368,0.375),(0.368,0.518),(0.292,0.518)],
    "Tanque 6 Er GO": [(0.292,0.638),(0.368,0.638),(0.368,0.782),(0.292,0.765)],
    "Tanque 7 Central GO": [(0.338,0.538),(0.368,0.538),(0.368,0.620),(0.338,0.620)],
    "Tanque 5 Lastre Br": [(0.368,0.375),(0.488,0.362),(0.488,0.478),(0.368,0.478)],
    "Tanque 5 Central GO": [(0.368,0.478),(0.488,0.478),(0.488,0.680),(0.368,0.680)],
    "Tanque 5 Lastre Er": [(0.368,0.680),(0.488,0.680),(0.488,0.795),(0.368,0.782)],
    "Tanque 4 Central Lastre": [(0.488,0.362),(0.615,0.368),(0.615,0.788),(0.488,0.795)],
    "Tanque 3 Central Lastre": [(0.615,0.368),(0.745,0.398),(0.745,0.758),(0.615,0.788)],
    "Tanque 2 Br Lastre": [(0.745,0.398),(0.870,0.475),(0.870,0.578),(0.745,0.578)],
    "Tanque 2 Er Lastre": [(0.745,0.578),(0.870,0.578),(0.870,0.682),(0.745,0.758)],
    "Tanque 1 Central Lastre": [(0.870,0.475),(0.912,0.512),(0.912,0.645),(0.870,0.682)],
    "Tanque 0 Rasel Proa": [(0.912,0.512),(0.968,0.578),(0.912,0.645)]
}

def renderizar_tanques_svg(buque, df_editado, cpp, cpr, kg_corr, *args):
    es_echo = "Echo" in buque
    b64_perf = _b64("echo_perfil.png" if es_echo else "sirius_perfil.png")
    b64_plan = _b64("echo_planta.png" if es_echo else "sirius_planta.png")
    poly_perf = POLY_ECHO_PERF if es_echo else POLY_SIRIUS_PERF
    poly_plan = POLY_ECHO_PLAN if es_echo else POLY_SIRIUS_PLAN
    w_svg, h_perf = 860.0, (245.0 if es_echo else 220.0)
    h_plan = (280.0 if es_echo else 225.0)

    els_perf, els_plan, hits_perf, hits_plan = [], [], [], []
    for idx, row in df_editado.iterrows():
        comp = str(row["Compartimento"]).strip()
        p_max, p_act = float(row["Peso_Max_Tm"]), float(row["Peso_Actual_Tm"])
        pct = min(max(p_act / p_max, 0.0), 1.0) if p_max > 0 else 0.0
        color = COLORES_TIPO.get(str(row["Tipo"]), "#94A3B8")
        tip = f"{comp} ({row['Tipo']}): {p_act:.1f} / {p_max:.1f} Tm ({pct*100:.0f}%) | KG={row['KG_m']}m | XG={row['XG_m']}m"

        if comp in poly_perf:
            pts = poly_perf[comp]
            pts_str = " ".join(f"{x*w_svg:.1f},{y*h_perf:.1f}" for x, y in pts)
            ys = [y * h_perf for _, y in pts]
            y_min, y_max = min(ys), max(ys)
            rh = (y_max - y_min) * pct
            cid = f"cp_{idx}"
            if pct > 0:
                els_perf.append(f'<clipPath id="{cid}"><polygon points="{pts_str}"/></clipPath><rect x="0" y="{y_max-rh:.1f}" width="{w_svg}" height="{rh:.1f}" fill="{color}" fill-opacity="0.72" clip-path="url(#{cid})"/>')
            hits_perf.append(f'<polygon class="tq-hit" points="{pts_str}" onmouseover="document.getElementById(\'tq-info\').innerText=\'{tip}\'"><title>{tip}</title></polygon>')

        if comp in poly_plan:
            pts = poly_plan[comp]
            pts_str = " ".join(f"{x*w_svg:.1f},{y*h_plan:.1f}" for x, y in pts)
            if pct > 0:
                els_plan.append(f'<polygon points="{pts_str}" fill="{color}" fill-opacity="{0.28+0.52*pct:.2f}"/>')
            hits_plan.append(f'<polygon class="tq-hit" points="{pts_str}" onmouseover="document.getElementById(\'tq-info\').innerText=\'{tip}\'"><title>{tip}</title></polygon>')

    html = f"""<div style="font-family:sans-serif;background:#F7F9FA;border:1px solid #DCE4E8;border-radius:8px;padding:12px;">
    <style>.tq-hit{{fill:transparent;stroke:transparent;cursor:pointer;}}.tq-hit:hover{{stroke:#0086C3;stroke-width:2;fill:rgba(0,134,195,0.12);}}</style>
    <div style="display:flex;justify-content:space-between;margin-bottom:8px;font-size:13px;font-weight:700;color:#414B50;">
      <span>Disposición Real (Pasa el ratón sobre cualquier tanque) — {buque}</span>
      <span><b style="color:#C68B59;">■</b> Combustible &nbsp;<b style="color:#38BDF8;">■</b> Agua &nbsp;<b style="color:#1D4ED8;">■</b> Lastre &nbsp;<b style="color:#4ADE80;">■</b> Carga</span>
    </div>
    <svg viewBox="0 0 {w_svg:.0f} {h_perf:.0f}" width="100%" height="{h_perf:.0f}" xmlns="http://w3.org" style="background:#FFF;border-radius:6px;margin-bottom:8px;">
      {"".join(els_perf)}<image href="data:image/png;base64,{b64_perf}" x="0" y="0" width="{w_svg:.0f}" height="{h_perf:.0f}" preserveAspectRatio="none" style="mix-blend-mode:multiply;pointer-events:none;"/>{"".join(hits_perf)}
    </svg>
    <svg viewBox="0 0 {w_svg:.0f} {h_plan:.0f}" width="100%" height="{h_plan:.0f}" xmlns="http://w3.org" style="background:#FFF;border-radius:6px;">
      {"".join(els_plan)}<image href="data:image/png;base64,{b64_plan}" x="0" y="0" width="{w_svg:.0f}" height="{h_plan:.0f}" preserveAspectRatio="none" style="mix-blend-mode:multiply;pointer-events:none;"/>{"".join(hits_plan)}
    </svg><div id="tq-info" style="margin-top:6px;padding:6px 10px;background:#E2E8F0;border-radius:5px;font-size:12px;font-weight:600;color:#1E2428;">Pasa el puntero del ratón sobre cualquier tanque o bodega para ver sus datos...</div></div>"""
    html = html.replace("</div>'''", "<div id=\"tq-info\" style=\"margin-top:6px;padding:6px 10px;background:#E2E8F0;border-radius:5px;font-size:12px;font-weight:600;color:#1E2428;\">Pasa el puntero del ratón sobre cualquier tanque o bodega para ver sus datos...</div></div>'''")
    components.html(html, height=int(h_perf + h_plan + 98))
