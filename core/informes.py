import io
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd
import streamlit as st
from core.calados import interpolar_ch

def renderizar_exportador_sidebar(buque, epp, manga, puntal, c_verano, df_ch, df_tanques, condicion, datos_pdf):
    st.sidebar.markdown("---")
    st.sidebar.subheader("Exportar Memoria de Cálculo")

    hidro_v = interpolar_ch(df_ch, c_verano)
    ahora = datetime.now(ZoneInfo("Europe/Madrid"))
    fecha_str = ahora.strftime("%d/%m/%Y %H:%M")

    # 0. Informe en PDF
    try:
        from core.informe_pdf import generar_pdf
        pdf = generar_pdf(buque, fecha_str, **datos_pdf)
    except ModuleNotFoundError:  # la app se está actualizando y fpdf2 aún no está instalada
        pdf = None
    if pdf:
        st.sidebar.download_button(
            label="Descargar Informe PDF (.pdf)",
            data=pdf,
            file_name=f"Informe_{buque.replace(' ', '_')}_{ahora:%Y%m%d}.pdf",
            mime="application/pdf",
            width='stretch'
        )

    # 1. Generar Excel completo en memoria
    buffer_xlsx = io.BytesIO()
    with pd.ExcelWriter(buffer_xlsx, engine="openpyxl") as writer:
        df_resumen = pd.DataFrame({
            "Parámetro": [
                "Buque de Referencia", "Fecha de Cálculo", "Eslora entre Perpendiculares (Epp)",
                "Manga (M)", "Puntal (D)", "Calado de Verano (Cv)",
                "Desplazamiento Verano (Δ)", "Tc en Verano", "Momento Unitario (Mu)",
                "Permiso Agua Dulce (PAD)"
            ],
            "Valor": [
                buque, fecha_str, f"{epp:.2f} m",
                f"{manga:.2f} m", f"{puntal:.2f} m", f"{c_verano:.2f} m",
                f"{float(hidro_v['Despl']):,.1f} Tm", f"{float(hidro_v['Tc']):.2f} Tm/cm",
                f"{float(hidro_v['Mu']):.2f} Tm·m/cm",
                f"{float(hidro_v['Despl'])/(40.0*float(hidro_v['Tc'])):.2f} cm"
            ]
        })
        df_resumen.to_excel(writer, sheet_name="Memoria_Tecnica", index=False)
        pd.DataFrame({"Parámetro": list(condicion), "Valor": list(condicion.values())}).to_excel(writer, sheet_name="Condicion_Actual", index=False)
        df_ch.to_excel(writer, sheet_name="Curvas_Hidrostaticas", index=False)
        df_tanques.to_excel(writer, sheet_name="Capacidades_Tanques", index=False)

    st.sidebar.download_button(
        label="Descargar Informe Excel (.xlsx)",
        data=buffer_xlsx.getvalue(),
        file_name=f"Informe_{buque.replace(' ', '_')}_{ahora:%Y%m%d}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        width='stretch'
    )

    # 2. Generar Ficha Técnica HTML imprimible (Guardar como PDF con Cmd+P)
    filas = list(condicion.items())
    filas_condicion = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in filas)
    html_informe = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>Informe {buque}</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 35px; color: #2C3539; }}
  h1 {{ color: #0086C3; border-bottom: 3px solid #0086C3; padding-bottom: 6px; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 16px; }}
  th, td {{ border: 1px solid #CBD5E1; padding: 8px 12px; text-align: left; }}
  th {{ background: #414B50; color: #FFFFFF; }}
</style></head><body>
  <h1>Memoria Técnica de Flotabilidad y Estabilidad — {buque}</h1>
  <p><strong>Referencia Académica:</strong> Teoría del Buque (Joan Olivella Puig — Edicions UPC) | <strong>Fecha:</strong> {fecha_str}</p>
  <table>
    <tr><th>Dimensión / Parámetro</th><th>Valor</th><th>Parámetro Hidrostático (Cv)</th><th>Valor</th></tr>
    <tr><td>Eslora entre Perpendiculares (Epp)</td><td>{epp:.2f} m</td><td>Desplazamiento Verano (Δ)</td><td>{float(hidro_v['Despl']):,.1f} Tm</td></tr>
    <tr><td>Manga (M)</td><td>{manga:.2f} m</td><td>Toneladas por cm (Tc)</td><td>{float(hidro_v['Tc']):.2f} Tm/cm</td></tr>
    <tr><td>Puntal (D)</td><td>{puntal:.2f} m</td><td>Momento Unitario (Mu)</td><td>{float(hidro_v['Mu']):.2f} Tm·m/cm</td></tr>
    <tr><td>Calado de Verano (Cv)</td><td>{c_verano:.2f} m</td><td>Permiso Agua Dulce (PAD)</td><td>{float(hidro_v['Despl'])/(40.0*float(hidro_v['Tc'])):.2f} cm</td></tr>
  </table>
  <h2>Condición de carga actual</h2>
  <table><tr><th>Dato</th><th>Valor</th></tr>{filas_condicion}</table>
  <p style="margin-top:20px; font-size:0.85rem; color:#64748B;">Consejo: Ábrela en el navegador y pulsa Ctrl + P (Cmd + P en Mac) para guardar esta ficha directamente como documento PDF.</p>
</body></html>"""

    st.sidebar.download_button(
        label="Descargar Ficha para imprimir (.html)",
        data=html_informe.encode("utf-8"),
        file_name=f"Ficha_Tecnica_{buque.replace(' ', '_')}.html",
        mime="text/html",
        width='stretch'
    )
