"""El marco de cada dibujo toma la altura de su contenido, sin cortes ni huecos en blanco."""
from pathlib import Path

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
