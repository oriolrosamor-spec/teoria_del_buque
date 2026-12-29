"""Tarjetas de acceso: toda la tarjeta es un botón y la vista elegida va en la dirección (?ver=...)."""
import streamlit as st

ESTILO = """<style>
[class*="st-key-ficha_"] { position: relative; height: 100%; gap: .3rem; border: 1px solid #D5DCE0; border-radius: 8px; padding: .85rem 1rem .9rem; background: #FFFFFF; transition: border-color .15s, box-shadow .15s; }
[class*="st-key-ficha_"]:hover { border-color: #0086C3; box-shadow: 0 4px 14px rgba(65,75,80,.16); }
[class*="st-key-ficha_"]:focus-within { border-color: #0086C3; }
[class*="st-key-ficha_"] * { position: static !important; }
[class*="st-key-ficha_"] button { justify-content: flex-start; width: 100%; min-height: 0; padding: 0; border: 0; background: none !important; text-align: left; color: #1E2428 !important; }
[class*="st-key-ficha_"] button p { font-size: 1rem; font-weight: 700; line-height: 1.3; }
[class*="st-key-ficha_"] button [data-testid="stIconMaterial"] { color: #0086C3; }
[class*="st-key-ficha_"] button > div { justify-content: flex-start; }
[class*="st-key-ficha_"] button::after { content: ""; position: absolute; inset: 0; border-radius: 8px; cursor: pointer; }
[class*="st-key-ficha_"] button:focus-visible { box-shadow: none; }
[class*="st-key-ficha_"] button:focus-visible::after { outline: 3px solid #0086C3; outline-offset: 1px; }
.ficha-n { margin: 0; font-size: .82rem; font-weight: 700; color: #0076AD; }
.ficha-t { margin: 0; font-size: .87rem; line-height: 1.4; color: #4A565C; }
[class*="st-key-ficha_"] [data-testid="stMarkdownContainer"] { margin-bottom: 0; }
[class*="st-key-rejilla_"] { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, var(--ancho)), 1fr)); gap: .8rem; }
[class*="st-key-rejilla_"] > * { height: 100%; min-width: 0; }
.st-key-rejilla_libro { --ancho: 215px; }
.st-key-rejilla_util { --ancho: 175px; }
.st-key-rejilla_util_corta { --ancho: min(46%, 165px); gap: .5rem !important; }
.st-key-rejilla_util_corta [class*="st-key-ficha_"] { justify-content: center; padding: .6rem .7rem; }
.st-key-rejilla_util_corta button p { font-size: .9rem; }
</style>"""


def ir(ver):
    st.query_params["ver"] = ver


def tarjetas(fichas, zona, activa=None):
    """fichas: (id, título, texto, icono, antetítulo). La activa se marca en azul; sin texto quedan cortas."""
    marca = f".st-key-ficha_{activa} {{ border-color: #0086C3 !important; background: #E8F4FA !important; box-shadow: inset 0 3px 0 #0086C3; }}" if activa else ""
    st.markdown(ESTILO + f"<style>{marca}</style>", unsafe_allow_html=True)
    with st.container(key=f"rejilla_{zona}"):
        for clave, nombre, texto, icono, ante in fichas:
            with st.container(key=f"ficha_{clave}"):
                if ante:
                    st.markdown(f'<p class="ficha-n">{ante}</p>', unsafe_allow_html=True)
                st.button(nombre, key=f"ir_{clave}", icon=icono, on_click=ir, args=(clave,))
                if texto:
                    st.markdown(f'<p class="ficha-t">{texto}</p>', unsafe_allow_html=True)
