from pathlib import Path

import streamlit.components.v1 as components

_AQUI = Path(__file__).parent


def _paginas(prefijo, carpeta, capitulos):
    return {n: components.declare_component(f"{prefijo}{n}", path=str(_AQUI / carpeta / f"cap{n}")) for n in capitulos}


# Texto literal del libro y figuras interactivas: paginas/capN/index.html (primer libro)
# y paginas_varada/capN/index.html (Estabilidad, varada e inundación)
_PAGINAS = _paginas("libro_cap", "paginas", range(3, 14))
CAPITULOS_VARADA = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
_PAGINAS_VARADA = _paginas("varada_cap", "paginas_varada", CAPITULOS_VARADA)


def render_pagina(n):
    _PAGINAS[n](key=f"libro_cap{n}")


def render_pagina_varada(n):
    _PAGINAS_VARADA[n](key=f"varada_cap{n}")
