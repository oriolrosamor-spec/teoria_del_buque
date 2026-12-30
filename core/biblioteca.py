import base64
from functools import lru_cache
from pathlib import Path

import streamlit as st

from core.libros import LIBROS
from core.marco import imagen


@lru_cache(maxsize=1)
def _joan():
    """Joan Olivella Puig en píxeles, en el estilo del capitanito de la web."""
    svg = Path(__file__).parent.parent / "assets" / "joan.svg"
    return "data:image/svg+xml;base64," + base64.b64encode(svg.read_bytes()).decode()


def libro_abierto():
    """El libro elegido va en la dirección (?libro=...): se puede enlazar y el botón Atrás funciona."""
    libro = st.query_params.get("libro")
    return libro if libro in LIBROS else None


def _abrir(libro):
    st.query_params["libro"] = libro


def boton_volver():
    st.sidebar.button("← Los tres libros", key="volver", on_click=st.query_params.clear, width="stretch")


def render_biblioteca():
    st.markdown("""
<style>
[class*="st-key-tarjeta_"] { position: relative; height: 100%; border: 1px solid #D5DCE0; border-radius: 6px; padding: 1.4rem 1.2rem 1.2rem; background: #FFFFFF; transition: border-color .15s, box-shadow .15s; }
[class*="st-key-tarjeta_"]:hover { border-color: #0086C3; box-shadow: 0 4px 14px rgba(65,75,80,.16); }
[data-testid="stColumn"]:has([class*="st-key-tarjeta_"]) > div, [data-testid="stColumn"]:has([class*="st-key-tarjeta_"]) [data-testid="stLayoutWrapper"] { height: 100%; }
[data-testid="stHorizontalBlock"]:has([class*="st-key-tarjeta_"]) { flex-wrap: wrap; }
[data-testid="stColumn"]:has([class*="st-key-tarjeta_"]) { flex: 1 1 215px; min-width: 215px; }
[class*="st-key-tarjeta_"] [data-testid="stElementContainer"]:has(button) { margin-top: auto; }
/* toda la tarjeta abre el libro */
[class*="st-key-tarjeta_"] * { position: static !important; }
[class*="st-key-tarjeta_"] button::after { content: ""; position: absolute; inset: 0; cursor: pointer; }
.tarjeta img { display: block; width: 100%; max-width: 230px; margin: 0 auto 1.1rem; box-shadow: 0 3px 10px rgba(30,36,40,.28); }
.tarjeta h3 { margin: 0 0 .4rem; padding: 0; font-size: 1.15rem; font-weight: 700; line-height: 1.3; color: #1E2428; }
.tarjeta p { margin: 0 0 .5rem; font-size: .92rem; line-height: 1.45; color: #414B50; }
.tarjeta .datos { font-size: .85rem; font-weight: 600; color: #0076AD; }
.tarjeta .espera { color: #5B676D; }
.memoria { display: flex; gap: 1.5rem; align-items: center; justify-content: center; max-width: 46rem; margin: 0 auto 1.8rem; }
.memoria img { flex: none; height: 164px; padding: 10px 12px 0; border-radius: 14px; background: #E3F1F8; image-rendering: pixelated; box-sizing: border-box; }
.memoria h2 { margin: 0; padding: 0; font-size: 1.35rem; font-weight: 700; line-height: 1.3; color: #0076AD; }
.memoria p { margin: .45rem 0 0; line-height: 1.55; color: #414B50; text-wrap: pretty; }
@media (max-width: 640px) { .memoria { flex-direction: column; gap: .8rem; text-align: center; } .memoria img { height: 146px; } }
</style>
<h1 style="margin:0 0 1rem;padding:0;text-align:center;font-size:2.45rem;font-weight:800;line-height:1.15;letter-spacing:.04em;color:#1E2428;">TEORÍA DEL BUQUE</h1>
<div class="memoria"><img src="JOAN" alt="Joan Olivella Puig, dibujado en píxeles con gorra de capitán"><div>
  <h2>En memoria de Joan Olivella Puig</h2>
  <p>Fue mi profesor de Náutica, y de los grandes. Aquí están sus tres libros, con su texto y puestos al día: gráficos nuevos, figuras que se mueven y simuladores. Una herramienta de aprendizaje para viejos y nuevos marinos.</p></div></div>
""".replace("JOAN", _joan()), unsafe_allow_html=True)
    for col, (clave, modulo) in zip(st.columns(3, gap="medium"), LIBROS.items()):
        libro = modulo.LIBRO
        with col, st.container(key=f"tarjeta_{clave}"):
            estado = "" if libro["listo"] else " · en preparación"
            st.markdown(f"""<div class="tarjeta"><img src="{imagen(libro['portada'])}" alt="">
<h3>{libro['titulo']}</h3><p>{libro['resumen']}</p>
<p class="datos{'' if libro['listo'] else ' espera'}">{libro['datos']}{estado}</p></div>""", unsafe_allow_html=True)
            st.button(libro.get("boton", "Ver el índice"), key=f"abrir_{clave}", on_click=_abrir, args=(clave,),
                      type="primary" if libro["listo"] else "secondary", width="stretch")
