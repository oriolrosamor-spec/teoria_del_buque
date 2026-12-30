from pathlib import Path

import streamlit.components.v1 as components

_AQUI = Path(__file__).parent


def _paginas(prefijo, carpeta, capitulos):
    return {n: components.declare_component(f"{prefijo}{n}", path=str(_AQUI / carpeta / f"cap{n}")) for n in capitulos}


# Texto literal del libro y figuras interactivas: paginas/capN/index.html (primer libro)
# y paginas_varada/capN/index.html (Estabilidad, varada e inundación)
_PAGINAS = _paginas("libro_cap", "paginas", range(3, 14))
CAPITULOS_VARADA = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
_PAGINAS_VARADA = {c: components.declare_component(f"varada_{c}", path=str(_AQUI / "paginas_varada" / c))
                   for c in [*(f"cap{n}" for n in CAPITULOS_VARADA), "bib", "apA", "apB"]}
# Ola trocoidal, movimientos y esfuerzo: paginas_ola/capN, ap y bib
CAPITULOS_OLA = [1, 2, 3, 4]
_PAGINAS_OLA = {c: components.declare_component(f"ola_{c}", path=str(_AQUI / "paginas_ola" / c)) 
                for c in [*(f"cap{n}" for n in CAPITULOS_OLA), "ap", "bib"]}


def render_pagina(n):
    _PAGINAS[n](key=f"libro_cap{n}")


def render_pagina_varada(clave):
    """clave: capN, bib (bibliografía), apA o apB (apéndices)."""
    _PAGINAS_VARADA[clave](key=f"varada_{clave}")


def render_pagina_ola(clave):
    """clave: capN, ap (apéndice) o bib (bibliografía)."""
    _PAGINAS_OLA[clave](key=f"ola_{clave}")
