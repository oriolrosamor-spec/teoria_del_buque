import streamlit as st
import streamlit.components.v1 as components

def _eq(formula, num):
    c1, c2 = st.columns([5.8, 1.8])
    c1.latex(formula)
    c2.markdown(f"<div style='padding-top:14px;font-weight:700;text-align:right;color:#0F172A;'>({num})</div>", unsafe_allow_html=True)

def render_capitulo_1():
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
<div class="upc-header"><span>1. Definiciones — Introducción a la Teoría del Buque</span><span>Joan Olivella Puig (Págs. 17–36)</span></div>

<div class="upc-sec">1.1 &nbsp; Definición de Teoría del Buque</div>
<p class="upc-p">La <b>Teoría del Buque</b> es una aplicación de la geometría y de la mecánica al estudio del buque, considerado como estructura que está flotando, parcialmente sumergido en el agua, parcialmente en el aire, o totalmente sumergido en el agua, y que puede moverse con seis grados de libertad en su interacción con la mar y el aire.</p>
<p class="upc-p">La Teoría del Buque puede subdividirse en las siguientes partes:</p>
<ol style="margin: 6px 0 14px 22px; line-height: 1.65;">
  <li>Flotabilidad</li>
  <li>Estabilidad</li>
  <li>Resistencia</li>
  <li>Propulsor</li>
  <li>Maniobrabilidad</li>
  <li>Comportamiento en la mar</li>
</ol>
<p class="upc-p"><i>Flotabilidad.</i> El buque como flotador debe mantener una posición definida con respecto a la superficie del agua.</p>
<p class="upc-p"><i>Estabilidad.</i> Conceptualmente la estabilidad del buque explica su comportamiento cuando es apartado de la posición de equilibrio por una fuerza externa o interna.</p>
<p class="upc-p"><i>Resistencia.</i> Estudio de las resistencias que se oponen al movimiento del buque, fundamentalmente avance, y de la fuerza necesaria para vencerlas.</p>
<p class="upc-p"><i>Propulsor.</i> El medio propulsor ejerce sobre el buque un movimiento determinado. Existen dos grandes grupos de propulsores: por reacción del agua y del aire. Entre los primeros tenemos, remos, chorro, ruedas de paletas y hélices; y entre los segundos vela y chorro.</p>
<p class="upc-p"><i>Maniobrabilidad.</i> Control sobre el cambio de rumbo del buque. Podemos dividirlo en: estabilidad de rumbo, a fin de que el buque navegue a un rumbo determinado la mayor parte del tiempo posible, y cambio de rumbo, esto es, que el buque pueda realizar un cambio de rumbo en el menor tiempo y espacio posibles.</p>
<p class="upc-p"><i>Comportamiento en la mar.</i> La interacción buque-ola, complementada con la estabilidad del mismo, da lugar a tres movimientos de traslación y tres de rotación producidos sobre el buque por el oleaje.</p>

<div class="upc-sec">1.2 &nbsp; Cualidades de los buques</div>
<p class="upc-p">Desde el punto de vista de la Teoría del Buque, las cualidades vendrán determinadas por la subdivisión que hemos realizado de la materia, recibiendo consecuentemente las mismas denominaciones: flotabilidad, estabilidad, resistencia, propulsor, maniobrabilidad y comportamiento en la mar. A estas cualidades podemos añadir las que afectan a la <b>economía del buque</b>: velocidad, autonomía, habitabilidad, peso muerto, capacidad de carga y descarga, así como automatización, y las que afectan a la <b>seguridad del buque</b>: resistencia estructural, compartimentado y servicios de seguridad, de acuerdo con las reglamentaciones nacionales e internacionales.</p>
<p class="upc-p">La problemática que se presenta, no distinta de la de cualquier otro campo, reside en que las cualidades son entre sí a la vez opuestas y complementarias, debiéndose llegar en cada caso a un compromiso entre la operatividad y seguridad del buque.</p>

