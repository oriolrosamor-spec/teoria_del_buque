"""Página del autor de la web y tarjeta breve para la barra lateral, con el formato de la web de Salvamento."""
import base64
from functools import lru_cache
from pathlib import Path

import streamlit as st

from core.marco import incrusta

CORREO = "averestudiao@proton.me"  # dirección pública de contacto de la web
AVATAR = Path(__file__).parent.parent / "assets" / "autor.svg"
ENLACE = f"mailto:{CORREO}?subject=Teor%C3%ADa%20del%20buque"

ESTILO = """<style>
.autor-lat{display:flex;gap:.6rem;align-items:center;background:#fff;border:1px solid #C9A24A;border-radius:12px;padding:.55rem .65rem;margin:.2rem 0 .4rem}
.autor-lat img{width:42px;height:42px;border-radius:9px;background:#F3E3C3;padding:2px;image-rendering:pixelated}
.autor-lat small,.autor-ficha small{display:block;font-weight:700;text-transform:uppercase;color:#0076AD}
.autor-lat small{font-size:.65rem;letter-spacing:.12em;color:#8A6414}
.autor-lat a{display:block;color:#0B5C8A;font-size:.8rem;font-weight:600;overflow-wrap:anywhere}
.autor-lat b{color:#1E2428;font-size:.95rem}
[data-testid="stSidebar"] .autor-lat small{color:#8A6414 !important}
[data-testid="stSidebar"] .autor-lat a{color:#0B5C8A !important}
[data-testid="stSidebar"] .autor-lat b{color:#0B2E59 !important}
.autor-ficha{display:flex;gap:1.4rem;align-items:center;background:linear-gradient(135deg,#E3F1F8 0%,#F7FBFD 100%);border:1px solid #C9DDE8;border-left:6px solid #0086C3;border-radius:16px;padding:1.4rem 1.6rem;margin:.4rem 0 1.2rem}
.autor-ficha img{width:120px;height:120px;border-radius:14px;background:#fff;padding:4px;image-rendering:pixelated}
.autor-ficha small{font-size:.75rem;letter-spacing:.16em}
.autor-ficha .nombre{font-size:1.7rem;font-weight:800;color:#1E2428;letter-spacing:-.02em}
.autor-ficha p{margin:.4rem 0 0;color:#2C3539;font-size:1.02rem;max-width:44rem}
.autor-ficha a{color:#0076AD;font-weight:700}
@media (max-width:640px){.autor-ficha{flex-direction:column;align-items:flex-start}}
</style>"""


@lru_cache(maxsize=1)
def _avatar():
    return "data:image/svg+xml;base64," + base64.b64encode(AVATAR.read_bytes()).decode()


def autor_abierto():
    return st.query_params.get("pagina") == "autor"


def _abrir():
    st.query_params["pagina"] = "autor"


def _tarjeta():
    return (f'<div class="autor-lat"><img src="{_avatar()}" alt=""><div><small>Autor de la web</small><b>Uri Ros</b>'
            f'<a href="{ENLACE}">{CORREO}</a></div></div>')


def tarjeta_lateral():
    with st.sidebar:
        st.markdown(ESTILO + _tarjeta(), unsafe_allow_html=True)
        st.button("Sobre el autor", key="abrir_autor", on_click=_abrir, width="stretch")


def tarjeta_pie():
    """En el móvil la barra lateral está plegada: la tarjeta sale también al pie de la portada."""
    with st.container(key="autor_pie"):
        st.markdown("<style>@media (min-width:768px){.st-key-autor_pie{display:none}}</style>" + _tarjeta(), unsafe_allow_html=True)
        st.button("Sobre el autor", key="abrir_autor_pie", on_click=_abrir, width="stretch")


def render_autor():
    with st.container(key="autor_arriba"):  # se llega desde el pie en el móvil: que empiece por arriba
        incrusta("""<script>const m = parent.document.querySelector('[data-testid="stMain"]'); if (m) m.scrollTop = 0;</script>""", 1)
    st.markdown("<style>.st-key-autor_arriba{position:absolute;width:1px;overflow:hidden}</style>", unsafe_allow_html=True)
    st.button("← Los tres libros", key="volver_autor", on_click=st.query_params.clear)
    contacto = f' Si ves un error, escríbeme a <a href="{ENLACE}">{CORREO}</a>.'
    st.markdown(ESTILO + '<h1 style="margin:0 0 1rem;padding:0;font-size:2rem;font-weight:800;color:#1E2428;">Quién hay detrás</h1>'
                f'<div class="autor-ficha"><img src="{_avatar()}" alt="Avatar del autor"><div><small>Autor de la web</small><div class="nombre">Uri Ros</div>'
                '<p>Gracias por pasarte. Esta web lleva a la pantalla los tres libros de Teoría del buque de Joan Olivella Puig, '
                f'que fue mi profesor de Náutica, y de los grandes. Es mi homenaje.{contacto}</p></div></div>', unsafe_allow_html=True)
    st.markdown("""**Sobre mí**

Soy **capitán de la Marina Mercante** y llevo **en Salvamento Marítimo desde 2006**: primero en los **remolcadores de salvamento** y, desde 2010, **coordinando emergencias** de búsqueda y salvamento, tráfico marítimo y lucha contra la contaminación.

- **Formador:** instructor y operador **VTS con certificación IALA**, **formador de formadores** en el Centro Jovellanos y tutor del curso de cultura de notificación en VTS (**IALA G1118**) y del **campus de revalidación VTS** con simulador. También imparto el curso de **lucha contra la contaminación** en el **Instituto Social de la Marina** y he dado clases de **seguridad marítima** en la **Escuela Náutico-Pesquera**.
- **Simulación:** manejo **SARMAP**, **OILMAP**, **CHEMMAP** y otros programas de simulación de búsqueda, deriva y contaminación.
- **En la mar:** oficial de puente en distintos tipos de buques mercantes antes de llegar a Salvamento.
- **Formación:** licenciado en **Náutica** por la Universitat Politècnica de Catalunya, con la **suficiencia investigadora** sobre buques de **GNL**; espero acabar pronto el **doctorado**. Ahora estudio **Derecho** y también tengo formación en **comercio exterior y logística**.
- **Fuera de la guardia:** me chiflan los **drones** y la **bici**.
""")
    c1, c2 = st.columns(2, gap="large")
    c1.markdown("""**Cómo está hecha**

- El texto de los capítulos es el **original de Joan Olivella Puig**.
- Los gráficos interactivos y los simuladores son **nuevos**, hechos para esta web.
- Los cálculos usan las tablas de los buques **Sirius** y **Echo** del libro.
""")
    c2.markdown("""**Lo que no es**

- **No es una web oficial** ni está vinculada a la UPC ni a Salvamento Marítimo: es un proyecto personal y **sin ánimo de lucro**.
- Es para **estudiar**: no sustituye la documentación de estabilidad de un buque real.
""")
