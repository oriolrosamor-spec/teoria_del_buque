import streamlit as st

from core.inundacion_vista import render_inundacion
from core.libro.paginas_libro import CAPITULOS_VARADA, render_pagina_varada
from core.libros.modulo import render_modulo
from core.tarjetas import ir, tarjetas
from core.varada_vista import render_varada

LIBRO = {
    "id": "varada",
    "titulo": "Estabilidad, varada e inundación",
    "portada": "assets/portada_varada.jpg",
    "resumen": "Curvas hidrostáticas, estabilidad a grandes escoras y dinámica, varada, compartimentado e inundación.",
    "datos": "Los 10 capítulos, los buques Echo y Sirius y los simuladores de varada e inundación",
    "listo": True,
    "nota": "El libro entero se lee en la pestaña «Capítulos»: los 10 capítulos, la bibliografía y los dos apéndices.",
    "boton": "Abrir el libro y los simuladores",
    "edicion": "Edicions UPC, Politext 52. Primera edición, 1996.",
}

# Título, página y apartados (título, página), como en el índice del libro. Única diferencia: el 7.9 está
# impreso con la página 231, pero empieza en la 221 (lo confirman el índice alfabético y el capítulo 8, en la 225)
INDICE = [
    ("Curvas hidrostáticas", 17, [
        ("Condiciones de equilibrio de los buques", 17), ("Empuje y centro de carena", 18), ("Curvas hidrostáticas", 23),
        ("Calado en un punto cualquiera de la flotación", 32), ("Curvas de Bonjean", 34), ("Cálculo del desplazamiento", 35),
        ("Superficie mojada. Fórmulas aproximadas", 47)]),
    ("Flotabilidad", 53, [
        ("Inmersión producida al cargar o descargar un peso", 53), ("Centro de gravedad del buque", 54), ("Centro de carena", 59),
        ("Coordenadas de un peso a cargar para que el buque no tome ni asiento ni escora", 63),
        ("Generalización del Teorema de Euler para una inclinación isocarena", 64),
        ("Generalización del movimiento del centro de carena para una inclinación isocarena", 66),
        ("Propiedades de la superficie \"C\"", 71), ("Metacentros y radios metacéntricos mínimos y máximos", 73),
        ("Superficie \"R\". Metacentro y radio metacéntrico transversales de una rebanada", 77),
        ("Superficie \"F\". Metacentro y radio metacéntrico diferenciales", 84),
        ("Carenas simétricas, complementarias, suplementarias e interiores", 86)]),
    ("Estabilidad estática inicial", 87, [
        ("Estabilidad del buque", 87), ("Estabilidad estática transversal inicial", 88), ("Estabilidad estática longitudinal inicial", 95),
        ("Efecto de la inmersión paralela sobre la estabilidad transversal inicial", 102), ("Efectos del cambio de densidad del agua", 107),
        ("Efectos de la carga de un peso pequeño", 120),
        ("Análisis de los cambios en la estabilidad transversal debidos a la carga de un peso pequeño", 130),
        ("Análisis de los cambios en la estabilidad longitudinal debido a la carga de un peso pequeño", 135),
        ("Efecto del traslado de un peso sobre la estabilidad inicial", 136),
        ("Efecto de un peso suspendido sobre la estabilidad transversal", 140),
        ("Efecto de las superficies libres en la estabilidad transversal", 141)]),
    ("Estabilidad a grandes escoras. Ecuaciones", 145, [
        ("Introducción", 145), ("Movimiento del centro de carena sobre el plano de inclinación transversal", 145),
        ("Brazo y momento de estabilidad transversal a grandes ángulos de escora", 148), ("Estabilidad de formas y estabilidad de pesos", 152),
        ("Estabilidad a grandes escoras de un buque de costados verticales", 154), ("Altura metacéntrica generalizada", 159),
        ("Variación del brazo de estabilidad transversal debido a la carga o descarga de un peso pequeño", 161),
        ("Variación del brazo de estabilidad transversal debido al traslado de un peso", 166),
        ("Corrección al brazo y al momento adrizantes debida a las superficies libres de líquidos", 169)]),
    ("Estabilidad a grandes escoras. Curvas", 173, [
        ("Curva del centro de carena para escoras equivolúmenes", 173), ("Evoluta metacéntrica", 174),
        ("Diagrama polar de los brazos de estabilidad transversal", 176), ("Curvas de estabilidad estática", 177), ("Reserva de estabilidad", 184)]),
    ("Estabilidad a grandes escoras. Brazos", 189, [
        ("Métodos generalizados para calcular los brazos de los momentos adrizantes para un desplazamiento constante", 189),
        ("Método de Normand o de Benjamin Spence", 190), ("Método de Doyère", 191), ("Método de Doyère abreviado", 192),
        ("Método de Atwood", 194), ("Método de Barnes", 195), ("Método de Reech", 199), ("Curvas de brazos GZ", 200)]),
    ("Estabilidad dinámica", 205, [
        ("Estabilidad dinámica: definición y cálculo", 205), ("Ecuaciones del brazo dinámico", 207),
        ("Ecuación diferencial de la estabilidad dinámica", 211), ("Diagrama polar. Brazos dinámicos de estabilidad", 214),
        ("Curva de estabilidad dinámica", 215), ("Relación entre las curvas de estabilidad estática y dinámica", 216),
        ("Ángulo de equilibrio dinámico", 218), ("Efecto de un par escorante sobre la estabilidad dinámica", 220), ("Criterios de estabilidad", 221)]),
    ("Varada", 225, [
        ("Generalidades", 225), ("Cálculo de la reacción", 225), ("Efecto de la varada sobre los calados", 230),
        ("Efecto de la varada sobre la estabilidad transversal inicial", 231), ("Curva de la estabilidad inicial", 232),
        ("Efecto de la varada sobre la escora y la estabilidad transversal", 234), ("Operaciones para librar la varada", 235), ("Varada en dique", 241)]),
    ("Compartimentado", 243, [
        ("Generalidades", 243), ("Compartimentado del buque", 243), ("Cálculo de la eslora inundable", 245),
        ("Curvas de esloras inundables", 248), ("Utilización de las curvas de esloras inundables y admisibles", 252)]),
    ("Inundación", 253, [
        ("Consideraciones generales", 253), ("Clases de inundación", 253), ("Métodos de cálculo de la inundación", 254),
        ("Efectos de la inundación sobre los calados, escora y estabilidad", 256), ("Influencia de la permeabilidad", 261),
        ("Método de pérdida de empuje. Caso particular", 262), ("Método de pérdida de empuje", 275), ("Método del peso añadido", 291),
        ("Cálculo de los efectos por el método del peso añadido", 292),
        ("Caso práctico de pesos de libre comunicación transversal y longitudinal simultáneos", 299),
        ("Método de pérdida de empuje. Cálculo de la inmersión paralela con las curvas hidrostáticas", 300),
        ("Método del peso añadido. Cálculo de la inmersión paralela con las curvas hidrostáticas", 300)]),
]
APENDICES = [("Apéndice A. Buque Echo", 309), ("Apéndice B. Buque Sirius", 323)]