</div>
<div id="fig-1-1" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    # Fig. 1.1 Planos de referencia — Casco perfecto + Triedro centrado en cuaderna maestra y línea base
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 395" width="100%" height="385" xmlns="http://w3.org">
      <defs>
        <clipPath id="clip-casco-11">
          <path d="M 186,162 Q 425,174 686,160 L 664,213 L 666,242 Q 668,252 654,256 L 266,256 Q 254,242 246,225 L 222,225 L 220,255 L 204,255 L 206,222 Q 186,204 186,162 Z"/>
        </clipPath>
      </defs>
      <rect width="820" height="395" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>

      <!-- 1. Plano Transversal (YZ) centrado en la cuaderna maestra (x = 436) -->
      <polygon points="316,120 556,16 556,204 316,308" fill="#8B1E24" fill-opacity="0.06" stroke="#0F172A" stroke-width="1.3"/>
      <text x="564" y="30" font-size="12.5" font-weight="700" fill="#0F172A">Plano transversal</text>

      <!-- 2. Plano Longitudinal (XZ) envolviendo el buque y apoyado en la quilla -->
      <polygon points="155,82 715,82 715,326 155,326" fill="#0284C7" fill-opacity="0.08" stroke="#0284C7" stroke-width="1.4"/>
      <text x="162" y="344" font-size="12.5" font-weight="700" fill="#0369A1">Plano longitudinal</text>

      <!-- 3. Plano Horizontal (XY) pasando exactamente por la línea base / quilla (y = 256) -->
      <polygon points="75,308 315,204 755,204 515,308" fill="#38BDF8" fill-opacity="0.10" stroke="#0284C7" stroke-width="1.4"/>
      <text x="538" y="296" font-size="12.5" font-weight="700" fill="#0369A1">Plano horizontal</text>

      <!-- Intersecciones discontinuas exactas entre los tres planos -->
      <line x1="436" y1="68" x2="436" y2="256" stroke="#0F172A" stroke-width="1.2" stroke-dasharray="4,3"/>
      <line x1="316" y1="308" x2="556" y2="204" stroke="#0F172A" stroke-width="1.2" stroke-dasharray="4,3"/>
      <line x1="155" y1="256" x2="715" y2="256" stroke="#0284C7" stroke-width="1.2" stroke-dasharray="4,3"/>

      <!-- Casco con paleta naval (obra muerta azul marino + carena rojo patente) -->
      <g clip-path="url(#clip-casco-11)">
        <rect x="180" y="155" width="520" height="58" fill="#1E293B" fill-opacity="0.18"/>
        <rect x="180" y="213" width="520" height="50" fill="#8B1E24" fill-opacity="0.26"/>
      </g>
      <path d="M 186,162 Q 425,174 686,160 L 664,213 L 666,242 Q 668,252 654,256 L 266,256 Q 254,242 246,225 L 222,225 L 220,255 L 204,255 L 206,222 Q 186,204 186,162 Z" fill="none" stroke="#0F172A" stroke-width="2" stroke-linejoin="round"/>
      <line x1="208" y1="213" x2="664" y2="213" stroke="#0284C7" stroke-width="1.4" stroke-dasharray="6,3"/>

      <!-- Ejes X, Y, Z limpios -->
      <text x="448" y="106" font-size="14" font-weight="800" fill="#0F172A">Z</text>
      <text x="646" y="246" font-size="14" font-weight="800" fill="#0F172A">X</text>
      <text x="336" y="292" font-size="14" font-weight="800" fill="#0F172A">Y</text>

      <text x="410" y="382" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.1 Planos de referencia</text>
    </svg></div>""", height=395)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.3 &nbsp; Planos y líneas de referencia</div>
<p class="upc-p">Sobre el buque se sitúan tres planos, longitudinal, horizontal y transversal (<a href="#fig-1-1" class="fig-link">Fig. 1.1</a>), y una serie de líneas, unas actuando de ejes para referir con respecto a ellos cualquier punto del buque, y otras con funciones auxiliares.</p>
<p class="upc-p"><i>Plano longitudinal; plano vertical XZ.</i> Plano vertical trazado en la dirección popa-proa, dividiendo al buque en dos bandas simétricas, denominadas banda de estribor (Er) y banda de babor (Br). Al plano longitudinal limitado por el contorno del buque se le denomina plano diametral.</p>
<p class="upc-p">Sobre este plano diametral se sitúan las siguientes líneas de referencia (<a href="#fig-1-2" class="fig-link">Fig. 1.2</a>):</p>
<p class="upc-p"><i>Línea base.</i> Línea horizontal trazada por el punto más bajo de la quilla. Si ésta es horizontal coincidirán sus trazados; por el contrario, en el caso de que la quilla por construcción tenga pendiente con respecto a la horizontal (quilla con asiento de construcción), el punto de contacto entre base y quilla quedará definido usualmente en la popa, coincidiendo con el punto más bajo de la misma. Nos referiremos a la línea base de construcción o de trazado, según se tenga en cuenta o no el espesor del forro. Es la línea de referencia para las coordenadas verticales.</p>
<p class="upc-p"><i>Línea de flotación.</i> Intersección de la superficie horizontal de la mar —plano de flotación— con el casco del buque, definiendo una línea cerrada que sigue sus formas. Se le denomina de manera habitual flotación. Su proyección sobre el plano diametral da una línea recta, que también recibe el nombre de flotación. Su altura sobre la línea base es el calado.</p>
</div>
<div id="fig-1-2" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    # Fig. 1.2 Plano diametral — A todo color (Obra muerta negra, Obra viva roja y grúas amarillas)
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 300" width="100%" height="295" xmlns="http://w3.org">
      <defs>
        <clipPath id="clip-casco-12">
          <path d="M 92,154 L 652,154 L 660,142 L 700,142 L 690,178 L 692,196 Q 696,208 684,216 L 168,216 Q 135,204 104,192 Q 90,180 92,154 Z"/>
        </clipPath>
      </defs>
      <rect width="820" height="300" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>

      <!-- Superestructura popa en blanco y detalles -->
      <g stroke="#0F172A" stroke-width="1.1" fill="#FFFFFF">
        <rect x="115" y="135" width="24" height="19"/><rect x="117" y="114" width="20" height="21"/>
        <polygon points="118,114 136,114 134,88 120,88" fill="#E2E8F0"/><rect x="120" y="84" width="14" height="4" fill="#1E293B"/>
        <rect x="143" y="135" width="54" height="19"/><rect x="143" y="116" width="54" height="19"/>
        <rect x="143" y="97" width="54" height="19"/><rect x="158" y="84" width="38" height="13"/>
        <polygon points="156,76 198,76 195,84 158,84" fill="#CBD5E1"/>
        <line x1="162" y1="76" x2="162" y2="48" stroke-width="1.5"/>
        <line x1="156" y1="56" x2="168" y2="56"/><line x1="158" y1="64" x2="167" y2="64"/>
      </g>

      <!-- Pareja de grúas popel en amarillo dorado -->
      <g stroke="#92400E" stroke-width="1">
        <rect x="282" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="280,132 294,132 292,98 282,98" fill="#EAB308"/>
        <rect x="372" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="370,132 384,132 382,98 372,98" fill="#EAB308"/>
        <line x1="292" y1="100" x2="372" y2="128" stroke="#D99B26" stroke-width="2.2"/>
        <line x1="372" y1="100" x2="292" y2="128" stroke="#D99B26" stroke-width="2.2"/>
        <line x1="292" y1="128" x2="372" y2="128" stroke="#64748B" stroke-width="1"/>
      </g>

      <!-- Pareja de grúas proel en amarillo dorado -->
      <g stroke="#92400E" stroke-width="1">
        <rect x="468" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="466,132 480,132 478,98 468,98" fill="#EAB308"/>
        <rect x="558" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="556,132 570,132 568,98 558,98" fill="#EAB308"/>
        <line x1="478" y1="100" x2="558" y2="128" stroke="#D99B26" stroke-width="2.2"/>
        <line x1="558" y1="100" x2="478" y2="128" stroke="#D99B26" stroke-width="2.2"/>
        <line x1="478" y1="128" x2="558" y2="128" stroke="#64748B" stroke-width="1"/>
      </g>

      <!-- Brazolas de escotillas y palo de proa -->
      <g fill="#CBD5E1" stroke="#0F172A" stroke-width="1">
        <rect x="206" y="148" width="68" height="6"/><rect x="302" y="148" width="62" height="6"/>
        <rect x="392" y="148" width="68" height="6"/><rect x="488" y="148" width="62" height="6"/>
        <rect x="578" y="148" width="68" height="6"/>
      </g>
      <line x1="665" y1="142" x2="665" y2="112" stroke="#0F172A" stroke-width="1.4"/>
      <line x1="665" y1="120" x2="696" y2="142" stroke="#64748B" stroke-width="1"/>

      <!-- Timón rojo patente y hélice bronce -->
      <polygon points="104,192 122,196 122,216 105,216" fill="#8B1E24" stroke="#0F172A" stroke-width="1.1"/>
      <ellipse cx="131" cy="208" rx="3" ry="9" fill="#D97706" stroke="#0F172A" stroke-width="1"/>
      <line x1="131" y1="208" x2="152" y2="213" stroke="#0F172A" stroke-width="1.4"/>

      <!-- Casco recortado: Obra muerta azul marino oscuro arriba + Obra viva rojo patente abajo -->
      <g clip-path="url(#clip-casco-12)">
        <rect x="85" y="135" width="625" height="43" fill="#1E293B"/>
        <rect x="85" y="178" width="625" height="45" fill="#8B1E24"/>
      </g>
      <path d="M 92,154 L 652,154 L 660,142 L 700,142 L 690,178 L 692,196 Q 696,208 684,216 L 168,216 Q 135,204 104,192 Q 90,180 92,154 Z" fill="none" stroke="#0F172A" stroke-width="1.5"/>

      <!-- Agua y Línea de Flotación (FL) -->
      <rect x="65" y="178" width="665" height="38" fill="#0284C7" fill-opacity="0.16"/>
      <line x1="55" y1="178" x2="740" y2="178" stroke="#0284C7" stroke-width="2.4"/>
      <text x="47" y="182" font-size="12" font-weight="800" fill="#0284C7" text-anchor="end">F</text>
      <text x="748" y="182" font-size="12" font-weight="800" fill="#0284C7">L</text>
      <text x="235" y="171" font-size="11.5" font-weight="700" fill="#FFFFFF">Flotación</text>

      <!-- Línea Base -->
      <line x1="55" y1="216" x2="740" y2="216" stroke="#0F172A" stroke-width="1.8"/>
      <text x="235" y="232" font-size="11.5" font-weight="700" fill="#0F172A">Línea base</text>

      <!-- Perpendiculares exactas -->
      <line x1="115" y1="34" x2="115" y2="245" stroke="#0F172A" stroke-width="1.2" stroke-dasharray="4,3"/>
      <text x="115" y="27" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Ppp</text>
      <line x1="402.5" y1="34" x2="402.5" y2="245" stroke="#0F172A" stroke-width="1.2" stroke-dasharray="4,3"/>
      <text x="402.5" y="27" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Pm</text>
      <line x1="690" y1="34" x2="690" y2="245" stroke="#0F172A" stroke-width="1.2" stroke-dasharray="4,3"/>
      <text x="690" y="27" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Ppr</text>

      <text x="410" y="284" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.2 Plano diametral</text>
    </svg></div>""", height=305)

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><i>Perpendicular de popa (P<sub>pp</sub>).</i> Línea vertical cuya posición queda definida en función de la forma de la popa del buque. En los buques con timón y hélice en el plano diametral, la P<sub>pp</sub> pasa por la cara de popa del codaste popel, mientras que en los buques con timón compensado en el plano diametral, la P<sub>pp</sub> coincide con el eje del timón.</p>
<p class="upc-p"><i>Perpendicular de proa (P<sub>pr</sub>).</i> Línea vertical trazada por la intersección de la línea de flotación que se considere con el canto de proa de la roda. Por tanto esta perpendicular tendrá una posición que variará según la forma de la proa y la flotación tomada. A efectos prácticos se determina que es la perpendicular correspondiente a la flotación de verano o línea de máxima carga.</p>
<p class="upc-p"><i>Perpendicular media (P<sub>m</sub>).</i> Es la perpendicular equidistante entre las perpendiculares de popa y proa. La perpendicular media se utiliza como línea de referencia para las coordenadas longitudinales, aunque también se puede tomar en su lugar la perpendicular de popa.</p>
<p class="upc-p"><i>Plano horizontal o plano base; plano horizontal XY.</i> Plano horizontal que corre por la parte inferior de la quilla, por tanto, paralelo a la superficie de la mar. En el supuesto de que la quilla del buque se haya construido con pendiente (quilla con asiento de construcción), se tomará usualmente el punto más bajo de la quilla para trazar el plano base. El plano horizontal contiene la línea base.</p>
<p class="upc-p"><i>Plano transversal; plano vertical YZ.</i> Plano vertical transversal perpendicular a los planos diametral y base (<a href="#fig-1-3" class="fig-link">Fig. 1.3</a>). Se traza por la perpendicular media o por la perpendicular de popa, llamándose a los planos limitados por los contornos del buque secciones transversales (de la P<sub>m</sub> o P<sub>pp</sub>). En el primer caso se le denomina también cuaderna maestra y su intersección con el plano diametral, coincidente por tanto con la perpendicular media, se denomina, también, por extensión, cuaderna maestra (⊗).</p>
<p class="upc-p">Sobre el plano transversal distinguiremos la línea de referencia siguiente:</p>
</div>
<div id="fig-1-3" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    # Fig. 1.3 Sección transversal — Vista frontal a color con grúas, obra viva roja y mar a los costados
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 350" width="100%" height="340" xmlns="http://w3.org">
      <rect width="820" height="350" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>
      <line x1="410" y1="32" x2="410" y2="66" stroke="#94A3B8" stroke-width="2.2"/>
      <line x1="398" y1="42" x2="422" y2="42" stroke="#94A3B8" stroke-width="1.8"/>
      <line x1="402" y1="51" x2="418" y2="51" stroke="#94A3B8" stroke-width="1.5"/>
      <rect x="362" y="66" width="96" height="14" fill="#CBD5E1" stroke="#64748B" stroke-width="1"/>
      <rect x="366" y="70" width="88" height="5" fill="#475569"/>
      <!-- Capitán Wally con gorra blanca y prismáticos bien visibles en el alerón -->
      <g id="capitan-wally">
        <title>¡Capitán de guardia ojeando el horizonte!</title>
        <rect x="331" y="66" width="9" height="14" rx="2" fill="#0F172A"/>
        <rect x="330.5" y="66.5" width="2.5" height="1.5" fill="#FBBF24"/>
        <rect x="338" y="66.5" width="2.5" height="1.5" fill="#FBBF24"/>
        <circle cx="335.5" cy="62" r="3.4" fill="#FDBA74"/>
        <ellipse cx="335.5" cy="58" rx="5.5" ry="2" fill="#FFFFFF" stroke="#0F172A" stroke-width="0.6"/>
        <rect x="331.5" y="59.2" width="8" height="1.4" fill="#0F172A"/>
        <circle cx="335.5" cy="58.4" r="0.9" fill="#FBBF24"/>
        <path d="M 331,68 L 328,63 L 332,61.5 M 340,68 L 343,63 L 339,61.5" fill="none" stroke="#0F172A" stroke-width="2" stroke-linecap="round"/>
        <circle cx="333.6" cy="61.8" r="2.1" fill="#1E293B" stroke="#0F172A" stroke-width="0.7"/>
        <circle cx="337.4" cy="61.8" r="2.1" fill="#1E293B" stroke="#0F172A" stroke-width="0.7"/>
        <circle cx="333.6" cy="61.8" r="1.1" fill="#38BDF8"/>
        <circle cx="337.4" cy="61.8" r="1.1" fill="#38BDF8"/>
      </g>
      <polygon points="324,80 496,80 496,96 472,102 472,175 348,175 348,102 324,96" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>
      <g fill="#64748B">
        <rect x="360" y="102" width="7" height="7"/><rect x="453" y="102" width="7" height="7"/>
        <rect x="360" y="124" width="7" height="7"/><rect x="453" y="124" width="7" height="7"/>
        <rect x="360" y="146" width="7" height="7"/><rect x="453" y="146" width="7" height="7"/>
      </g>
      <g stroke="#92400E" stroke-width="0.9">
        <rect x="387" y="138" width="16" height="32" fill="#D99B26"/>
        <polygon points="384,138 406,138 403,84 387,84" fill="#EAB308"/>
        <rect x="415" y="138" width="16" height="32" fill="#CA8A04"/>
        <polygon points="413,138 433,138 430,86 416,86" fill="#D99B26"/>
      </g>
      <path d="M 358,168 L 462,168 L 464,186 L 478,188 L 474,225 L 346,225 L 342,188 L 356,186 Z" fill="#1E293B"/>
      <path d="M 410,168 L 462,168 L 464,186 L 478,188 L 474,225 L 410,225 Z" fill="#0F172A" fill-opacity="0.35"/>
      <rect x="374" y="182" width="10" height="8" rx="2" fill="#94A3B8" transform="rotate(-25 379 186)"/>
      <rect x="436" y="182" width="10" height="8" rx="2" fill="#94A3B8" transform="rotate(25 441 186)"/>
      <path d="M 346,225 L 474,225 L 470,268 Q 468,284 450,284 L 370,284 Q 352,284 350,268 Z" fill="#8B1E24"/>
      <path d="M 410,225 L 474,225 L 470,268 Q 468,284 450,284 L 410,284 Z" fill="#5C1116" fill-opacity="0.4"/>
      <rect x="235" y="225" width="350" height="72" fill="#0284C7" fill-opacity="0.22" rx="4"/>
      <line x1="235" y1="225" x2="585" y2="225" stroke="#0284C7" stroke-width="2.6"/>
      <text x="225" y="229" font-size="12" font-weight="800" fill="#0284C7" text-anchor="end">F</text>
      <text x="595" y="229" font-size="12" font-weight="800" fill="#0284C7">L</text>
      <text x="285" y="145" font-size="13" font-weight="800" fill="#0F172A" text-anchor="middle">Er</text>
      <text x="535" y="145" font-size="13" font-weight="800" fill="#0F172A" text-anchor="middle">Br</text>
      <line x1="410" y1="22" x2="410" y2="302" stroke="#0F172A" stroke-width="1.6" stroke-dasharray="6,3"/>
      <text x="410" y="16" font-size="14" font-weight="800" fill="#0F172A" text-anchor="middle">℄</text>
      <text x="410" y="334" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.3 Sección transversal</text>
    </svg></div>""", height=355)

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><i>Línea Central (℄).</i> Intersección del plano diametral con el plano transversal, siendo el eje de simetría del barco sobre el cual se miden las coordenadas transversales de las bandas de Er y Br. Otra denominación que recibe es la de línea de crujía.</p>

<div class="upc-sec">1.4 &nbsp; Flotación</div>
<p class="upc-p"><i>Plano de flotación y superficie de flotación.</i> El plano de flotación coincide con la superficie horizontal de la mar. Su intersección con el casco del buque define la línea de flotación o flotación (<a href="#fig-1-4" class="fig-link">Fig. 1.4</a>), como ya se ha indicado. Al área del plano encerrada por la línea de flotación se le denomina superficie de flotación.</p>
</div>
<div id="fig-1-4" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    # Fig. 1.4 Flotación — Perspectiva clásica del manual modernizada con rayado y transparencias
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 340" width="100%" height="335" xmlns="http://w3.org">
      <defs>
        <pattern id="hatchSF" width="14" height="14" patternTransform="rotate(35 0 0)" patternUnits="userSpaceOnUse">
          <line x1="0" y1="0" x2="0" y2="14" stroke="#0369A1" stroke-width="1.3"/>
        </pattern>
        <marker id="arrB" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F172A"/>
        </marker>
      </defs>
      <rect width="820" height="340" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>

      <!-- 1. Plano de flotación (paralelogramo horizontal en perspectiva) -->
      <polygon points="75,222 255,138 745,138 565,222" fill="#0284C7" fill-opacity="0.06" stroke="#0F172A" stroke-width="1.3" stroke-dasharray="4,3"/>

      <!-- 2. Obra viva sumergida (rojo patente translúcido bajo la flotación) -->
      <path d="M 182,176 Q 410,196 648,176 Q 635,225 612,236 L 208,236 L 204,205 Q 186,192 182,176 Z" fill="#8B1E24" fill-opacity="0.24" stroke="#0F172A" stroke-width="1.8"/>

      <!-- 3. Superficie de flotación (SF) rayada en diagonal como en el libro -->
      <path d="M 182,176 Q 410,154 648,176 Q 410,196 182,176 Z" fill="#38BDF8" fill-opacity="0.22"/>
      <path d="M 182,176 Q 410,154 648,176 Q 410,196 182,176 Z" fill="url(#hatchSF)" stroke="#0284C7" stroke-width="2.4"/>

      <!-- 4. Eje de crujía de trazo y punto (— · — · —) -->
      <line x1="70" y1="176" x2="750" y2="176" stroke="#0F172A" stroke-width="1.1" stroke-dasharray="10,3,2,3"/>

      <!-- 5. Obra muerta translúcida (azul marino suave) y borda superior -->
      <path d="M 176,134 Q 410,114 668,128 L 648,176 Q 410,196 182,176 Q 158,158 176,134 Z" fill="#1E293B" fill-opacity="0.14" stroke="#0F172A" stroke-width="1.9"/>
      <path d="M 176,134 Q 410,152 668,128" fill="none" stroke="#0F172A" stroke-width="1.9"/>

      <!-- Punto F (Centro de flotación) sobre el eje de crujía -->
      <circle cx="318" cy="176" r="4.5" fill="#0F172A"/>
      <text x="302" y="191" font-size="12" font-weight="800" fill="#0F172A">F</text>

      <!-- 4 Cotas técnicas con flechas exactamente como en la Fig. 1.4 del manual -->
      <!-- 1. Centro de flotación -->
      <polyline points="368,44 318,44 318,167" fill="none" stroke="#0F172A" stroke-width="1.2" marker-end="url(#arrB)"/>
      <line x1="368" y1="38" x2="368" y2="50" stroke="#0F172A" stroke-width="1.4"/>
      <text x="376" y="48" font-size="12" font-weight="700" fill="#0F172A">Centro de flotación</text>

      <!-- 2. Plano de flotación -->
      <polyline points="622,82 686,82 686,154" fill="none" stroke="#0F172A" stroke-width="1.2" marker-end="url(#arrB)"/>
      <line x1="622" y1="76" x2="622" y2="88" stroke="#0F172A" stroke-width="1.4"/>
      <text x="614" y="86" font-size="12" font-weight="700" fill="#0F172A" text-anchor="end">Plano de flotación</text>

      <!-- 3. Línea de flotación -->
      <polyline points="435,274 398,274 398,191" fill="none" stroke="#0F172A" stroke-width="1.2" marker-end="url(#arrB)"/>
      <line x1="435" y1="268" x2="435" y2="280" stroke="#0F172A" stroke-width="1.4"/>
      <text x="443" y="278" font-size="12" font-weight="700" fill="#0F172A">Línea de flotación</text>

      <!-- 4. Superficie de flotación -->
      <polyline points="308,302 242,302 242,182" fill="none" stroke="#0F172A" stroke-width="1.2" marker-end="url(#arrB)"/>
      <line x1="308" y1="296" x2="308" y2="308" stroke="#0F172A" stroke-width="1.4"/>
      <text x="316" y="306" font-size="12" font-weight="700" fill="#0F172A">Superficie de flotación</text>

      <text x="410" y="332" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.4 Flotación</text>
    </svg></div>""", height=345)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.5 &nbsp; Carena</div>
