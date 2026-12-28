from pathlib import Path

import streamlit.components.v1 as components

# Texto literal del libro y figuras interactivas: paginas/capN/index.html
_PAGINAS = {
    n: components.declare_component(
        f"libro_cap{n}", path=str(Path(__file__).parent / "paginas" / f"cap{n}")
    )
    for n in range(3, 14)
}


def render_pagina(n):
    _PAGINAS[n](key=f"libro_cap{n}")
