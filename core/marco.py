"""El marco de cada dibujo toma la altura de su contenido, sin cortes ni huecos en blanco."""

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