<p class="upc-p"><b>Volumen sumergido (∇) y Centro de carena (C):</b> Se denomina volumen sumergido o de carena al volumen limitado por el casco y la superficie de flotación. Su centro de gravedad recibe el nombre de <b>centro de carena (C)</b>, punto de aplicación de la resultante de las presiones hidrostáticas sobre el casco.</p>
<p class="upc-p"><b>Obra viva y obra muerta:</b> Se denomina <i>obra viva</i> a la parte sumergida del casco por debajo de la flotación (su superficie exterior es la <i>superficie mojada</i>). La <i>obra muerta</i> es la parte que queda por encima de la flotación hasta la cubierta más alta continua, resistente y estanca, incluyendo superestructuras estancas (<a href="#fig-1-5" class="fig-link">Fig. 1.5</a>); representa la <b>reserva de flotabilidad</b>. La proyección de la carena sobre el plano diametral se denomina <b>superficie de deriva</b>.</p>
</div>
<div id="fig-1-5" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)
    _eq(r"\text{Coeficiente de flotabilidad} = \frac{\text{Volumen Obra muerta}}{\text{Volumen Obra viva}}", "1.1")

    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 305" width="100%" height="300" xmlns="http://w3.org">
      <defs><clipPath id="clip-casco-15"><path d="M 92,154 L 652,154 L 660,142 L 700,142 L 690,178 L 692,196 Q 696,208 684,216 L 168,216 Q 135,204 104,192 Q 90,180 92,154 Z"/></clipPath></defs>
      <rect width="820" height="305" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>
      <g stroke="#0F172A" stroke-width="1.1" fill="#FFFFFF">
        <rect x="115" y="135" width="24" height="19"/><rect x="117" y="114" width="20" height="21"/>
        <polygon points="118,114 136,114 134,88 120,88" fill="#E2E8F0"/><rect x="120" y="84" width="14" height="4" fill="#1E293B"/>
        <rect x="143" y="135" width="54" height="19"/><rect x="143" y="116" width="54" height="19"/>
        <rect x="143" y="97" width="54" height="19"/><rect x="158" y="84" width="38" height="13"/>
        <polygon points="156,76 198,76 195,84 158,84" fill="#CBD5E1"/><line x1="162" y1="76" x2="162" y2="48" stroke-width="1.5"/>
      </g>
      <g stroke="#92400E" stroke-width="1">
        <rect x="282" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="280,132 294,132 292,98 282,98" fill="#EAB308"/>
        <rect x="372" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="370,132 384,132 382,98 372,98" fill="#EAB308"/>
        <line x1="292" y1="100" x2="372" y2="128" stroke="#D99B26" stroke-width="2.2"/><line x1="372" y1="100" x2="292" y2="128" stroke="#D99B26" stroke-width="2.2"/>
        <rect x="468" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="466,132 480,132 478,98 468,98" fill="#EAB308"/>
        <rect x="558" y="132" width="10" height="22" fill="#CA8A04"/><polygon points="556,132 570,132 568,98 558,98" fill="#EAB308"/>
        <line x1="478" y1="100" x2="558" y2="128" stroke="#D99B26" stroke-width="2.2"/><line x1="558" y1="100" x2="478" y2="128" stroke="#D99B26" stroke-width="2.2"/>
      </g>
      <polygon points="104,192 122,196 122,216 105,216" fill="#8B1E24" stroke="#0F172A" stroke-width="1.1"/>
      <ellipse cx="131" cy="208" rx="3" ry="9" fill="#D97706" stroke="#0F172A" stroke-width="1"/>
      <g clip-path="url(#clip-casco-15)">
        <rect x="85" y="135" width="625" height="43" fill="#1E293B"/><rect x="85" y="178" width="625" height="45" fill="#8B1E24"/>
      </g>
      <path d="M 92,154 L 652,154 L 660,142 L 700,142 L 690,178 L 692,196 Q 696,208 684,216 L 168,216 Q 135,204 104,192 Q 90,180 92,154 Z" fill="none" stroke="#0F172A" stroke-width="1.6"/>
      <line x1="115" y1="30" x2="115" y2="232" stroke="#64748B" stroke-width="1.1" stroke-dasharray="4,3"/><text x="115" y="24" font-size="11" font-weight="800" fill="#0F172A" text-anchor="middle">Ppp</text>
      <line x1="402.5" y1="30" x2="402.5" y2="232" stroke="#64748B" stroke-width="1.1" stroke-dasharray="4,3"/><text x="402.5" y="24" font-size="11" font-weight="800" fill="#0F172A" text-anchor="middle">Pm</text>
      <line x1="690" y1="30" x2="690" y2="232" stroke="#64748B" stroke-width="1.1" stroke-dasharray="4,3"/><text x="690" y="24" font-size="11" font-weight="800" fill="#0F172A" text-anchor="middle">Ppr</text>
      <text x="535" y="170" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">OBRA MUERTA</text>
      <text x="535" y="206" font-size="10.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">OBRA VIVA / CARENA (∇)</text>
      <rect x="65" y="178" width="665" height="58" fill="#0284C7" fill-opacity="0.16" rx="4"/>
      <line x1="55" y1="178" x2="740" y2="178" stroke="#0284C7" stroke-width="2.5"/>
      <text x="47" y="182" font-size="12" font-weight="800" fill="#0284C7" text-anchor="end">F</text><text x="748" y="182" font-size="12" font-weight="800" fill="#0284C7">L</text>
      <circle cx="242" cy="178" r="4.5" fill="#38BDF8" stroke="#0F172A" stroke-width="1.5"/><text x="230" y="171" font-size="11.5" font-weight="800" fill="#FFFFFF">F</text>
      <circle cx="248" cy="197" r="4.5" fill="#FBBF24" stroke="#0F172A" stroke-width="1.5"/><text x="260" y="201" font-size="11.5" font-weight="800" fill="#FBBF24">C</text>
      <text x="410" y="286" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.5 Obra muerta y obra viva (carena)</text>
    </svg></div>""", height=305)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.6 &nbsp; Desplazamiento (Δ)</div>
<p class="upc-p">Es el peso del buque para una condición de carga dada, que será igual al peso del agua desalojada por el volumen sumergido correspondiente a esta situación:</p>
</div>""", unsafe_allow_html=True)
    _eq(r"\Delta = \nabla \cdot \gamma \quad [\text{Tm}]", "1.2")
    st.markdown("""<div class="upc-doc">
<p class="upc-p">En medidas inglesas el desplazamiento viene dado en toneladas largas (<i>Long Ton</i>, <b>1 LT = 1,016 Tm</b>), siendo el volumen de carena en pies cúbicos y los factores de estiba del agua salada y dulce <b>35 ft³/LT</b> y <b>35,84 ft³/LT</b>, respectivamente:</p>
</div>""", unsafe_allow_html=True)
    _eq(r"\Delta_{\text{salada}} = \frac{\nabla}{35} \quad [\text{LT}]", "1.3")
    _eq(r"\Delta_{\text{dulce}} = \frac{\nabla}{35,84} \quad [\text{LT}]", "1.4")
    st.markdown("""<div class="upc-doc">
<p class="upc-p">Relación entre factores de estiba y peso específico del agua:</p>
</div>""", unsafe_allow_html=True)
    _eq(r"\frac{FE \ (\text{ft}^3/\text{LT})}{35,84} = FE \ (\text{m}^3/\text{Tm})", "1.5")
    _eq(r"\gamma \ (\text{Tm/m}^3) = \frac{1}{FE \ (\text{m}^3/\text{Tm})}", "1.6")

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><b>Tipos de desplazamiento, pesos y escala de peso muerto (<a href="#fig-1-6" class="fig-link">Fig. 1.6</a>):</b><br>
• <b>Desplazamiento en rosca:</b> Peso del buque completada su construcción, con maquinaria, instalaciones, botes y accesorios.<br>
• <b>Desplazamiento en lastre:</b> Desplazamiento en rosca aumentado con los pesos necesarios para navegar sin carga comercial (combustible, aceite, agua, tripulación, víveres y lastre).<br>
• <b>Desplazamiento en máxima carga:</b> Peso cargado hasta los máximos calados permitidos por la IMO (flotación de verano C<sub>v</sub>).<br>
• <b>Desplazamiento en carga:</b> Peso para cualquier otra condición intermedia.<br>
• <b>Centro de gravedad del buque (G):</b> Punto de aplicación del peso total del buque.<br>
• <b>Peso muerto (TPM):</b> Diferencia entre el desplazamiento a un calado y el desplazamiento en rosca (carga + pertrechos). <b>Porte:</b> Peso exclusivo de la carga, pasaje y equipaje. <b>Exponente de carga:</b> Relación entre el porte y el desplazamiento.<br>
• <b>Escala de peso muerto (<a href="#fig-1-6" class="fig-link">Fig. 1.6</a>):</b> Tabla gráfica graduada donde entrando con el calado (en metros o pies) se leen directamente Δ, TPM, T<sub>c</sub>, M<sub>u</sub> y francobordo.</p>
</div>
<div id="fig-1-6" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    # Fig. 1.6 Escala de Peso Muerto — Cursor/Ruler interactivo centimétrico
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:12px;">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:8px;flex-wrap:wrap;">
      <span style="font-size:11.5px;font-weight:800;color:#0F172A;letter-spacing:0.04em;">ESCALA DE PESO MUERTO (Mueve el cursor para leer)</span>
      <div style="display:flex;align-items:center;gap:8px;">
        <label style="font-size:11.5px;font-weight:700;color:#B45309;">Calado (C):</label>
        <input id="dw-slider" type="range" min="3.40" max="8.20" step="0.01" value="6.00" style="width:180px;accent-color:#D97706;cursor:pointer;">
        <span id="dw-val" style="font-size:12px;font-weight:800;color:#0284C7;min-width:54px;">6,00 m</span>
      </div>
    </div>
    <div id="dw-readout" style="background:#FEF3C7;border:1px solid #F59E0B;border-radius:6px;padding:6px 12px;margin-bottom:8px;font-size:11.5px;font-weight:700;color:#92400E;text-align:center;">
      C = 6,00 m (19' 08") &nbsp;|&nbsp; Francobordo = 290 cm &nbsp;|&nbsp; Δ = 8.950 Tm &nbsp;|&nbsp; TPM = 5.650 Tm &nbsp;|&nbsp; Tc = 16,80 Tm/cm &nbsp;|&nbsp; Mu = 121,0 Tm·m/cm
    </div>
    <svg id="dw-svg" viewBox="0 0 820 355" width="100%" height="345" xmlns="http://w3.org" style="cursor:ns-resize;user-select:none;">
      <g font-size="10.5" font-weight="700" text-anchor="middle">
        <rect x="45" y="6" width="105" height="34" rx="4" fill="#1E293B"/><text x="97" y="21" fill="#FFF">Francobordo</text><text x="97" y="34" fill="#94A3B8" font-size="9">(cm)</text>
        <rect x="162" y="6" width="105" height="34" rx="4" fill="#0284C7"/><text x="214" y="21" fill="#FFF">Calado (C)</text><text x="214" y="34" fill="#E0F2FE" font-size="9">(metros)</text>
        <rect x="279" y="6" width="110" height="34" rx="4" fill="#1E293B"/><text x="334" y="21" fill="#FFF">Desplazamiento</text><text x="334" y="34" fill="#94A3B8" font-size="9">(Δ Tm)</text>
        <rect x="401" y="6" width="110" height="34" rx="4" fill="#059669"/><text x="456" y="21" fill="#FFF">Peso Muerto</text><text x="456" y="34" fill="#D1FAE5" font-size="9">(TPM Tm)</text>
        <rect x="523" y="6" width="110" height="34" rx="4" fill="#1E293B"/><text x="578" y="21" fill="#FFF">Tc / Mu</text><text x="578" y="34" fill="#94A3B8" font-size="9">(Tm/cm | Tm·m)</text>
        <rect x="645" y="6" width="110" height="34" rx="4" fill="#0284C7"/><text x="700" y="21" fill="#FFF">Calado (C)</text><text x="700" y="34" fill="#E0F2FE" font-size="9">(pies / pulg)</text>
      </g>
      <g fill="#FFFFFF" stroke="#94A3B8" stroke-width="1">
        <rect x="45" y="45" width="105" height="250"/><rect x="162" y="45" width="105" height="250"/>
        <rect x="279" y="45" width="110" height="250"/><rect x="401" y="45" width="110" height="250"/>
        <rect x="523" y="45" width="110" height="250"/><rect x="645" y="45" width="110" height="250"/>
      </g>
      <g id="dw-ticks"></g>
      <g font-size="9.5" font-weight="700" fill="#0F172A">
        <text x="82" y="58" text-anchor="end">90</text><text x="198" y="58" text-anchor="end" fill="#0284C7">8,00</text><text x="318" y="58" text-anchor="end">12.450</text><text x="440" y="58" text-anchor="end" fill="#059669">9.150</text><text x="560" y="58" text-anchor="end">18,4</text><text x="684" y="58" text-anchor="end" fill="#0284C7">26'03"</text>
        <text x="82" y="108" text-anchor="end">190</text><text x="198" y="108" text-anchor="end" fill="#0284C7">7,00</text><text x="318" y="108" text-anchor="end">10.680</text><text x="440" y="108" text-anchor="end" fill="#059669">7.380</text><text x="560" y="108" text-anchor="end">17,6</text><text x="684" y="108" text-anchor="end" fill="#0284C7">22'11"</text>
        <text x="82" y="158" text-anchor="end">290</text><text x="198" y="158" text-anchor="end" fill="#0284C7">6,00</text><text x="318" y="158" text-anchor="end">8.950</text><text x="440" y="158" text-anchor="end" fill="#059669">5.650</text><text x="560" y="158" text-anchor="end">16,8</text><text x="684" y="158" text-anchor="end" fill="#0284C7">19'08"</text>
        <text x="82" y="208" text-anchor="end">390</text><text x="198" y="208" text-anchor="end" fill="#0284C7">5,00</text><text x="318" y="208" text-anchor="end">7.310</text><text x="440" y="208" text-anchor="end" fill="#059669">4.010</text><text x="560" y="208" text-anchor="end">16,0</text><text x="684" y="208" text-anchor="end" fill="#0284C7">16'05"</text>
        <text x="82" y="258" text-anchor="end">490</text><text x="198" y="258" text-anchor="end" fill="#0284C7">4,00</text><text x="318" y="258" text-anchor="end">5.740</text><text x="440" y="258" text-anchor="end" fill="#059669">2.440</text><text x="560" y="258" text-anchor="end">15,2</text><text x="684" y="258" text-anchor="end" fill="#0284C7">13'01"</text>
      </g>
      <line x1="35" y1="65" x2="765" y2="65" stroke="#DC2626" stroke-width="1.4" stroke-dasharray="5,3"/>
      <text x="769" y="68" font-size="9.5" font-weight="800" fill="#DC2626">S (Cv)</text>

      <!-- Cursor/Ruler móvil transparente con borde dorado -->
      <g id="dw-cursor" transform="translate(0, 155)">
        <rect x="35" y="-11" width="730" height="22" rx="4" fill="#F59E0B" fill-opacity="0.22" stroke="#D97706" stroke-width="1.8"/>
        <line x1="35" y1="0" x2="765" y2="0" stroke="#B45309" stroke-width="1.6"/>
        <polygon points="28,-6 37,0 28,6" fill="#D97706"/><polygon points="772,-6 763,0 772,6" fill="#D97706"/>
      </g>

      <text x="410" y="342" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.6 Escala de peso muerto</text>
    </svg>
    <script>
      const ticksG = document.getElementById("dw-ticks");
      [102, 219, 339, 461, 583, 705].forEach(cx => {
        const ax = document.createElementNS("http://w3.org", "line");
        ax.setAttribute("x1", cx); ax.setAttribute("x2", cx); ax.setAttribute("y1", 45); ax.setAttribute("y2", 295);
        ax.setAttribute("stroke", "#334155"); ax.setAttribute("stroke-width", "0.9"); ticksG.appendChild(ax);
        for (let y = 55; y <= 285; y += 5) {
          const m = (y - 55) % 50 === 0, h = (y - 55) % 25 === 0;
          const len = m ? 13 : (h ? 8 : 4);
          const l = document.createElementNS("http://w3.org", "line");
          l.setAttribute("x1", cx - len); l.setAttribute("x2", cx + len); l.setAttribute("y1", y); l.setAttribute("y2", y);
          l.setAttribute("stroke", m ? "#0F172A" : "#64748B"); l.setAttribute("stroke-width", m ? "1.3" : "0.7");
          ticksG.appendChild(l);
        }
      });
      const slider = document.getElementById("dw-slider"), cursor = document.getElementById("dw-cursor");
      const valSpan = document.getElementById("dw-val"), readout = document.getElementById("dw-readout"), svg = document.getElementById("dw-svg");
      function actualizarRuler(c) {
        c = Math.max(3.40, Math.min(8.20, c));
        slider.value = c.toFixed(2);
        const y = 55 + (8.00 - c) * 50;
        cursor.setAttribute("transform", `translate(0, ${y.toFixed(1)})`);
        const fb = Math.round(90 + (8.00 - c) * 100);
        const disp = Math.round(5740 + (c - 4.00) * 1677.5);
        const tpm = Math.max(0, disp - 3300);
        const tc = (15.2 + (c - 4.00) * 0.80).toFixed(2);
        const mu = (102.8 + (c - 4.00) * 9.80).toFixed(1);
        const totPulg = Math.round(c * 39.3701);
        const ft = Math.floor(totPulg / 12), inch = String(totPulg % 12).padStart(2, "0");
        const cTxt = c.toFixed(2).replace(".", ",");
        valSpan.textContent = `${cTxt} m`;
        readout.innerHTML = `C = <b>${cTxt} m</b> (${ft}' ${inch}") &nbsp;|&nbsp; Francobordo = <b>${fb} cm</b> &nbsp;|&nbsp; Δ = <b>${disp.toLocaleString("es-ES")} Tm</b> &nbsp;|&nbsp; TPM = <b>${tpm.toLocaleString("es-ES")} Tm</b> &nbsp;|&nbsp; Tc = <b>${tc.replace(".", ",")} Tm/cm</b> &nbsp;|&nbsp; Mu = <b>${mu.replace(".", ",")} Tm·m/cm</b>`;
      }
      slider.addEventListener("input", () => actualizarRuler(parseFloat(slider.value)));
      let drag = false;
      svg.addEventListener("mousedown", e => { drag = true; moverConRaton(e); });
      window.addEventListener("mouseup", () => drag = false);
      svg.addEventListener("mousemove", e => { if (drag) moverConRaton(e); });
      function moverConRaton(e) {
        const pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
        const ySvg = pt.matrixTransform(svg.getScreenCTM().inverse()).y;
        actualizarRuler(8.00 - (ySvg - 55) / 50);
      }
    </script>
    </div>""", height=430)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.7 y 1.8 &nbsp; Arqueo y Dimensiones</div>
<p class="upc-p"><b>Arqueo:</b> Expresión del tamaño del buque según el Convenio Internacional de Arqueo de 1969 de la IMO, dividido en <i>Arqueo Bruto (GT)</i> y <i>Arqueo Neto (NT)</i>.</p>
<p class="upc-p"><b>Esloras (<a href="#fig-1-7" class="fig-link">Fig. 1.7</a>):</b><br>
• <b>Eslora de trazado (E<sub>T</sub>):</b> Medida sobre la flotación de verano desde P<sub>pp</sub> hasta la cara interior (de trazado) de la roda.<br>
• <b>Eslora entre perpendiculares (E<sub>pp</sub>):</b> Distancia horizontal entre P<sub>pp</sub> y P<sub>pr</sub>.<br>
• <b>Eslora de la carena (E<sub>∇</sub>):</b> Distancia longitudinal máxima de la parte sumergida del casco para una flotación dada.<br>
• <b>Eslora de la flotación (E<sub>fl</sub>):</b> Longitud de la línea de flotación considerada medida entre sus extremos de popa y proa.<br>
• <b>Eslora total o máxima (E):</b> Distancia entre dos planos perpendiculares al diametral y base que pasan por los puntos más salientes de popa y proa.</p>

</div>
<div id="fig-1-7" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    # Fig. 1.7 Esloras — Fidelidad total al manual con las 5 esloras, dos flotaciones y Disco Plimsoll
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 390" width="100%" height="385" xmlns="http://w3.org">
      <defs>
        <marker id="aL" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 10 1 L 0 5 L 10 9 z" fill="#0F172A"/></marker>
        <marker id="aR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#0F172A"/></marker>
        <clipPath id="clip-casco-17">
          <path d="M 55,68 L 165,68 L 185,82 L 645,82 L 662,68 L 765,68 Q 735,112 722,146 Q 705,172 672,172 L 136,172 Q 130,152 118,144 L 88,140 Q 62,126 55,68 Z"/>
        </clipPath>
      </defs>
      <rect width="820" height="390" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>
      <line x1="100" y1="30" x2="100" y2="275" stroke="#0F172A" stroke-width="1.1" stroke-dasharray="3,2"/><text x="100" y="23" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Ppp</text>
      <line x1="418" y1="30" x2="418" y2="335" stroke="#0F172A" stroke-width="1.1" stroke-dasharray="3,2"/><text x="418" y="23" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Pm</text>
      <line x1="736" y1="30" x2="736" y2="275" stroke="#0F172A" stroke-width="1.1" stroke-dasharray="3,2"/><text x="736" y="23" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Ppr</text>
      <g clip-path="url(#clip-casco-17)">
        <rect x="50" y="65" width="720" height="53" fill="#1E293B" fill-opacity="0.14"/>
        <rect x="50" y="118" width="720" height="56" fill="#8B1E24" fill-opacity="0.18"/>
      </g>
      <polygon points="80,140 108,142 108,172 80,172" fill="#E2E8F0" stroke="#0F172A" stroke-width="1.4"/><circle cx="101" cy="147" r="2.2" fill="#0F172A"/>
      <path d="M 55,68 L 165,68 L 185,82 L 645,82 L 662,68 L 765,68 Q 735,112 722,146 Q 705,172 672,172 L 136,172 Q 130,152 118,144 L 88,140 Q 62,126 55,68 Z" fill="none" stroke="#0F172A" stroke-width="1.8"/>
      <path d="M 754,68 Q 726,110 714,145 Q 698,168 668,172" fill="none" stroke="#475569" stroke-width="1.1" stroke-dasharray="3,2"/>
      <line x1="58" y1="88" x2="752" y2="88" stroke="#64748B" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="42" y1="118" x2="782" y2="118" stroke="#0284C7" stroke-width="2"/><text x="36" y="114" font-size="11.5" font-weight="800" fill="#0284C7" text-anchor="end">F</text><text x="786" y="114" font-size="11.5" font-weight="800" fill="#0284C7">L</text>
      <line x1="42" y1="142" x2="782" y2="142" stroke="#0F172A" stroke-width="1.3"/><text x="36" y="138" font-size="11" font-weight="700" fill="#0F172A" text-anchor="end">F'</text><text x="786" y="138" font-size="11" font-weight="700" fill="#0F172A">L'</text>
      <circle cx="418" cy="118" r="11" fill="#FFFFFF" stroke="#0F172A" stroke-width="2.2"/><line x1="398" y1="118" x2="438" y2="118" stroke="#0F172A" stroke-width="2.5"/>
      <line x1="55" y1="68" x2="55" y2="335" stroke="#64748B" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="65" y1="118" x2="65" y2="305" stroke="#0284C7" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="122" y1="144" x2="122" y2="215" stroke="#8B1E24" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="722" y1="142" x2="722" y2="215" stroke="#8B1E24" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="729" y1="118" x2="729" y2="245" stroke="#475569" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="765" y1="68" x2="765" y2="335" stroke="#64748B" stroke-width="1" stroke-dasharray="2,2"/>
      <g font-size="11.5" font-weight="700" fill="#0F172A">
        <line x1="124" y1="205" x2="720" y2="205" stroke="#0F172A" stroke-width="1.3" marker-start="url(#aL)" marker-end="url(#aR)"/><text x="165" y="200">Eslora de la carena (E∇)</text>
        <line x1="102" y1="235" x2="727" y2="235" stroke="#0F172A" stroke-width="1.3" marker-start="url(#aL)" marker-end="url(#aR)"/><text x="165" y="230">Eslora de trazado (ET)</text>
        <line x1="102" y1="265" x2="734" y2="265" stroke="#0284C7" stroke-width="1.5" marker-start="url(#aL)" marker-end="url(#aR)"/><text x="165" y="260" fill="#0369A1">Eslora entre perpendiculares (Epp)</text>
        <line x1="67" y1="295" x2="734" y2="295" stroke="#0F172A" stroke-width="1.3" marker-start="url(#aL)" marker-end="url(#aR)"/><text x="165" y="290">Eslora de la flotación (Efl)</text>
        <line x1="57" y1="325" x2="763" y2="325" stroke="#0F172A" stroke-width="1.4" marker-start="url(#aL)" marker-end="url(#aR)"/><text x="165" y="320">Eslora total (E)</text>
      </g>
      <text x="410" y="374" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.7 Esloras</text>
    </svg></div>""", height=395)

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><b>Mangas (<a href="#fig-1-8" class="fig-link">Fig. 1.8</a>):</b><br>
• <b>Manga de trazado (M<sub>T</sub>):</b> Máxima anchura del casco medida fuera de miembros, es decir, por la cara interior del forro exterior.<br>
• <b>Manga fuera de forros o máxima en el fuerte (M<sub>M</sub>):</b> Máxima anchura del casco medida por la cara exterior del forro.<br>
• <b>Manga máxima de flotación (M<sub>fl</sub>):</b> Máxima anchura de la superficie de flotación considerada.</p>
<p class="upc-p"><b>Puntales (<a href="#fig-1-8" class="fig-link">Fig. 1.8</a>):</b><br>
• <b>Puntal de trazado (P<sub>T</sub>):</b> Distancia vertical medida en la cuaderna maestra desde la línea base de trazado (cara superior de la quilla) hasta el canto superior del bao de la cubierta principal en el costado.<br>
• <b>Puntal máximo o de construcción (P<sub>c</sub>):</b> Distancia vertical medida desde la cara inferior de la quilla hasta la cara superior de la cubierta principal en el costado.<br>
• <b>Puntal de entrepuente (P<sub>e</sub>):</b> Distancia vertical entre dos cubiertas consecutivas en el costado.</p>
</div>
<div id="fig-1-8" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    # Fig. 1.8 Mangas y puntales — Sección maestra con forro interior/exterior y cotas exactas
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 385" width="100%" height="380" xmlns="http://w3.org">
      <defs>
        <marker id="mL" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 10 1 L 0 5 L 10 9 z" fill="#0F172A"/></marker>
        <marker id="mR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 10 5 L 0 9 z" fill="#0F172A"/></marker>
        <marker id="mU" viewBox="0 0 10 10" refX="5" refY="2" markerWidth="6" markerHeight="6" orient="auto"><path d="M 1 10 L 5 0 L 9 10 z" fill="#0F172A"/></marker>
        <marker id="mD" viewBox="0 0 10 10" refX="5" refY="8" markerWidth="6" markerHeight="6" orient="auto"><path d="M 1 0 L 5 10 L 9 0 z" fill="#0F172A"/></marker>
      </defs>
      <rect width="820" height="385" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>

      <!-- Eje de crujía ℄ pasante -->
      <line x1="410" y1="22" x2="410" y2="335" stroke="#0F172A" stroke-width="1.3" stroke-dasharray="6,3"/>
      <text x="410" y="16" font-size="13.5" font-weight="800" fill="#0F172A" text-anchor="middle">℄</text>

      <!-- Agua de flotación translúcida bajo FL -->
      <rect x="210" y="168" width="400" height="82" fill="#0284C7" fill-opacity="0.11" rx="4"/>

      <!-- Casco exterior (fuera de forros) -->
      <path d="M 272,62 Q 410,46 548,62 L 556,142 Q 558,242 508,242 L 312,242 Q 262,242 264,142 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="2"/>
      <!-- Línea interior del forro (trazado) -->
      <path d="M 278,66 Q 410,50 542,66 L 550,142 Q 552,236 505,236 L 315,236 Q 268,236 270,142 Z" fill="none" stroke="#64748B" stroke-width="1.1" stroke-dasharray="3,2"/>

      <!-- Cubierta de entrepuente y doble fondo -->
      <line x1="275" y1="118" x2="545" y2="118" stroke="#0F172A" stroke-width="1.5"/>
      <line x1="286" y1="210" x2="534" y2="210" stroke="#334155" stroke-width="1.3"/>
      <text x="410" y="96" font-size="10" font-weight="600" fill="#475569" text-anchor="middle">Entrepuente</text>
      <text x="410" y="156" font-size="10.5" font-weight="600" fill="#475569" text-anchor="middle">Bodega</text>

      <!-- Línea de flotación F — L -->
      <line x1="205" y1="168" x2="615" y2="168" stroke="#0284C7" stroke-width="2.2"/>
      <text x="197" y="172" font-size="11.5" font-weight="800" fill="#0284C7" text-anchor="end">F</text>
      <text x="623" y="172" font-size="11.5" font-weight="800" fill="#0284C7">L</text>

      <!-- Proyecciones verticales para las 3 Mangas -->
      <line x1="264" y1="142" x2="264" y2="322" stroke="#0F172A" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="556" y1="142" x2="556" y2="322" stroke="#0F172A" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="270" y1="142" x2="270" y2="294" stroke="#64748B" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="550" y1="142" x2="550" y2="294" stroke="#64748B" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="267" y1="168" x2="267" y2="266" stroke="#0284C7" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="553" y1="168" x2="553" y2="266" stroke="#0284C7" stroke-width="1" stroke-dasharray="2,2"/>

      <!-- Cotas horizontales de Mangas -->
      <g font-size="11" font-weight="700" text-anchor="middle">
        <line x1="269" y1="264" x2="551" y2="264" stroke="#0284C7" stroke-width="1.4" marker-start="url(#mL)" marker-end="url(#mR)"/>
        <text x="410" y="259" fill="#0369A1">Manga de flotación (Mfl)</text>

        <line x1="272" y1="292" x2="548" y2="292" stroke="#475569" stroke-width="1.3" marker-start="url(#mL)" marker-end="url(#mR)"/>
        <text x="410" y="287" fill="#334155">Manga de trazado (MT)</text>

        <line x1="266" y1="320" x2="554" y2="320" stroke="#0F172A" stroke-width="1.5" marker-start="url(#mL)" marker-end="url(#mR)"/>
        <text x="410" y="315" fill="#0F172A">Manga fuera de forros (MM)</text>
      </g>

      <!-- Proyecciones horizontales para los 3 Puntales (a la derecha) -->
      <line x1="548" y1="62" x2="675" y2="62" stroke="#0F172A" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="542" y1="66" x2="635" y2="66" stroke="#64748B" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="545" y1="118" x2="600" y2="118" stroke="#0F172A" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="505" y1="236" x2="635" y2="236" stroke="#64748B" stroke-width="1" stroke-dasharray="2,2"/>
      <line x1="508" y1="242" x2="675" y2="242" stroke="#0F172A" stroke-width="1" stroke-dasharray="2,2"/>

      <!-- Cotas verticales de Puntales -->
      <g font-size="10.5" font-weight="700">
        <!-- Puntal de entrepuente -->
        <line x1="592" y1="64" x2="592" y2="116" stroke="#059669" stroke-width="1.4" marker-start="url(#mU)" marker-end="url(#mD)"/>
        <text x="598" y="94" fill="#047857">Pe</text>

        <!-- Puntal de trazado PT -->
        <line x1="630" y1="68" x2="630" y2="234" stroke="#475569" stroke-width="1.4" marker-start="url(#mU)" marker-end="url(#mD)"/>
        <text x="636" y="152" fill="#334155">PT</text>

        <!-- Puntal de construcción Pc -->
        <line x1="670" y1="64" x2="670" y2="240" stroke="#DC2626" stroke-width="1.5" marker-start="url(#mU)" marker-end="url(#mD)"/>
        <text x="677" y="152" fill="#DC2626">Puntal (Pc)</text>
      </g>

      <text x="410" y="368" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.8 Mangas y puntales</text>
    </svg></div>""", height=390)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.9 &nbsp; Calados, asiento, alteración y francobordo</div>
<p class="upc-p">El <b>calado (C, T, d)</b> es la distancia vertical entre una flotación cualquiera y la línea base, con el espesor del forro incluido (si no se incluye, se denomina <i>calado de trazado</i>). Distinguimos el <b>calado de popa (C<sub>pp</sub>)</b>, medido sobre P<sub>pp</sub>, y el <b>calado de proa (C<sub>pr</sub>)</b>, medido sobre P<sub>pr</sub> (<a href="#fig-1-9" class="fig-link">Fig. 1.9</a>).</p>
<p class="upc-p">La diferencia entre el calado de popa y el de proa se denomina <b>asiento (A)</b>: si C<sub>pp</sub> > C<sub>pr</sub> (A > 0) el asiento es <i>apopante</i>; si C<sub>pp</sub> < C<sub>pr</sub> (A < 0) es <i>aproante</i>; y si C<sub>pp</sub> = C<sub>pr</sub> (A = 0) el buque está <i>en aguas iguales</i> o adrizado longitudinalmente. La variación de asiento entre dos flotaciones recibe el nombre de <b>alteración (a)</b>:</p>
</div>""", unsafe_allow_html=True)
    _eq(r"A = C_{pp} - C_{pr}", "1.7")
    _eq(r"a = A_f - A_i", "1.8")
    _eq(r"A_i = C_{ppi} - C_{pri} \quad | \quad A_f = C_{ppf} - C_{prf}", "1.9 – 1.10")
    st.markdown("""<div class="upc-doc">
<p class="upc-p">El <b>calado en el medio (C<sub>pm</sub>)</b> es la semisuma de los calados de popa y proa (mayor que el calado leído en la escala media si hay <i>quebranto</i> y menor si hay <i>arrufo</i>). El <b>calado medio (C<sub>m</sub>)</b> es el calado correspondiente a la vertical del centro de flotación (F). El <b>francobordo</b> es la distancia vertical medida en el costado desde la cubierta de francobordo hasta la flotación.</p>
</div>""", unsafe_allow_html=True)
    _eq(r"C_{pm} = \frac{C_{pp} + C_{pr}}{2}", "1.11")
    st.markdown('<div id="fig-1-9" style="scroll-margin-top: 24px;"></div>', unsafe_allow_html=True)
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 295" width="100%" height="290" xmlns="http://w3.org">
      <defs>
        <marker id="arrU" viewBox="0 0 10 10" refX="5" refY="2" markerWidth="6" markerHeight="6" orient="auto"><path d="M 1 10 L 5 0 L 9 10 z" fill="#0F172A"/></marker>
        <marker id="arrD" viewBox="0 0 10 10" refX="5" refY="8" markerWidth="6" markerHeight="6" orient="auto"><path d="M 1 0 L 5 10 L 9 0 z" fill="#0F172A"/></marker>
      </defs>
      <rect width="820" height="295" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>

      <!-- Perpendiculares principales -->
      <line x1="130" y1="30" x2="130" y2="245" stroke="#64748B" stroke-width="1.2" stroke-dasharray="4,3"/>
      <text x="130" y="23" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Ppp</text>

      <line x1="410" y1="30" x2="410" y2="245" stroke="#64748B" stroke-width="1.2" stroke-dasharray="4,3"/>
      <text x="410" y="23" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Pm</text>

      <line x1="690" y1="30" x2="690" y2="245" stroke="#64748B" stroke-width="1.2" stroke-dasharray="4,3"/>
      <text x="690" y="23" font-size="12" font-weight="800" fill="#0F172A" text-anchor="middle">Ppr</text>

      <!-- Casco con bovedilla, timón y roda lanzada -->
      <polygon points="104,168 128,170 128,208 104,208" fill="#E2E8F0" stroke="#0F172A" stroke-width="1.4"/>
      <path d="M 82,70 L 722,70 L 690,185 Q 682,208 655,208 L 165,208 Q 154,185 142,172 L 108,168 Q 88,145 82,70 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="1.8"/>

      <!-- Flotación paralela de referencia (Verano Cv) -->
      <line x1="65" y1="132" x2="755" y2="132" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5,3"/>
      <circle cx="410" cy="132" r="8" fill="#FFFFFF" stroke="#64748B" stroke-width="1.5"/>

      <!-- Masa de agua y Flotación inclinada con asiento apopante -->
      <polygon points="65,104 755,162 755,224 65,224" fill="#0284C7" fill-opacity="0.14"/>
      <line x1="65" y1="104" x2="755" y2="162" stroke="#0284C7" stroke-width="2.5"/>
      <text x="58" y="108" font-size="11.5" font-weight="800" fill="#0284C7" text-anchor="end">F</text>
      <text x="762" y="166" font-size="11.5" font-weight="800" fill="#0284C7">L</text>

      <!-- Línea Base -->
      <line x1="65" y1="208" x2="755" y2="208" stroke="#0F172A" stroke-width="1.9"/>
      <text x="245" y="222" font-size="11" font-weight="700" fill="#0F172A">Línea base</text>

      <!-- Proyección horizontal de Cpp hasta proa para visualizar el Asiento A = Cpp - Cpr -->
      <line x1="130" y1="110" x2="735" y2="110" stroke="#DC2626" stroke-width="1.1" stroke-dasharray="3,2"/>

      <!-- Cotas verticales limpias y sin solapes -->
      <!-- 1. Cpp (en Ppp: y=110 a y=208) -->
      <line x1="130" y1="112" x2="130" y2="206" stroke="#0284C7" stroke-width="1.8" marker-start="url(#arrU)" marker-end="url(#arrD)"/>
      <rect x="85" y="138" width="38" height="18" rx="3" fill="#F8FAFC" fill-opacity="0.9"/>
      <text x="120" y="151" font-size="11.5" font-weight="800" fill="#0369A1" text-anchor="end">Cpp</text>

      <!-- 2. Cm en el Centro de Flotación F (x=362: y=129 a y=208) -->
      <circle cx="362" cy="129" r="3.5" fill="#0F172A"/>
      <line x1="362" y1="131" x2="362" y2="206" stroke="#0F172A" stroke-width="1.6" marker-start="url(#arrU)" marker-end="url(#arrD)"/>
      <text x="354" y="172" font-size="11.5" font-weight="800" fill="#0F172A" text-anchor="end">Cm (F)</text>

      <!-- 3. Cpm en la Perpendicular Media Pm (x=410: y=133 a y=208) -->
      <line x1="410" y1="135" x2="410" y2="206" stroke="#0284C7" stroke-width="1.6" marker-start="url(#arrU)" marker-end="url(#arrD)"/>
      <text x="418" y="172" font-size="11.5" font-weight="800" fill="#0369A1">Cpm</text>

      <!-- 4. Francobordo en Pm (y=70 a y=133) -->
      <line x1="410" y1="72" x2="410" y2="131" stroke="#D97706" stroke-width="2" marker-start="url(#arrU)" marker-end="url(#arrD)"/>
      <text x="418" y="102" font-size="11" font-weight="700" fill="#B45309">Francobordo</text>

      <!-- 5. Cpr (en Ppr: y=156 a y=208) -->
      <line x1="690" y1="158" x2="690" y2="206" stroke="#0284C7" stroke-width="1.8" marker-start="url(#arrU)" marker-end="url(#arrD)"/>
      <text x="698" y="186" font-size="11.5" font-weight="800" fill="#0369A1">Cpr</text>

      <!-- 6. Asiento A = Cpp - Cpr (y=110 a y=156 en proa) -->
      <line x1="728" y1="112" x2="728" y2="154" stroke="#DC2626" stroke-width="1.8" marker-start="url(#arrU)" marker-end="url(#arrD)"/>
      <text x="736" y="137" font-size="12" font-weight="800" fill="#DC2626">A</text>

      <text x="410" y="276" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.9 Calados, asiento y francobordo</text>
    </svg></div>""", height=295)

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><b>Escalas de calados (<a href="#fig-1-10" class="fig-link">Fig. 1.10</a>):</b> Las escalas métricas llevan números pares en decímetros cuya altura es de <b>1 dm (10 cm)</b> (si el agua toca el pie del número 22, el calado es 2,20 m; si lo cubre hasta la mitad, 2,25 m; si lo rebasa por arriba, 2,30 m). Las escalas anglosajonas llevan números romanos en pies cuya altura es de <b>6 pulgadas (½ pie)</b> (1' = 12" = 30,48 cm; 1" = 2,54 cm).</p>
</div>
<div id="fig-1-10" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 265" width="100%" height="260" xmlns="http://w3.org">
      <rect width="820" height="265" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>

      <!-- Plancha 1: Escala Métrica sobre casco rojo patente (#8B1E24) -->
      <rect x="115" y="20" width="265" height="190" fill="#8B1E24" rx="8" stroke="#5C1116" stroke-width="1.5"/>
      <text x="247" y="40" font-size="10.5" font-weight="800" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.04em">ESCALA MÉTRICA (Número = 10 cm)</text>

      <!-- Números pares en blanco puro con altura proporcional a 10 cm -->
      <g fill="#FFFFFF" font-weight="800">
        <text x="155" y="76" font-size="20">26</text><rect x="195" y="61" width="58" height="15"/><text x="262" y="73" font-size="10.5" font-weight="600" fill="#FDE68A">2,60 – 2,70 m</text>
        <text x="155" y="112" font-size="20">24</text><rect x="195" y="97" width="58" height="15"/><text x="262" y="109" font-size="10.5" font-weight="600" fill="#FDE68A">2,40 – 2,50 m</text>
        <text x="155" y="148" font-size="20">22</text><rect x="195" y="133" width="58" height="15"/><text x="262" y="145" font-size="10.5" font-weight="700" fill="#BAE6FD">← 2,25 m (mitad)</text>
        <text x="155" y="184" font-size="20">20</text><rect x="195" y="169" width="58" height="15"/><text x="262" y="181" font-size="10.5" font-weight="600" fill="#FDE68A">2,00 – 2,10 m</text>
      </g>

      <!-- Plancha 2: Escala Anglosajona sobre casco rojo patente (#8B1E24) -->
      <rect x="435" y="20" width="275" height="190" fill="#8B1E24" rx="8" stroke="#5C1116" stroke-width="1.5"/>
      <text x="572" y="40" font-size="10.5" font-weight="800" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.04em">ESCALA INGLESA (Número = 6")</text>

      <g fill="#FFFFFF" font-weight="800">
        <text x="458" y="76" font-size="17">XXIII</text><rect x="518" y="62" width="56" height="14"/><text x="582" y="73" font-size="10.5" font-weight="600" fill="#FDE68A">23' 00" – 23' 06"</text>
        <text x="458" y="112" font-size="17">XXII</text><rect x="518" y="98" width="56" height="14"/><text x="582" y="109" font-size="10.5" font-weight="600" fill="#FDE68A">22' 00" – 22' 06"</text>
        <text x="458" y="148" font-size="17">XXI</text><rect x="518" y="134" width="56" height="14"/><text x="582" y="145" font-size="10.5" font-weight="700" fill="#BAE6FD">← 21' 03" (mitad)</text>
        <text x="458" y="184" font-size="17">XX</text><rect x="518" y="170" width="56" height="14"/><text x="582" y="181" font-size="10.5" font-weight="600" fill="#FDE68A">20' 00" – 20' 06"</text>
      </g>

      <!-- Agua salada azul super transparente con olitas finas y rizaditas -->
      <path d="M 95,141 Q 102,139 109,141 Q 116,143 123,141 Q 130,139 137,141 Q 144,143 151,141 Q 158,139 165,141 Q 172,143 179,141 Q 186,139 193,141 Q 200,143 207,141 Q 214,139 221,141 Q 228,143 235,141 Q 242,139 249,141 Q 256,143 263,141 Q 270,139 277,141 Q 284,143 291,141 Q 298,139 305,141 Q 312,143 319,141 Q 326,139 333,141 Q 340,143 347,141 Q 354,139 361,141 Q 368,143 375,141 Q 382,139 389,141 Q 396,143 403,141 Q 410,139 417,141 Q 424,143 431,141 Q 438,139 445,141 Q 452,143 459,141 Q 466,139 473,141 Q 480,143 487,141 Q 494,139 501,141 Q 508,143 515,141 Q 522,139 529,141 Q 536,143 543,141 Q 550,139 557,141 Q 564,143 571,141 Q 578,139 585,141 Q 592,143 599,141 Q 606,139 613,141 Q 620,143 627,141 Q 634,139 641,141 Q 648,143 655,141 Q 662,139 669,141 Q 676,143 683,141 Q 690,139 697,141 Q 704,143 711,141 Q 718,139 725,141 Q 732,143 739,141 L 725,216 L 95,216 Z" fill="#0284C7" fill-opacity="0.24"/>
      <path d="M 95,141 Q 102,139 109,141 Q 116,143 123,141 Q 130,139 137,141 Q 144,143 151,141 Q 158,139 165,141 Q 172,143 179,141 Q 186,139 193,141 Q 200,143 207,141 Q 214,139 221,141 Q 228,143 235,141 Q 242,139 249,141 Q 256,143 263,141 Q 270,139 277,141 Q 284,143 291,141 Q 298,139 305,141 Q 312,143 319,141 Q 326,139 333,141 Q 340,143 347,141 Q 354,139 361,141 Q 368,143 375,141 Q 382,139 389,141 Q 396,143 403,141 Q 410,139 417,141 Q 424,143 431,141 Q 438,139 445,141 Q 452,143 459,141 Q 466,139 473,141 Q 480,143 487,141 Q 494,139 501,141 Q 508,143 515,141 Q 522,139 529,141 Q 536,143 543,141 Q 550,139 557,141 Q 564,143 571,141 Q 578,139 585,141 Q 592,143 599,141 Q 606,139 613,141 Q 620,143 627,141 Q 634,139 641,141 Q 648,143 655,141 Q 662,139 669,141 Q 676,143 683,141 Q 690,139 697,141 Q 704,143 711,141 Q 718,139 725,141 Q 732,143 739,141" fill="none" stroke="#38BDF8" stroke-width="1.8"/>
      <path d="M 115,162 Q 122,161 129,162 Q 136,163 143,162 Q 150,161 157,162 Q 164,163 171,162 Q 178,161 185,162 Q 192,163 199,162 Q 206,161 213,162 Q 220,163 227,162 Q 234,161 241,162 Q 248,163 255,162 Q 262,161 269,162 Q 276,163 283,162 Q 290,161 297,162 Q 304,163 311,162 Q 318,161 325,162 Q 332,163 339,162 Q 346,161 353,162 Q 360,163 367,162 Q 374,161 381,162 Q 388,163 395,162 Q 402,161 409,162 Q 416,163 423,162 Q 430,161 437,162 Q 444,163 451,162 Q 458,161 465,162 Q 472,163 479,162 Q 486,161 493,162 Q 500,163 507,162 Q 514,161 521,162 Q 528,163 535,162 Q 542,161 549,162 Q 556,163 563,162 Q 570,161 577,162 Q 584,163 591,162 Q 598,161 605,162 Q 612,163 619,162 Q 626,161 633,162 Q 640,163 647,162 Q 654,161 661,162 Q 668,163 675,162 Q 682,161 689,162 Q 696,163 703,162" fill="none" stroke="#BAE6FD" stroke-width="1.1" stroke-opacity="0.75"/>

      <text x="410" y="248" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.10 Escalas de calados (métrica e inglesa)</text>
    </svg></div>""", height=270)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.10 &nbsp; Coeficientes de formas o de afinamiento</div>
