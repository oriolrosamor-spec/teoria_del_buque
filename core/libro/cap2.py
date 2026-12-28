from pathlib import Path

import streamlit.components.v1 as components

# Texto literal del libro y figuras interactivas: paginas/cap2/index.html
_pagina = components.declare_component(
    "libro_cap2", path=str(Path(__file__).parent / "paginas" / "cap2")
)


def render_capitulo_2():
    _pagina(key="libro_cap2")
