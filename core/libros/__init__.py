"""Los tres libros de Teoría del buque de Joan Olivella Puig, un módulo por libro.

Cada módulo define LIBRO (la ficha que usa la tarjeta de la entrada) y, si el libro aún no
tiene contenido propio, su índice. Flotabilidad y estabilidad es el resto de app.py.
"""
from core.libros import flotabilidad, ola, varada

LIBROS = {m.LIBRO["id"]: m for m in (flotabilidad, varada, ola)}
