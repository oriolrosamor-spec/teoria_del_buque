"""El marco de cada dibujo toma la altura de su contenido, sin cortes ni huecos en blanco."""
import base64
import json
import re
from functools import lru_cache
from pathlib import Path

import streamlit as st

AJUSTE = """<script>
(() => {
  const ajusta = () => {
    const f = window.frameElement, c = f && f.closest('[data-testid="stElementContainer"]');
    if (!f) return;
    f.style.height = document.body.firstElementChild.offsetHeight + 18 + "px";
    if (c) { c.style.height = "auto"; c.style.flex = "0 0 auto"; }
  };
  window.ajustaMarco = ajusta;
  addEventListener("load", ajusta); addEventListener("resize", ajusta);
})();
</script>"""

# El símbolo de la cuaderna maestra (⊗) se dibuja como en el libro, con una fuente propia de un solo carácter
MAESTRA = "<style>" + (Path(__file__).parent / "maestra.css").read_text(encoding="utf-8") + "</style>"
AJUSTE += MAESTRA


def incrusta(html, height):
    """Página HTML dentro de la app: st.iframe donde exista, y si no, el componente antiguo."""
    if hasattr(st, "iframe"):
        st.iframe(html, height=height)
    else:
        import streamlit.components.v1 as components
        components.html(html, height=height, scrolling=True)


# Las casillas de Streamlit son de tipo «number» y no admiten la coma decimal: 1,025 se quedaba en «1,» o en 1025.
# Pasan a ser de texto, con teclado numérico en el móvil, y la coma se convierte en punto al escribirla.
_COMA = r"""
(() => {
  if (window.__comaDecimal) return;
  window.__comaDecimal = true;
  const caja = '[data-testid="stNumberInput"] input';
  const celda = '#portal input.gdg-input[inputmode="numeric"], #portal input.gdg-input[inputmode="decimal"]';
  const conPunto = (1.5).toLocaleString().includes(".");
  const prepara = () => document.querySelectorAll(caja + '[type="number"]').forEach(q => {
    q.inputMode = parseFloat(q.min) >= 0 ? "decimal" : "text";
    q.type = "text";
  }) || document.querySelectorAll('#portal input.gdg-input[inputmode="numeric"]').forEach(q => { q.inputMode = "decimal"; });
  const pon = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value").set;
  addEventListener("input", e => {
    const q = e.target;
    // La tabla de pesos sigue el idioma del navegador: donde espera punto, la coma también vale
    if (q.matches && q.matches(celda) && conPunto && q.value.includes(",")) {
      const i = q.selectionStart;
      pon.call(q, q.value.replace(/,/g, "."));
      q.setSelectionRange(i, i);
      return;
    }
    if (!q.matches || !q.matches(caja) || !/[^0-9.\-]/.test(q.value)) return;
    const i = q.selectionStart, limpia = s => s.replace(/,/g, ".").replace(/\u2212/g, "-").replace(/[^0-9.\-]/g, "");
    const antes = limpia(q.value.slice(0, i)).length;
    pon.call(q, limpia(q.value));
    q.setSelectionRange(antes, antes);
  }, true);
  // En el móvil la barra lateral tapa la página: se pliega al elegir en ella adónde ir
  addEventListener("click", e => {
    if (innerWidth < 768 && e.target.closest('[data-testid="stSidebar"] [data-testid="stButton"] button'))
      setTimeout(() => { const q = document.querySelector('[data-testid="stSidebarCollapseButton"] button'); if (q) q.click(); }, 60);
  }, true);
  new MutationObserver(prepara).observe(document.body, {childList: true, subtree: true});
  prepara();
})();
"""


def coma_decimal():
    guion = json.dumps(_COMA).replace("</", "<\\/")
    with st.container(height=1, border=False, key="coma_decimal"):
        incrusta(f"""<script>
          const s = parent.document.createElement("script");
          s.textContent = {guion};
          parent.document.head.append(s);
        </script>""", 1)
    st.markdown("<style>.st-key-coma_decimal { position: absolute; width: 1px; overflow: hidden; }</style>", unsafe_allow_html=True)


def titulo(texto):
    """Título de pantalla, centrado y en mayúsculas, a juego con la portada. Mu y GZ conservan su grafía."""
    texto = re.sub(r"\bMu\b", '<span style="text-transform:none">Mu</span>', texto)
    st.markdown(f'<h3 style="text-align:center;text-transform:uppercase;letter-spacing:.04em;">{texto}</h3>', unsafe_allow_html=True)


@lru_cache(maxsize=8)
def imagen(ruta):
    """Una imagen de assets/ lista para el src de un <img>."""
    return f"data:image/{Path(ruta).suffix[1:].replace('jpg', 'jpeg')};base64," + base64.b64encode(Path(ruta).read_bytes()).decode()


def cabecera(subtitulo, portada, nota):
    """Título de un libro; en el móvil, donde la barra lateral está plegada, también su portada."""
    st.markdown(f"""
<style>.portada-movil {{ display: none; }} @media (max-width: 767px) {{ .portada-movil {{ display: block; width: 150px; margin: 0 auto 1rem; }} }}</style>
<div style="text-align: center; margin-bottom: 0.4rem;">
  <img class="portada-movil" src="{imagen(portada)}" alt="Portada de Teoría del buque. {subtitulo}, de Joan Olivella Puig">
  <h1 style="margin: 0; font-size: 2.45rem; font-weight: 800; line-height: 1.15; letter-spacing: 0.04em; text-transform: uppercase; color: #1E2428;">TEORÍA DEL BUQUE</h1>
  <h2 style="margin: 0.2rem 0 0 0; font-size: 1.35rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #0086C3;">{subtitulo}</h2>
</div>
<p style='text-align: center; color: #64748B; font-size: 0.9rem; margin-bottom: 1.2rem;'>{nota}</p>""", unsafe_allow_html=True)
