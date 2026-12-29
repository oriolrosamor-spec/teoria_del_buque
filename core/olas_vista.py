"""Simulador de olas: la página de core/olas, con los datos hidrostáticos de los dos buques."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from core.marco import AJUSTE, incrusta, titulo
from core.varada_vista import BUQUES

CARPETA = Path(__file__).parent / "olas"


@st.cache_data
def _pagina(version):
    datos = {}
    for nombre, (epp, manga, puntal, *_) in BUQUES.items():
        t = pd.read_csv(f"data/{nombre.split()[-1].lower()}_ch.csv")
        datos[nombre] = {"epp": epp, "manga": manga, "puntal": puntal, "cm": t["Cm"].tolist(), "D": t["Despl"].tolist(), "SF": t["SF"].tolist()}
    leer = lambda f: (CARPETA / f).read_text(encoding="utf-8")
    vista = leer("vista.js").replace("/*DATOS*/null", json.dumps(datos, ensure_ascii=False))
    return leer("index.html").replace("/*CALCULO*/", leer("calculo.js")).replace("/*VISTA*/", vista) + AJUSTE


def render_olas():
    titulo("Simulador de olas")
    incrusta(_pagina(max(f.stat().st_mtime for f in CARPETA.iterdir())), 1700)
    st.caption("Olas regulares por estribor, a escala, y balance dentro de la estabilidad inicial, como en el libro. El libro no da un valor de λ₁ para estos buques: el de partida, 0,50, es orientativo. "
               "El factor f es 0,78 cuando no se conoce el del buque (p. 144). El movimiento vertical es una aproximación: el buque sube y baja con la altura media de la ola bajo el casco.")
    st.caption("Método de los capítulos 1, 3 y 4 de Joan Olivella Puig, *Teoría del buque. Ola trocoidal, movimientos y esfuerzo*. Herramienta para estudiar: no sirve para decidir a bordo.")
