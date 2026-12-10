import streamlit as st
import streamlit.components.v1 as components

def _eq(formula, num):
    c1, c2 = st.columns([5.8, 1.8])
    c1.latex(formula)
    c2.markdown(f"<div style='padding-top:14px;font-weight:700;text-align:right;color:#0F172A;'>({num})</div>", unsafe_allow_html=True)

def render_capitulo_2():
    st.markdown("""<style>
@import url('https://googleapis.com');
html { scroll-behavior: smooth; }
.upc-doc { color:#1E293B; font-family:'STIX Two Text',Georgia,serif!important; font-size:1.05rem; line-height:1.72; }
.upc-doc * { font-family:'STIX Two Text',Georgia,serif!important; }
.upc-header { display:flex; justify-content:space-between; border-bottom:1.5px solid #0F172A; padding-bottom:6px; margin-bottom:20px; font-style:italic; font-size:0.95rem; color:#475569; }
.upc-sec { font-size:1.22rem; font-weight:700; margin:24px 0 8px 0; color:#0F172A; }
.upc-p { margin:8px 0 11px 0; text-align:justify; }
.fig-link { color:#0284C7 !important; font-weight:700; text-decoration:none; border-bottom:1px dashed #0284C7; padding:0 2px; }
.fig-link:hover { background:#E0F2FE; border-radius:3px; }
</style>
<div class="upc-doc">
<div class="upc-header"><span>2. Plano de Formas — Representación Geométrica del Casco</span><span>Joan Olivella Puig (Págs. 37–52)</span></div>

<div class="upc-sec">2.1 &nbsp; Definición y finalidad del Plano de Formas</div>
<p class="upc-p">El casco de un buque es una superficie tridimensional compleja de doble curvatura que no puede quedar definida mediante una simple ecuación analítica elemental. Para su estudio hidrostático, cálculo de volúmenes y construcción en el astillero se recurre a los métodos de la geometría descriptiva, proyectando las intersecciones de la superficie del casco con tres familias de planos paralelos a los planos de referencia (<a href="#fig-2-1" class="fig-link">Fig. 2.1</a>): <b>planos horizontales</b>, <b>planos transversales</b> y <b>planos longitudinales</b>.</p>
<p class="upc-p">El conjunto de estas tres proyecciones ortogonales, complementado con las líneas de arrufo, brusca, vagras y la cartilla de trazado, recibe el nombre de <b>Plano de Formas</b>.</p>
<div id="fig-2-1" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.2 &nbsp; Líneas de agua (Plano horizontal)</div>
<p class="upc-p">Si cortamos el casco por una serie de <b>planos horizontales</b> paralelos al plano base y equidistantes entre sí, las curvas de intersección resultantes se denominan <b>líneas de agua</b> (<a href="#fig-2-2" class="fig-link">Fig. 2.2</a>). Dado que el buque es simétrico respecto al plano diametral, en el plano horizontal basta con dibujar una sola banda (habitualmente la de estribor, con la proa hacia la derecha y la popa hacia la izquierda).</p>
<p class="upc-p">Las líneas de agua se numeran correlativamente desde el plano base hacia arriba: la <b>línea de agua 0 (L.A. 0)</b> coincide con el plano base (calado cero), siguiéndole L.A. 1, L.A. 2, L.A. 3... hasta la flotación de verano o de trazado, intercalándose a veces líneas auxiliares (½, 1½) en la zona del pantoque donde la curvatura varía más rápidamente.</p>
<div id="fig-2-2" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.3 &nbsp; Secciones transversales o cuadernas de trazado (Caja de cuadernas)</div>
<p class="upc-p">Si cortamos el casco por una serie de <b>planos transversales</b> paralelos al plano YZ y equidistantes entre sí a lo largo de la eslora, obtenemos las <b>secciones transversales</b> o <b>cuadernas de trazado</b> (<a href="#fig-2-3" class="fig-link">Fig. 2.3</a>). No deben confundirse con las cuadernas estructurales o reales de construcción, aunque coinciden en su forma geométrica.</p>
<p class="upc-p">Para representarlas de forma compacta sin superponer líneas de popa y proa, el plano transversal se divide en dos mitades separadas por la <b>Línea Central (℄)</b> (<b>Caja de cuadernas</b>):<br>
• A la <b>derecha de ℄</b> se dibujan las semisecciones correspondientes al <b>cuerpo de proa</b> (desde la cuaderna maestra ⊗ hacia la perpendicular de proa P<sub>pr</sub>).<br>
• A la <b>izquierda de ℄</b> se dibujan las semisecciones correspondientes al <b>cuerpo de popa</b> (desde la cuaderna maestra ⊗ hacia la perpendicular de popa P<sub>pp</sub>).</p>
<p class="upc-p">La eslora entre perpendiculares (E<sub>pp</sub>) se divide habitualmente en un número par de intervalos iguales (por ejemplo, <b>10 o 20 claros</b>), numerando las secciones de popa a proa desde la sección 0 (en P<sub>pp</sub>) hasta la sección 10 o 20 (en P<sub>pr</sub>), quedando la cuaderna maestra (⊗) en la sección central (5 o 10).</p>
<div id="fig-2-3" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.4 &nbsp; Secciones longitudinales (Plano longitudinal)</div>
<p class="upc-p">Si cortamos el casco por <b>planos verticales longitudinales</b> paralelos al plano diametral (XZ) y equidistantes entre sí a distintas distancias transversales (<i>y</i>) de la línea de crujía, obtenemos las <b>secciones longitudinales</b> (<a href="#fig-2-4" class="fig-link">Fig. 2.4</a>). El corte por el propio plano diametral (<i>y = 0</i>) define el contorno longitudinal del casco (roda, quilla, codaste y línea de cubierta en crujía).</p>
<p class="upc-p">En el plano longitudinal se proyectan también como líneas rectas horizontales las <b>líneas de agua</b> y como líneas rectas verticales las <b>secciones transversales</b>, formando una cuadrícula ortogonal de referencia.</p>
<div id="fig-2-4" style="scroll-margin-top: 24px;"></div>
</div>""", unsafe_allow_html=True)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">2.5 &nbsp; Arrufo, brusca y líneas singulares del casco</div>
<p class="upc-p">Además de los cortes por los tres sistemas de planos ortogonales, en el Plano de Formas se representan las curvas características que definen los límites y singularidades del buque (<a href="#fig-2-5" class="fig-link">Fig. 2.5</a>):</p>
<p class="upc-p">• <b>Línea de cubierta en el costado (trancanil) y en crujía:</b> La curvatura longitudinal de la cubierta, más elevada en proa y en popa que en el centro, constituye el <b>arrufo</b> (<i>arrufo de proa</i> y <i>arrufo de popa</i>). Su proyección en el plano horizontal define la curva de manga máxima de cubierta.<br>
• <b>Brusca de cubierta:</b> Curvatura transversal de las cubiertas altas (generalmente un arco de círculo o parábola de flecha igual a <i>M/50</i> en la maestra) destinada a facilitar el desagüe hacia los imbornales del costado.<br>
• <b>Línea de tapa de regala y amurada:</b> Contorno superior del costado o falca por encima de la cubierta principal.<br>
• <b>Línea de pantoque y astilla muerta:</b> Zona de transición curva entre el fondo y el costado del buque.</p>
<div id="fig-2-5" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.6 &nbsp; Vagras o líneas diagonales</div>
<p class="upc-p">En las zonas de pantoque, proa y popa, las líneas de agua y las secciones transversales cortan al casco bajo ángulos muy agudos, lo que dificulta comprobar la continuidad y suavidad de las formas. Para verificar el alisado en esas zonas se trazan las <b>vagras</b> (<a href="#fig-2-6" class="fig-link">Fig. 2.6</a>), que son las intersecciones del casco con <b>planos oblicuos longitudinales</b> perpendiculares al plano transversal e inclinados aproximadamente a 45° respecto a los planos base y diametral, abatidos luego sobre el plano horizontal.</p>
<div id="fig-2-6" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.7 &nbsp; Correspondencia entre proyecciones y alisado de formas</div>
<p class="upc-p">Para que una carena sea hidrodinámicamente correcta y construible en el astillero, sus tres proyecciones deben guardar <b>estricta correspondencia geométrica</b> (<a href="#fig-2-7" class="fig-link">Fig. 2.7</a>): todo punto de intersección entre una línea de agua y una sección transversal debe tener exactamente la misma semimanga (<i>y</i>) en el plano horizontal y en la caja de cuadernas, y la misma altura (<i>z</i>) y abscisa (<i>x</i>) en el plano longitudinal.</p>
<p class="upc-p">El proceso iterativo de ajustar los puntos hasta lograr curvas suaves, continuas y sin inflexiones indeseadas en los tres planos simultáneamente se denomina <b>alisado de formas</b> (<i>fairing</i>), tradicionalmente realizado en la sala de gálibos a escala real con junquillos flexibles y hoy mediante software naval CAD.</p>
<div id="fig-2-7" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.8 &nbsp; Cartilla de trazado (Tabla de semimangas)</div>
<p class="upc-p">La <b>cartilla de trazado</b> (<a href="#fig-2-8" class="fig-link">Fig. 2.8</a>) es el documento numérico que acompaña al Plano de Formas y recoge, de forma tabulada, las <b>semimangas (<i>y</i>)</b> medidas desde la línea de crujía (℄) hasta la cara interior del forro (<i>de trazado</i>) para cada <b>sección transversal</b> (columnas) y cada <b>línea de agua</b> (filas), expresadas en metros con tres decimales (milímetros).</p>
<p class="upc-p">Incluye asimismo las alturas (<i>z</i>) de la línea de cubierta en crujía y en el costado, tapa de regala, pantoque y cortes de las secciones longitudinales, constituyendo la base de datos exacta a partir de la cual se calculan las <b>Curvas Hidrostáticas</b> mediante integración numérica.</p>
</div>""", unsafe_allow_html=True)

    _eq(r"y = f(x, z) \qquad \text{Semimanga en cada estación } x_i \text{ y línea de agua } z_j", "2.1")
    _eq(r"M(x_i, z_j) = 2 \cdot y(x_i, z_j) \qquad (\text{Manga total de trazado en el punto})", "2.2")
