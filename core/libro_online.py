import streamlit as st
from core.libro.cap1 import render_capitulo_1
from core.libro.cap2 import render_capitulo_2

CAPITULOS_LIBRO = [
    ("Capítulo 1", "Definiciones, Dimensiones, Calados y Coeficientes de Formas", "Págs. 17–36 | Fórm. (1.1)–(1.20)"),
    ("Capítulo 2", "Plano de Formas: Líneas de Agua, Secciones Transversales y Longitudinales", "Págs. 37–52"),
    ("Capítulo 3", "Métodos Aproximados de Integración: Regla de Trapecios y Simpson", "Fórmulas (3.1) – (3.8)"),
    ("Capítulo 4", "Arqueo de Buques (Convenio Internacional IMO 1969: GT y NT)", "Fórmulas (4.1) – (4.4)"),
    ("Capítulo 5", "Francobordo y Líneas de Máxima Carga (Disco Plimsoll y PAD)", "Fórmulas (5.1) – (5.4)"),
    ("Capítulo 6", "Calados, Asiento, Corrección CA, Tc y Problema de Río / Densidad", "Fórmulas (6.1) – (6.12)"),
    ("Capítulo 7", "Movimiento del Centro de Gravedad (G) por Carga, Descarga y Traslado", "Fórmulas (7.1) – (7.6)"),
    ("Capítulo 8", "Flotaciones Isocarenas y Teorema de Euler", "Fórmulas (8.1) – (8.9)"),
    ("Capítulo 9", "Centro de Carena (KC, ⊗C) y Curvas Hidrostáticas", "Fórmulas (9.1) – (9.12)"),
    ("Capítulo 10", "Estabilidad Inicial Transversal y Longitudinal (BM, GM, Mu y Balance)", "Fórmulas (10.1) – (10.20)"),
    ("Capítulo 11", "Estabilidad a Grandes Escoras, Superficies Libres y Peso Suspendido", "Fórmulas (11.1) – (11.13)"),
    ("Capítulo 12", "Estabilidad Dinámica, Moseley, Viento y Criterios IMO", "Fórmulas (12.1) – (12.5)"),
    ("Capítulo 13", "Carga, Descarga, Puntos Indiferentes, Toneladas en Cabeza y Grano", "Fórmulas (13.1) – (13.8)"),
]

def renderizar_libro_online():
    opciones = [f"{cap}: {titulo} ({ref})" for cap, titulo, ref in CAPITULOS_LIBRO]
    seleccion = st.selectbox("Selecciona el Capítulo del Manual (Joan Olivella Puig):", opciones, key="libro_cap_top")
    idx_sel = opciones.index(seleccion)
    cap_id, cap_titulo, cap_ref = CAPITULOS_LIBRO[idx_sel]
    st.markdown("---")
    if idx_sel == 0:
        render_capitulo_1()
    elif idx_sel == 1:
        render_capitulo_2()
    else:
        st.markdown(f"### {cap_id} — {cap_titulo}")
        st.caption(cap_ref)
        st.info("Capítulo preparado en el índice. Pásame las páginas correspondientes cuando quieras que lo redactemos íntegro.")
