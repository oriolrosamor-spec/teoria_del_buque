import streamlit as st

from core.marco import cabecera, imagen


def render_modulo(libro, indice, apendices, herramientas=None, abierta=None):
    """Módulo de un libro que aún no tiene capítulos en la app: portada, título, índice y, si las hay, sus herramientas."""
    st.sidebar.markdown(f'<img src="{imagen(libro["portada"])}" alt="Portada de Teoría del buque. {libro["titulo"]}, de Joan Olivella Puig" style="display:block;width:180px;margin:0 auto;border:1px solid #7B868C;">', unsafe_allow_html=True)
    cabecera(libro["titulo"], libro["portada"], f"Joan Olivella Puig. {libro['edicion']}")
    if herramientas:
        pestanas = st.tabs([*herramientas, "Índice del libro"], default=abierta)
        for pestana, render in zip(pestanas, herramientas.values()):
            with pestana:
                render()
        with pestanas[-1]:
            _indice(indice, apendices, libro.get("nota"))
    else:
        _indice(indice, apendices, libro.get("nota"))


def _indice(indice, apendices, nota=None):
    st.info(nota or "Libro en preparación. De momento está el índice; los capítulos se irán abriendo aquí.")
    for n, (titulo, pagina, apartados) in enumerate(indice, 1):
        with st.expander(f"**{n}. {titulo}** · pág. {pagina}"):
            st.markdown("\n".join(f"- {n}.{i} {t} · pág. {p}" for i, (t, p) in enumerate(apartados, 1)))
    for titulo, pagina in apendices:
        st.markdown(f"{titulo} · pág. {pagina}")
    st.caption("Índice de la obra de Joan Olivella Puig, en acceso abierto en UPCommons (Universitat Politècnica de Catalunya) con licencia "
               "[Creative Commons Reconocimiento-NoComercial-SinObraDerivada 3.0 España](https://creativecommons.org/licenses/by-nc-nd/3.0/es/).")
