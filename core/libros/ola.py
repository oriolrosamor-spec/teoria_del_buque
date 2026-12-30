from core.libro.paginas_libro import CAPITULOS_OLA, render_pagina_ola
from core.libros.lectura import abierta, render_capitulos
from core.libros.modulo import render_modulo
from core.olas_vista import render_olas

LIBRO = {
    "id": "ola",
    "titulo": "Ola trocoidal, movimientos y esfuerzo",
    "portada": "assets/portada_ola.jpg",
    "resumen": "La ola trocoidal, el balance y el cabeceo entre olas, y los esfuerzos del casco.",
    "datos": "Los 4 capítulos, con figuras que se animan, el apéndice y el simulador de olas",
    "boton": "Abrir el libro y el simulador",
    "listo": True,
    "nota": "El libro entero se lee en la pestaña «Capítulos»: los 4 capítulos, el apéndice y la bibliografía.",
    "edicion": "Iniciativa Digital Politècnica (UPC), Politext 71. Primera edición, 1998.",
}

# Título, página y apartados (título, página), como en el índice del libro
INDICE = [
    ("Ola trocoidal", 15, [
        ("Olas en la superficie libre de la mar", 15), ("Olas de gravedad", 15), ("Movimiento de las partículas de agua de las olas", 16),
        ("Características de las olas", 18), ("Altura de la ola significativa", 21), ("Velocidad y período de encuentro", 21),
        ("Formación de las olas generadas por el viento", 23), ("Olas regulares e irregulares", 26),
        ("Introducción al estudio teórico de las olas de gravedad", 27), ("Potencial de velocidad de las olas regulares de gravedad", 27),
        ("Teoría potencial de las olas regulares", 28), ("Teoría de la ola trocoidal", 42), ("Ola trocoidal", 42),
        ("Ecuaciones paramétricas de la ola trocoidal", 43), ("Geometría de la ola trocoidal", 44), ("Horizontales y verticales hidrodinámicas", 46)]),
    ("Hidrodinámica de la ola trocoidal", 49, [
        ("Ola estacionaria", 49), ("Triángulos de radios y de velocidades", 50), ("Condiciones hidrodinámicas de la ola trocoidal", 51),
        ("Presión sobre una superficie trocoidal", 52), ("Aceleración de las partículas de la superficie trocoidal", 57),
        ("Velocidad y período de propagación de la ola", 58), ("Disminución del radio orbital", 60), ("Línea horizontal de centros de órbitas", 65),
        ("Incrementos de la presión entre dos superficies trocoidales", 68), ("Energía de la ola", 71)]),
    ("Movimientos del buque", 79, [
        ("Introducción", 79), ("Movimientos del buque", 79), ("Movimiento armónico simple", 81), ("Balance, cabeceo y traslación vertical", 83),
        ("Oscilación y período", 84), ("Balance", 84), ("Balance en aguas tranquilas y sin resistencia", 85), ("Balance entre olas, sin resistencia", 93),
        ("Movimiento del buque entre olas debido al balance", 105), ("Sincronismo transversal", 109),
        ("Balance en aguas tranquilas, con resistencia", 115), ("Balance entre olas, con resistencia", 127),
        ("Movimiento de balance entre olas, con resistencia", 135), ("Efecto del amortiguamiento sobre el sincronismo", 139),
        ("Determinación de la estabilidad inicial del buque con el período doble de balance", 143),
        ("Balance del buque navegando entre olas de dirección constante cualquiera", 145),
        ("Movimiento de cabeceo entre olas, sin resistencia", 148), ("Movimiento de cabeceo entre olas, con resistencia", 157),
        ("Movimiento vertical del buque", 158), ("Acoplamiento entre los movimientos de balance y de cabeceo", 162)]),
    ("Esfuerzos del casco", 165, [
        ("Introducción", 165), ("Clasificación de las fuerzas sobre el casco del buque", 165),
        ("Esfuerzos longitudinales. Teoría de la flexión de la viga", 167), ("Momento flector máximo admisible", 170),
        ("Esfuerzos longitudinales sobre el buque en aguas tranquilas", 171), ("Buque entre olas. Ola trocoidal", 173), ("Curva de pesos", 177),
        ("Curva de empujes", 178), ("Curvas de cargas, esfuerzos cortantes y momento flector", 181), ("Cálculo de los esfuerzos longitudinales", 187),
        ("Momento flector: líneas de influencia", 189), ("Flecha de la flexión de la quilla", 196), ("Esfuerzos longitudinales horizontales", 198),
        ("Momento de torsión", 198)]),
]
APENDICES = [("Apéndice. Aplicación de los ordenadores: curvas de esfuerzos longitudinales y momento de torsión", 201)]


def _ultima(n):
    return INDICE[n][1] - 1 if n < len(INDICE) else 200


# Clave, antetítulo, título, páginas y nombre corto para los botones
PAGINAS = [(f"cap{c}", f"Capítulo {c}", INDICE[c - 1][0], f"Págs. {INDICE[c - 1][1]}–{_ultima(c)}", f"Capítulo {c}") for c in CAPITULOS_OLA] + [
    ("ap", "Apéndice", "Aplicación de los ordenadores: curvas de esfuerzos longitudinales y momento de torsión", "Págs. 201–205", "Apéndice"),
    ("bib", "Fuentes", "Bibliografía", "Págs. 207–208", "Bibliografía"),
]


def _render_capitulos():
    render_capitulos("ola", PAGINAS, render_pagina_ola)


def render():
    render_modulo(LIBRO, INDICE, APENDICES, {"Simulador de olas": render_olas, "Capítulos": _render_capitulos}, abierta(PAGINAS))
