/* Qué es cada curva y cuándo se suma o se resta. Lo usan el simulador y la lámina grande de la app */
const NOTAS={
D:['Desplazamiento','Lo que pesa el buque a ese calado. La lámina lo da en agua salada.','D = V · 1,025'],
V:['Volumen de carena','Volumen de la parte sumergida. Vale también como desplazamiento en agua dulce.','D = V · densidad'],
Tc:['Toneladas por centímetro','Toneladas que hacen variar el calado medio 1 cm.','Tc = SF · 1,025 / 100'],
SF:['Superficie de flotación','Superficie del buque cortado a ras de agua.','Ks = SF / (E · M)'],
Mu:['Momento de asiento unitario','Momento que hace variar el asiento 1 cm.','Alteración = momento / Mu'],
KC:['Altura del centro de carena','Altura de C, centro del volumen sumergido, sobre la quilla. Siempre se suma.','KM = KC + CM'],
KM:['Altura del metacentro transversal','Altura de M sobre la quilla. Con ella y KG se sabe si el buque es estable.','GM = KM − KG'],
KML:['Altura del metacentro longitudinal','Altura del metacentro longitudinal sobre la quilla.','GM longitudinal = KML − KG'],
CML:['Radio metacéntrico longitudinal','Distancia desde C hasta el metacentro longitudinal.','KML = KC + CML'],
XC:['Centro de carena desde la maestra','Distancia de C a la cuaderna maestra. Con ⊗G dice hacia dónde se asienta el buque.','Asiento = D · (⊗G − ⊗C) / (100 · Mu)'],
XF:['Centro de flotación desde la maestra','Distancia de F, el punto sobre el que gira el asiento, a la cuaderna maestra.','Corrección del calado = asiento · ⊗F / E'],
Sm:['Superficie sumergida de la maestra','Superficie de la cuaderna maestra que queda bajo el agua.','Km = Sm / (M · C)'],
Kb:['Coeficiente de bloque','Parte de la caja eslora × manga × calado que llena la carena.','Kb = V / (E · M · C)'],
Kp:['Coeficiente prismático','Parte que llena la carena de un prisma con la sección de la maestra y toda la eslora.','Kp = V / (Sm · E)'],
Ks:['Coeficiente de la flotación','Parte del rectángulo eslora × manga que llena la flotación.','Ks = SF / (E · M)'],
Km:['Coeficiente de la maestra','Parte del rectángulo manga × calado que llena la maestra.','Km = Sm / (M · C)'],
Corr:['Corrección del desplazamiento por asiento','La curva se lee en centímetros de lámina, desde el borde izquierdo. Cada centímetro vale 0,05 t por cada centímetro de asiento.','Corrección = asiento en cm · Tc · ⊗F / E']};
/* [signo, cuándo, si es el caso a ese calado]. xc y xf en metros, + a popa */
function signosCurva(k,xc,xf){
  if(k=='Tc')return[['+','al cargar'],['−','al descargar']];
  if(k=='Mu')return[['+','peso hacia popa'],['−','peso hacia proa']];
  if(k=='KM')return[['+','G por debajo de M: estable'],['−','G por encima de M: inestable']];
  if(k=='XC')return[['+','C a popa',xc>0],['−','C a proa',xc<0]];
  if(k=='XF')return[['+','F a popa',xf>0],['−','F a proa',xf<0]];
  if(k=='Corr'){const p=xf>=0;return[['+','sumar: asiento a '+(p?'popa':'proa')],['−','restar: asiento a '+(p?'proa':'popa')]]}
  return[]}
function avisoCurva(k,xc,xf){
  if(k=='XF')return'Si F y el asiento van hacia el mismo lado, la corrección del calado se suma. Si van a lados contrarios, se resta.';
  if(k=='Corr')return Math.abs(xf)<.02?'A este calado F cae en la maestra: no hay nada que corregir.':'El signo sale de F, que a este calado está a '+(xf>0?'popa':'proa')+' de la maestra. En la otra rama de la curva los signos se invierten.';
  return''}
function etiquetaCurva(k,simbolo,valor,color,xc,xf){const[n,q,f]=NOTAS[k],s=signosCurva(k,xc,xf),a=avisoCurva(k,xc,xf);
  return`<button type="button" class="et-x" aria-label="Cerrar la explicación">×</button><b class="et-t" style="color:${color}">${simbolo} ${valor}</b><b>${n}</b><p>${q}</p>${s.length?`<div class="et-s">${s.map(([g,t,on])=>`<span class="${g=='+'?'mas':'menos'}${on===false?' no-toca':''}"><i>${g}</i>${t}</span>`).join('')}</div>`:''}${a?`<p>${a}</p>`:''}<p class="et-f">${f}</p>`}
