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


# La lámina suelta toma la altura de su contenido
ALTURA_LAMINA = """<script>
(() => {
  const f = window.frameElement, c = f && f.closest('[data-testid="stElementContainer"]');
  if (!f) return;
  if (c) { c.style.height = "auto"; c.style.flex = "0 0 auto"; }
  new ResizeObserver(() => { f.style.height = document.querySelector("main").offsetHeight + 4 + "px"; }).observe(document.querySelector("main"));
})();
</script>"""


@st.cache_data
def _pagina(version, lamina=None):
    def leer(nombre):
        return (CARPETA / nombre).read_text(encoding="utf-8")

    html = leer("index.html")
    html = html.replace('<link rel="stylesheet" href="estilo.css">', f"<style>{leer('estilo.css')}</style>")
    html = re.sub(r'<script src="(\w+\.js)"></script>', lambda m: f"<script>{leer(m[1])}</script>", html)
    for imagen in CARPETA.glob("*.webp"):
        datos = base64.b64encode(imagen.read_bytes()).decode()
        html = html.replace(imagen.name, f"data:image/webp;base64,{datos}")
    if lamina:
        html = html.replace("<body>", f"<body><script>window.SOLO = '{lamina}';</script>")
    return html.replace("</body>", (ALTURA_LAMINA if lamina else ALTURA) + "</body>")


def _version():
    return max(f.stat().st_mtime for f in CARPETA.iterdir())


def renderizar_lamina_curvas(buque):
    """Buscador de curvas y lámina hidrostática del simulador, sin el resto de la página."""
    components.html(_pagina(_version(), "echo" if "Echo" in buque else "sirius"), height=1150)


def renderizar_simulador():
    st.markdown("""<style>
      [data-testid="stMainBlockContainer"] { padding: 3.75rem 0 0 !important; max-width: none !important; }
      [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] { gap: 0 !important; }
      [data-testid="stMainBlockContainer"] iframe { display: block; }
      [data-testid="stElementContainer"]:has(iframe) { height: auto !important; flex: 0 0 auto !important; }
    </style>""", unsafe_allow_html=True)
    components.html(_pagina(_version()), height=800, scrolling=True)