def _ultima(n):
    return INDICE[n][1] - 1 if n < len(INDICE) else 301


# Todo lo que se lee en la pestaña, por orden: clave, antetítulo, título, páginas y nombre corto para los botones
PAGINAS = [(f"cap{c}", f"Capítulo {c}", INDICE[c - 1][0], f"Págs. {INDICE[c - 1][1]}–{_ultima(c)}", f"Capítulo {c}") for c in CAPITULOS_VARADA] + [
    ("bib", "Fuentes", "Bibliografía", "Págs. 303–304", "Bibliografía"),
    ("apA", "Apéndice A", "Buque Echo", "Págs. 309–321", "Apéndice A"),
    ("apB", "Apéndice B", "Buque Sirius", "Págs. 323–337", "Apéndice B"),
]
CLAVES = [p[0] for p in PAGINAS]


def _pasos(clave, zona):
    """Página anterior, todas y siguiente."""
    i = CLAVES.index(clave)
    a, centro, b = st.columns([1, 2, 1], vertical_alignment="bottom")
    if i:
        a.button(f"← {PAGINAS[i - 1][4]}", key=f"varada_antes_{zona}", on_click=ir, args=(CLAVES[i - 1],), width="stretch")
    centro.button("Todos los capítulos", key=f"varada_todos_{zona}", on_click=ir, args=("capitulos",), width="stretch")
    if i < len(PAGINAS) - 1:
        b.button(f"{PAGINAS[i + 1][4]} →", key=f"varada_sigue_{zona}", on_click=ir, args=(CLAVES[i + 1],), width="stretch")


def _render_capitulos():
    ver = st.query_params.get("ver", "")
    if ver not in CLAVES:
        tarjetas([(clave, titulo, paginas, None, ante) for clave, ante, titulo, paginas, _ in PAGINAS], "libro")
        return
    _pasos(ver, "arriba")
    render_pagina_varada(ver)
    _pasos(ver, "abajo")


def render():
    render_modulo(LIBRO, INDICE, APENDICES, {"Simulador de varada": render_varada, "Simulador de inundación": render_inundacion,
                                             "Capítulos": _render_capitulos},
                  "Capítulos" if st.query_params.get("ver", "") in [*CLAVES, "capitulos"] else None)
