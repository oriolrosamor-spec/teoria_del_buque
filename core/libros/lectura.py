"""Pestaña «Capítulos» de un libro: tarjetas con todo lo que se lee y, dentro de cada página, botones de anterior y siguiente."""
import streamlit as st

from core.tarjetas import ir, tarjetas


def abierta(paginas):
    """Pestaña que hay que abrir según la dirección (?ver=...)."""
    return "Capítulos" if st.query_params.get("ver", "") in [*(p[0] for p in paginas), "capitulos"] else None


def _pasos(libro, paginas, i, zona):
    """Página anterior, todas y siguiente."""
    a, centro, b = st.columns([1, 2, 1], vertical_alignment="bottom")
    if i:
        a.button(f"← {paginas[i - 1][4]}", key=f"{libro}_antes_{zona}", on_click=ir, args=(paginas[i - 1][0],), width="stretch")
    centro.button("Todos los capítulos", key=f"{libro}_todos_{zona}", on_click=ir, args=("capitulos",), width="stretch")
    if i < len(paginas) - 1:
        b.button(f"{paginas[i + 1][4]} →", key=f"{libro}_sigue_{zona}", on_click=ir, args=(paginas[i + 1][0],), width="stretch")


def render_capitulos(libro, paginas, render_pagina):
    """paginas: lista de (clave, antetítulo, título, páginas, nombre corto para los botones)."""
    claves, ver = [p[0] for p in paginas], st.query_params.get("ver", "")
    if ver not in claves:
        tarjetas([(clave, titulo, pags, None, ante) for clave, ante, titulo, pags, _ in paginas], "libro")
        return
    i = claves.index(ver)
    _pasos(libro, paginas, i, "arriba")
    render_pagina(ver)
    _pasos(libro, paginas, i, "abajo")