<p class="upc-p">Para expresar numéricamente la finura o plenitud de formas de una carena se comparan sus volúmenes y áreas reales (tomados de trazado) con prismas y rectángulos circunscritos:</p>
<p class="upc-p"><b>1. Coeficiente de afinamiento cúbico o de bloque (K<sub>b</sub>, δ):</b> Relación entre el volumen de carena ∇ y el volumen del paralelepípedo circunscrito E · M · C (<a href="#fig-1-11" class="fig-link">Fig. 1.11</a>).</p>
</div>""", unsafe_allow_html=True)
    _eq(r"K_b = \delta = \frac{\nabla}{E \cdot M \cdot C}", "1.12")

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><b>2. Coeficiente de afinamiento superficial o de flotación (K<sub>s</sub>, α):</b> Relación entre la superficie de flotación S<sub>F</sub> y el área del rectángulo circunscrito E · M (<a href="#fig-1-12" class="fig-link">Fig. 1.12</a>).</p>
</div>""", unsafe_allow_html=True)
    _eq(r"K_s = \alpha = \frac{S_F}{E \cdot M}", "1.13")

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><b>3. Coeficiente de afinamiento de la cuaderna maestra (K<sub>m</sub>, β):</b> Relación entre el área sumergida de la cuaderna maestra S<sub>m</sub> y el rectángulo M · C (<a href="#fig-1-13" class="fig-link">Fig. 1.13</a>).</p>
</div>""", unsafe_allow_html=True)
    _eq(r"K_m = \beta = \frac{S_m}{M \cdot C}", "1.14")

    st.markdown("""<div class="upc-doc">
