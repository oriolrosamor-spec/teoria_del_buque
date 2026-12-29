"""Entrada al libro Flotabilidad y estabilidad: una tarjeta por capítulo y otra por herramienta."""
import streamlit as st

from core.libro_online import CAPITULOS_LIBRO
from core.tarjetas import ir, tarjetas

# id: (título, qué se puede hacer, icono)
HERRAMIENTAS = {
    "simulador": ("Simulador de calados", "Carga bodegas y tanques y mira cómo responde el buque.", ":material/directions_boat:"),
    "condicion": ("Condición de carga y curva GZ", "Pesos, calados finales, escora, brazos GZ y criterio IMO.", ":material/balance:"),
    "calados": ("Calados y asiento", "De los calados leídos al desplazamiento del buque.", ":material/straighten:"),
    "rio": ("Permiso de río y densidad", "Cuánto cambia el calado al pasar de mar a río.", ":material/water_drop:"),
    "curvas": ("Curvas hidrostáticas", "La lámina del libro, la tabla y el valor a cualquier calado.", ":material/show_chart:"),
    "general": ("Disposición general", "Bodegas, tanques y cubiertas del Sirius y del Echo.", ":material/map:"),
    "formas": ("Plano de formas", "Líneas de agua, secciones y longitudinales.", ":material/architecture:"),
    "formulario": ("Formulario", "Las fórmulas del libro, a mano.", ":material/functions:"),
}

# Herramientas con las que se practica cada capítulo
PRACTICA = {1: ["general"], 2: ["formas"], 3: ["formas"], 6: ["calados", "rio"], 7: ["condicion", "simulador"], 8: ["calados"], 9: ["curvas"],
            10: ["condicion", "curvas"], 11: ["condicion"], 12: ["condicion"], 13: ["simulador", "condicion"]}


def vista():
    """La vista pedida en la dirección; None es la portada del libro."""
    ver = st.query_params.get("ver")
    return ver if ver in HERRAMIENTAS or ver in {f"cap{n}" for n in range(1, len(CAPITULOS_LIBRO) + 1)} else None


def _a_la_portada():
    st.query_params.pop("ver", None)


def boton_portada():
    st.sidebar.button("← Capítulos y herramientas", key="portada_libro", on_click=_a_la_portada, width="stretch")


def _seccion(texto, nota):
    st.markdown(f'<h3 style="margin:1rem 0 0;padding:0;font-size:1.3rem;font-weight:700;color:#1E2428;">{texto}</h3><p style="margin:.2rem 0 .4rem;color:#4A565C;">{nota}</p>', unsafe_allow_html=True)


def tarjetas_herramientas(activa=None):
    # Dentro de una herramienta, cortas y siempre a mano para pasar a otra
    tarjetas([(k, nombre, "" if activa else texto, icono, "") for k, (nombre, texto, icono) in HERRAMIENTAS.items()], "util_corta" if activa else "util", activa)


def render_portada():
    _seccion("El libro", "Los 13 capítulos de Joan Olivella Puig, con gráficos que se pueden mover.")
    tarjetas([(f"cap{i}", nombre, ref.split(" | ")[0], None, cap) for i, (cap, nombre, ref) in enumerate(CAPITULOS_LIBRO, 1)], "libro")
    _seccion("Cálculo, planos y tablas", "Con los buques Sirius y Echo del Apéndice I.")
    tarjetas_herramientas()


def _elegido():
    ir(f"cap{st.session_state['libro_cap_top'] + 1}")


def _pasos(n, zona):
    """Anterior y siguiente; arriba, además, la lista de capítulos."""
    a, centro, b = st.columns([1, 3, 1], vertical_alignment="bottom")
    if n > 1:
        a.button(f"← Capítulo {n - 1}", key=f"antes_{zona}", on_click=ir, args=(f"cap{n - 1}",), width="stretch")
    if n < len(CAPITULOS_LIBRO):
        b.button(f"Capítulo {n + 1} →", key=f"sigue_{zona}", on_click=ir, args=(f"cap{n + 1}",), width="stretch")
    if zona == "arriba":
        st.session_state["libro_cap_top"] = n - 1
        centro.selectbox("Capítulo", range(len(CAPITULOS_LIBRO)), format_func=lambda i: f"{CAPITULOS_LIBRO[i][0]}: {CAPITULOS_LIBRO[i][1]}", key="libro_cap_top", on_change=_elegido)
    else:
        centro.button("Todos los capítulos y herramientas", key="todo_abajo", on_click=_a_la_portada, width="stretch")


def render_capitulo(n, pinta):
    _pasos(n, "arriba")
    if n in PRACTICA:
        with st.container(horizontal=True, vertical_alignment="center", key="practica"):
            st.markdown("**Practícalo con:**", width="content")
            for k in PRACTICA[n]:
                st.button(HERRAMIENTAS[k][0], key=f"practica_{k}", icon=HERRAMIENTAS[k][2], on_click=ir, args=(k,))
    pinta(n)
    _pasos(n, "abajo")
