import streamlit as st
import streamlit.components.v1 as components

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
.katex-display { padding: 8px 0 !important; margin: 4px 0 !important; overflow: visible !important; }
</style>
<div class="upc-doc">
<div class="upc-header"><span>2. Plano de formas — Introducción a la Teoría del Buque</span><span>Joan Olivella Puig (Págs. 37–42)</span></div>

<div class="upc-sec">2.1 &nbsp; Formas de un buque</div>
<p class="upc-p">Las formas de un buque representan la superficie interior o exterior del casco, el cual tiene curvatura en dos direcciones. Las curvas que se utilizan para su trazado no pueden obtenerse, generalmente, a través de expresiones matemáticas, lo que hace necesario representar esta superficie por medio de intersecciones del casco con planos paralelos a los planos de referencia, longitudinal, horizontal y transversal. Estas intersecciones dan tres series de curvas que se proyectan sobre los tres planos de referencia indicados. La superficie del casco que se suele representar es la superficie interior; en este caso se dice que es fuera de miembros, (Apéndice I).</p>
<div id="fig-2-1" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.2 &nbsp; Series de curvas del plano de formas</div>
<p class="upc-p">Las tres series de curvas, que se representan en el plano de formas, son las siguientes:</p>
<p class="upc-p"><i>Curvas longitudinales,</i> (<a href="#fig-2-1" class="fig-link">Fig. 2.1</a>), obtenidas por la intersección de planos longitudinales, paralelos al plano diametral, con la superficie del casco.</p>
<p class="upc-p"><i>Curvas horizontales o líneas de agua,</i> (<a href="#fig-2-2" class="fig-link">Fig. 2.2</a>), que corresponden a distintas líneas de flotación del buque, paralelas al plano horizontal o plano base.</p>
<div id="fig-2-2" style="scroll-margin-top: 24px;"></div>
<p class="upc-p"><i>Curvas transversales o cuadernas de trazado,</i> (<a href="#fig-2-3" class="fig-link">Fig. 2.3</a>), dadas por la intersección del casco con planos verticales transversales paralelos a la sección transversal o cuaderna maestra.</p>
<p class="upc-p">Debido a la simetría del buque con respecto al plano diametral se representa solamente una banda del buque, sobre la cual se toman de 3 a 5 planos longitudinales, usualmente equidistantes, estando el más alejado (el 3 o el 5) a 3/4 de la semimanga máxima. En cuanto al número de líneas de agua existe cierta disparidad de criterios. Un ejemplo más o menos representativo puede ser la división de 11 flotaciones equidistantes, numeradas de 0 a 10, coincidiendo esta última con el calado de máxima carga, y con subdivisiones si es preciso entre las primeras flotaciones. Se pueden utilizar también flotaciones adicionales por encima de la línea de máxima carga. Finalmente las cuadernas de trazado suelen ser 11 o 21, según la eslora del buque y complejidad de las formas, numeradas de 0 a 10 o de 0 a 20, coincidiendo la cuaderna número cero con la perpendicular de popa. En los finos de popa y de proa se suelen utilizar subdivisiones. En el caso de usar secciones a popa de la perpendicular de popa, se les asignarán números negativos o letras siguiendo el abecedario.</p>
<div id="fig-2-3" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.3 &nbsp; Proyecciones sobre el plano de formas</div>
<p class="upc-p">Sobre cada uno de los tres planos se representan una serie de curvas en su forma real y las otras dos por líneas rectas, (<a href="#fig-2-4" class="fig-link">Fig. 2.4</a>).</p>
<p class="upc-p">Sobre el plano longitudinal o diametral se proyectan las curvas longitudinales dando su verdadera forma, mientras que las líneas de agua y cuadernas vendrán representadas por líneas rectas horizontales y verticales, respectivamente.</p>
<p class="upc-p">Las flotaciones quedarán según su forma en el plano horizontal o de flotación, indicándose los longitudinales con líneas rectas longitudinales, y las cuadernas con líneas rectas verticales.</p>
<p class="upc-p">Y sobre el plano transversal o cuaderna maestra, también llamada caja de cuadernas, los longitudinales figuran como líneas rectas verticales y las flotaciones como líneas rectas horizontales. En su verdadera forma se proyectan las cuadernas de trazado, representándose, normalmente, a estribor las de popa y a babor las de proa.</p>
<div id="fig-2-4" style="scroll-margin-top: 24px;"></div>
</div>""", unsafe_allow_html=True)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">2.4 &nbsp; Líneas auxiliares</div>
<p class="upc-p">Para concretar ciertas zonas críticas del casco debido a sus formas, se utilizan líneas auxiliares, entre las cuales se citan las siguientes:</p>
<p class="upc-p">Los contornos de la roda y el codaste representados sobre el plano diametral.</p>
<p class="upc-p"><i>Vagras de doble curvatura.</i> Se denominan así las intersecciones de los cantos o contornos de las cubiertas y regalas, entre otros, con la superficie del casco. Se representan en los planos diametral y horizontal. Las secciones transversales de las distintas cubiertas y entrepuentes figuran en la cuaderna maestra.</p>
<p class="upc-p">En el plano de formas se puede encontrar también información del arrufo de las cubiertas en el diametral, y de la brusca de las mismas, así como de la astilla muerta, en el plano transversal.</p>
<p class="upc-p"><i>Vagras planas.</i> Es en los pantoques, principalmente, donde se utilizan las vagras planas. Vienen determinadas por las intersecciones de la superficie del casco con unas secciones oblicuas, perpendiculares a la cuaderna maestra y a la propia superficie del casco. Se representan por sus trazas sobre la sección transversal y por sus abatimientos sobre el plano horizontal. El número de vagras planas será función del tamaño y de las formas del buque.</p>
<div id="fig-2-5" style="scroll-margin-top: 24px;"></div>

<div class="upc-sec">2.5 &nbsp; Presentación del plano de formas</div>
<p class="upc-p">La manera usual de presentar el plano de formas es situando el plano longitudinal sobre el horizontal, ambos con la proa a la derecha, y ubicando el plano transversal en el centro del longitudinal, aunque también puede estar a su derecha o a su izquierda. Los planos estarán relativamente situados entre sí de tal manera que las líneas de agua entre el longitudinal y el transversal coincidan, y también las cuadernas de trazado entre el longitudinal y el horizontal.</p>

<div class="upc-sec">2.6 &nbsp; Cartilla de trazado</div>
<p class="upc-p">Como información adicional al plano de formas está la cartilla de trazado, en la que, además de otros datos de interés, están los valores de las semimangas por líneas de agua y por cuadernas de trazado. En las columnas, (<a href="#fig-2-5" class="fig-link">Fig. 2.5</a>), están las semimangas de las cuadernas correspondientes a las líneas de agua y en las filas se hallan las semimangas de cada cuaderna por línea de agua.</p>
</div>""", unsafe_allow_html=True)