<p class="upc-p"><b>4. Coeficiente de afinamiento cilíndrico o prismático (K<sub>p</sub>, φ):</b> Relación entre el volumen de carena ∇ y el volumen del cilindro de base la cuaderna maestra sumergida y altura la eslora S<sub>m</sub> · E (<a href="#fig-1-14" class="fig-link">Fig. 1.14</a>), desglosable en cuerpo de popa y cuerpo de proa, además del <b>coeficiente prismático vertical (φ<sub>v</sub>)</b>:</p>
</div>""", unsafe_allow_html=True)
    _eq(r"K_p = \varphi = \frac{\nabla}{S_m \cdot E}", "1.15")
    _eq(r"\varphi = \frac{\delta}{\beta}", "1.16")
    _eq(r"\varphi_{\text{popa}} = \frac{\nabla_{\text{popa}}}{S_m \cdot \frac{1}{2}E}", "1.17")
    _eq(r"\varphi_{\text{proa}} = \frac{\nabla_{\text{proa}}}{S_m \cdot \frac{1}{2}E}", "1.18")
    _eq(r"\varphi_v = \frac{\nabla}{S_F \cdot C}", "1.19")
    st.markdown('<div id="fig-1-11" style="scroll-margin-top: 24px;"></div><div id="fig-1-12" style="scroll-margin-top: 24px;"></div><div id="fig-1-13" style="scroll-margin-top: 24px;"></div><div id="fig-1-14" style="scroll-margin-top: 24px;"></div>', unsafe_allow_html=True)
    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 350" width="100%" height="345" xmlns="http://w3.org">
      <rect width="820" height="350" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>
      <!-- Fig 1.11 Coeficiente de Bloque (arriba izquierda) -->
      <polygon points="65,48 295,28 355,58 125,78" fill="#0284C7" fill-opacity="0.08" stroke="#0284C7" stroke-dasharray="3,2"/>
      <polygon points="125,78 355,58 355,118 125,138" fill="#0284C7" fill-opacity="0.08" stroke="#0284C7" stroke-dasharray="3,2"/>
      <polygon points="65,48 125,78 125,138 65,108" fill="#0284C7" fill-opacity="0.08" stroke="#0284C7" stroke-dasharray="3,2"/>
      <path d="M 75,58 Q 215,42 348,58 Q 305,112 130,132 Q 88,112 75,58 Z" fill="#8B1E24" fill-opacity="0.36" stroke="#8B1E24" stroke-width="1.8"/>
      <text x="210" y="158" font-size="12" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.11 Coeficiente de bloque (δ)</text>

      <!-- Fig 1.12 Coeficiente Superficial (arriba derecha) -->
      <polygon points="465,62 695,42 755,72 525,92" fill="#0284C7" fill-opacity="0.08" stroke="#0284C7" stroke-dasharray="3,2"/>
      <path d="M 472,66 Q 610,46 748,72 Q 610,94 472,66 Z" fill="#38BDF8" fill-opacity="0.45" stroke="#0284C7" stroke-width="2"/>
      <text x="610" y="88" font-size="11" font-weight="800" fill="#0369A1" text-anchor="middle">SF</text>
      <text x="610" y="158" font-size="12" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.12 Coeficiente de flotación (α)</text>

      <!-- Fig 1.13 Coeficiente de Cuaderna Maestra (abajo izquierda) -->
      <rect x="125" y="192" width="170" height="96" fill="#10B981" fill-opacity="0.08" stroke="#059669" stroke-dasharray="4,3"/>
      <path d="M 125,192 L 295,192 L 295,260 Q 295,288 265,288 L 155,288 Q 125,288 125,260 Z" fill="#10B981" fill-opacity="0.38" stroke="#047857" stroke-width="2"/>
      <text x="210" y="246" font-size="12" font-weight="800" fill="#064E3B" text-anchor="middle">Sm</text>
      <text x="210" y="324" font-size="12" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.13 Coeficiente de maestra (β)</text>

      <!-- Fig 1.14 Coeficiente Prismático (abajo derecha) -->
      <path d="M 465,205 L 525,235 L 525,282 Q 525,296 510,296 L 478,296 Q 465,296 465,282 Z" fill="#F59E0B" fill-opacity="0.22" stroke="#D97706" stroke-width="1.5"/>
      <path d="M 685,185 L 745,215 L 745,262 Q 745,276 730,276 L 698,276 Q 685,276 685,262 Z" fill="#F59E0B" fill-opacity="0.22" stroke="#D97706" stroke-width="1.5"/>
      <line x1="465" y1="205" x2="685" y2="185" stroke="#D97706" stroke-dasharray="3,2"/>
      <line x1="525" y1="235" x2="745" y2="215" stroke="#D97706" stroke-dasharray="3,2"/>
      <line x1="510" y1="296" x2="730" y2="276" stroke="#D97706" stroke-dasharray="3,2"/>
      <path d="M 480,218 Q 610,198 738,215 Q 695,266 525,286 Q 492,265 480,218 Z" fill="#8B1E24" fill-opacity="0.34" stroke="#8B1E24" stroke-width="1.8"/>
      <text x="610" y="324" font-size="12" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.14 Coeficiente prismático (φ)</text>
    </svg></div>""", height=355)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.11 &nbsp; Plano de formas</div>
