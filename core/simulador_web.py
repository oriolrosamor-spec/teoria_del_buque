"""Simulador de calados: la página de core/simulador, incrustada entera en la app."""
import base64
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

CARPETA = Path(__file__).parent / "simulador"

# El marco ocupa el alto de la ventana: así las cifras quedan a la vista al bajar
ALTURA = """<script>
(() => {
  const f = window.frameElement;
  if (!f) return;
  const ajusta = () => { f.style.height = Math.max(420, parent.innerHeight - 61) + "px"; };
  ajusta();
  parent.addEventListener("resize", ajusta);
  addEventListener("pagehide", () => parent.removeEventListener("resize", ajusta));
})();
</script>"""


@st.cache_data
def _pagina(version):
    def leer(nombre):
        return (CARPETA / nombre).read_text(encoding="utf-8")

    html = leer("index.html")
    html = html.replace('<link rel="stylesheet" href="estilo.css">', f"<style>{leer('estilo.css')}</style>")
    html = re.sub(r'<script src="(\w+\.js)"></script>', lambda m: f"<script>{leer(m[1])}</script>", html)
    for lamina in CARPETA.glob("*.webp"):
        datos = base64.b64encode(lamina.read_bytes()).decode()
        html = html.replace(lamina.name, f"data:image/webp;base64,{datos}")
    return html.replace("</body>", ALTURA + "</body>")


def renderizar_simulador():
    st.markdown("""<style>
      [data-testid="stMainBlockContainer"] { padding: 3.75rem 0 0 !important; max-width: none !important; }
      [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] { gap: 0 !important; }
      [data-testid="stMainBlockContainer"] iframe { display: block; }
      [data-testid="stElementContainer"]:has(iframe) { height: auto !important; flex: 0 0 auto !important; }
    </style>""", unsafe_allow_html=True)
    version = max(f.stat().st_mtime for f in CARPETA.iterdir())
    components.html(_pagina(version), height=800, scrolling=True)
