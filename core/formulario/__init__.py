from core.formulario.despejes_inversos import render_despejes_inversos
import streamlit as st
from core.marco import titulo
from core.formulario.tema1 import render_tema_1
from core.formulario.tema3_4_5 import render_tema_3_4_5
from core.formulario.tema6_7 import render_tema_6_7
from core.formulario.tema8_9 import render_tema_8_9
from core.formulario.tema10 import render_tema_10
from core.formulario.tema11_12 import render_tema_11_12
from core.formulario.tema13 import render_tema_13

def renderizar_tab_formulario():
    titulo("Formulario Completo con Resolución — Joan Olivella Puig")
    st.caption("Selecciona el tema del manual para desplegar todas sus fórmulas numeradas y resolverlas al instante.")

    temas = {
        "Tema 1: Definiciones, Calados y Coeficientes de Formas (Fórm. 1.1 – 1.20)": render_tema_1,
        "Temas 3, 4 y 5: Trapecios, Simpson, Arqueo IMO 69 y Líneas de Carga": render_tema_3_4_5,
        "Temas 6 y 7: Calados, Asiento, Densidad/Río y Movimiento de G": render_tema_6_7,
        "Temas 8 y 9: Isocarenas y Centro de Carena (KC, XC)": render_tema_8_9,
        "Tema 10: Estabilidad Inicial Transversal y Longitudinal (BM, GM, Mu, Balance)": render_tema_10,
        "Temas 11 y 12: Grandes Escoras, Superficies Libres, Peso Suspendido y Dinámica": render_tema_11_12,
        "Tema 13: Carga/Descarga, Puntos Indiferentes, Toneladas en Cabeza y Grano": render_tema_13,
        "Despejes Inversos: Calcular Pesos, Distancias y Volúmenes Objetivo": render_despejes_inversos,
    }

    seleccion = st.selectbox("Selecciona el Capítulo / Tema:", list(temas.keys()))
    st.markdown("---")
    temas[seleccion]()
