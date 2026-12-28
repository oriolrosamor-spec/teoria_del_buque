from pathlib import Path

import streamlit.components.v1 as components

from core.libro.test_cap1 import render_test_cap1

# Texto literal del libro y figuras interactivas: paginas/cap1/index.html
_pagina = components.declare_component(
    "libro_cap1", path=str(Path(__file__).parent / "paginas" / "cap1")
)


def render_capitulo_1():
    _pagina(key="libro_cap1")
    render_test_cap1()
