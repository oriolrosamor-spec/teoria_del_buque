import streamlit as st
from core.libro.cap1 import render_capitulo_1
from core.libro.cap2 import render_capitulo_2
from core.libro.paginas_libro import render_pagina

CAPITULOS_LIBRO = [
    ("Capítulo 1", "Definiciones, Dimensiones, Calados y Coeficientes de Formas", "Págs. 17–36 | Fórm. (1.1)–(1.20)"),
    ("Capítulo 2", "Plano de Formas: Líneas de Agua, Secciones Transversales y Longitudinales", "Págs. 37–42"),
    ("Capítulo 3", "Métodos Aproximados de Integración: Regla de Trapecios y Simpson", "Págs. 43–64 | Fórm. (3.1)–(3.15)"),
    ("Capítulo 4", "Arqueo de Buques (Convenio Internacional IMO 1969: GT y NT)", "Págs. 65–88"),
    ("Capítulo 5", "Francobordo y Líneas de Máxima Carga (Disco Plimsoll y PAD)", "Págs. 89–103"),
    ("Capítulo 6", "Calados, Asiento, Corrección CA, Tc y Problema de Río / Densidad", "Págs. 105–120 | Fórm. (6.1)–(6.29)"),
    ("Capítulo 7", "Movimiento del Centro de Gravedad (G) por Carga, Descarga y Traslado", "Págs. 121–137 | Fórm. (7.1)–(7.52)"),
    ("Capítulo 8", "Flotaciones Isocarenas y Teorema de Euler", "Págs. 139–149 | Fórm. (8.1)–(8.15)"),
    ("Capítulo 9", "Centro de Carena (KC, ⊗C) y Curvas Hidrostáticas", "Págs. 151–176 | Fórm. (9.1)–(9.70)"),
    ("Capítulo 10", "Estabilidad Inicial Transversal y Longitudinal (BM, GM, Mu y Balance)", "Págs. 177–207 | Fórm. (10.1)–(10.63)"),
    ("Capítulo 11", "Estabilidad a Grandes Escoras, Superficies Libres y Peso Suspendido", "Págs. 209–229 | Fórm. (11.1)–(11.40)"),
    ("Capítulo 12", "Estabilidad Dinámica, Moseley, Viento y Criterios IMO", "Págs. 231–241 | Fórm. (12.1)–(12.11)"),
    ("Capítulo 13", "Carga, Descarga, Puntos Indiferentes, Toneladas en Cabeza y Grano", "Págs. 243–263"),
]

def renderizar_libro_online():
    opciones = [f"{cap}: {titulo} ({ref})" for cap, titulo, ref in CAPITULOS_LIBRO]
    seleccion = st.selectbox("Selecciona el Capítulo del Manual (Joan Olivella Puig):", opciones, key="libro_cap_top")
    idx_sel = opciones.index(seleccion)
    st.markdown("---")
    if idx_sel == 0:
        render_capitulo_1()
    elif idx_sel == 1:
        render_capitulo_2()
    else:
        render_pagina(idx_sel + 1)