<p class="upc-p">Conjunto de tres planos sobre los que se proyectan las formas del casco: longitudinal (muestra el <b>arrufo</b> de cubierta, curvatura longitudinal más elevada en proa y popa), horizontal (líneas de agua) y transversal (secciones transversales o cuadernas, mostrando la <b>brusca</b> de cubierta y la <b>astilla muerta</b> del fondo, <a href="#fig-1-15" class="fig-link">Fig. 1.15</a>):</p>
</div>""", unsafe_allow_html=True)
    _eq(r"\tan \alpha = \frac{a}{M / 2}", "1.20")

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.12 &nbsp; Situación de un punto en el buque (Convenio oficial de signos)</div>
<p class="upc-p">Para situar cualquier punto del buque (como <i>G</i>, <i>C</i> o <i>F</i>) utilizamos tres coordenadas ortogonales (<a href="#fig-1-15" class="fig-link">Fig. 1.15</a>):<br>
• <b>Coordenada vertical (sobre la línea base / quilla):</b> Siempre <b>positiva (+)</b> (<i>KC, KG</i>).<br>
• <b>Coordenada transversal (respecto a la Línea Central ℄):</b> <b>Estribor (+)</b> y <b>Babor (–)</b> (<i>℄G</i>).<br>
• <b>Coordenada longitudinal (respecto a la Cuaderna Maestra ⊗):</b> <b>Popa (+)</b> y <b>Proa (–)</b> (<i>⊗F, ⊗C, ⊗G</i>). Cuando se toma origen en P<sub>pp</sub> (<i>P<sub>pp</sub>F, P<sub>pp</sub>C, P<sub>pp</sub>G</i>), las distancias hacia proa son positivas.</p>
</div>
<div id="fig-1-15" style="scroll-margin-top: 24px;"></div>""", unsafe_allow_html=True)

    components.html("""<div style="font-family:'Plus Jakarta Sans',sans-serif;margin:6px 0 18px 0;">
    <svg viewBox="0 0 820 265" width="100%" height="260" xmlns="http://w3.org">
      <rect width="820" height="265" fill="#F8FAFC" rx="12" stroke="#E2E8F0"/>
      <line x1="210" y1="24" x2="210" y2="215" stroke="#0F172A" stroke-width="1.5" stroke-dasharray="5,3"/><text x="210" y="18" font-size="13" font-weight="800" text-anchor="middle">℄</text>
      <path d="M 95,68 Q 210,48 325,68 L 325,168 L 210,192 L 95,168 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="1.8"/>
      <line x1="80" y1="68" x2="340" y2="68" stroke="#64748B" stroke-dasharray="3,2"/><text x="255" y="54" font-size="10" font-weight="700" fill="#0369A1">Brusca</text>
      <line x1="80" y1="192" x2="345" y2="192" stroke="#0F172A" stroke-width="1.5"/><text x="125" y="206" font-size="10.5" font-weight="700">Línea base</text>
      <line x1="325" y1="168" x2="325" y2="192" stroke="#DC2626" stroke-width="2"/><text x="333" y="184" font-size="11" font-weight="800" fill="#DC2626">a</text>
      <text x="275" y="187" font-size="11" font-weight="700" fill="#DC2626">α</text>
      <line x1="440" y1="115" x2="765" y2="115" stroke="#0F172A" stroke-width="1.6"/>
      <line x1="602" y1="30" x2="602" y2="205" stroke="#0F172A" stroke-width="1.6"/>
      <text x="602" y="24" font-size="12" font-weight="800" text-anchor="middle">⊗ / ℄ (+Z arriba)</text>
      <text x="445" y="108" font-size="11" font-weight="700" fill="#DC2626">Proa (–) / Br (–)</text>
      <text x="760" y="108" font-size="11" font-weight="700" fill="#059669" text-anchor="end">Popa (+) / Er (+)</text>
      <circle cx="668" cy="72" r="5" fill="#0284C7" stroke="#0F172A" stroke-width="1.5"/><text x="678" y="76" font-size="12" font-weight="800" fill="#0284C7">G</text>
      <line x1="602" y1="72" x2="668" y2="72" stroke="#059669" stroke-width="1.4" stroke-dasharray="4,2"/><text x="635" y="66" font-size="10.5" font-weight="700" fill="#047857" text-anchor="middle">+⊗G / +℄G</text>
      <line x1="668" y1="72" x2="668" y2="115" stroke="#0284C7" stroke-width="1.4" stroke-dasharray="4,2"/><text x="675" y="98" font-size="10.5" font-weight="700" fill="#0369A1">+KG</text>
      <text x="410" y="248" font-size="13" font-style="italic" font-weight="700" fill="#0F172A" text-anchor="middle" font-family="'STIX Two Text',Georgia,serif">Fig. 1.15 Astilla muerta, brusca y convenio de signos</text>
    </svg></div>""", height=270)

    st.markdown("""<div class="upc-doc">
<div class="upc-sec">1.13 &nbsp; Curvas hidrostáticas (CH)</div>
<p class="upc-p">Son gráficas o tablas numéricas calculadas por el astillero para el buque adrizado en su asiento de construcción en las que, entrando con el <b>calado medio (C<sub>m</sub>)</b>, se leen directamente el desplazamiento (Δ), volumen de carena (∇), coordenadas del centro de carena (KC, ⊗C), superficie de flotación (S<sub>F</sub>), centro de flotación (⊗F), toneladas por centímetro (T<sub>c</sub>), momento unitario (M<sub>u</sub>), radios y alturas metacéntricas (KM<sub>T</sub>, KM<sub>L</sub>) y los coeficientes de afinamiento (tal como figuran en el <b>Apéndice I</b> para los buques <i>Sirius</i> y <i>Echo</i>).</p>
</div>""", unsafe_allow_html=True)
