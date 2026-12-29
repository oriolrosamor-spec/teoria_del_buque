/* Informe en PDF, con el mismo diseño que el de la suite (core/informe_pdf.py). Sin librerías: Helvetica, líneas y una foto del perfil */
const PDF={
  t:s=>String(s).replace(/−/g,'-').replace(/ ≥ /g,', mín. ').replace(/⊗/g,'maestra').replace(/℄/g,'crujía').replace(/[^\x20-\xff]/g,''),
  lienzo:document.createElement('canvas').getContext('2d'),
  hoja(){const o=[],n=v=>(+v).toFixed(2),k=72/25.4,Y=y=>n((297-y)*k),X=x=>n(x*k),col=h=>[1,3,5].map(i=>n(parseInt(h.slice(i,i+2),16)/255)).join(' ');
    return{o,ancho(s,t,b){const l=PDF.lienzo;l.font=`${b?'bold ':''}100px Helvetica,Arial,sans-serif`;return l.measureText(PDF.t(s)).width*t/100/k},
      texto(x,y,s,t=9,c='#0F172A',b=0,lado=0){const w=lado?this.ancho(s,t,b):0;o.push(`BT /F${b?2:1} ${t} Tf ${col(c)} rg ${X(x-w*lado)} ${Y(y)} Td (${PDF.t(s).replace(/([\\()])/g,'\\$1')}) Tj ET`)},
      linea(p,c,g=.15,tr=''){o.push(`${col(c)} RG ${X(g)} w [${tr}] 0 d ${p.map((q,i)=>X(q[0])+' '+Y(q[1])+(i?' l':' m')).join(' ')} S`)},
      relleno(p,c,gs){o.push(`q ${gs?'/A gs ':''}${col(c)} rg ${p.map((q,i)=>X(q[0])+' '+Y(q[1])+(i?' l':' m')).join(' ')} f Q`)},
      foto(x,y,w,h){o.push(`q ${X(w)} 0 0 ${X(h)} ${X(x)} ${Y(y+h)} cm /I Do Q`)}}},
  monta(hojas,foto){ // foto: {w,h,bytes en latin1 (JPEG)}
    const ob=['<</Type/Catalog/Pages 2 0 R/Lang(es)>>','','<</Type/Font/Subtype/Type1/BaseFont/Helvetica/Encoding/WinAnsiEncoding>>','<</Type/Font/Subtype/Type1/BaseFont/Helvetica-Bold/Encoding/WinAnsiEncoding>>','<</Type/ExtGState/ca .26>>',
      `<</Type/XObject/Subtype/Image/Width ${foto.w}/Height ${foto.h}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${foto.d.length}>>\nstream\n${foto.d}\nendstream`],ids=[];
    for(const h of hojas){const s=h.o.join('\n');ob.push(`<</Length ${s.length}>>\nstream\n${s}\nendstream`);ob.push(`<</Type/Page/Parent 2 0 R/MediaBox[0 0 595.28 841.89]/Contents ${ob.length} 0 R/Resources<</Font<</F1 3 0 R/F2 4 0 R>>/ExtGState<</A 5 0 R>>/XObject<</I 6 0 R>>>>>>`);ids.push(ob.length)}
    ob[1]=`<</Type/Pages/Count ${ids.length}/Kids[${ids.map(i=>i+' 0 R').join(' ')}]>>`;
    let s='%PDF-1.4\n%\xe2\xe3\xcf\xd3\n';const pos=ob.map((q,i)=>{const p=s.length;s+=`${i+1} 0 obj\n${q}\nendobj\n`;return p}),x=s.length;
    s+=`xref\n0 ${ob.length+1}\n0000000000 65535 f \n${pos.map(p=>String(p).padStart(10,'0')+' 00000 n \n').join('')}trailer\n<</Size ${ob.length+1}/Root 1 0 R>>\nstartxref\n${x}\n%%EOF`;
    return Uint8Array.from(s,q=>q.charCodeAt(0))}};
async function fotoPerfil(P,y1){const i=new Image();i.src=P.f;await i.decode();const k=i.naturalWidth/1400,e=document.createElement('canvas');e.width=i.naturalWidth;e.height=Math.round((y1-P.y0)*k);const g=e.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,e.width,e.height);
  g.drawImage(i,0,P.y0*i.naturalHeight/P.h,i.naturalWidth,(y1-P.y0)*i.naturalHeight/P.h,0,0,e.width,e.height);return{w:e.width,h:e.height,d:atob(e.toDataURL('image/jpeg',.85).split(',')[1])}}
async function informePDF(c,S,COL,escora){
  const B=c.B,P=B.perfil,M=15,W=180,G='#475569',L='#CBD5E1',AZ='#0086C3',R='#B91C1C',V='#15803D',a=PDF.hoja(),k=W/1400,Y0=35,y1=P.q+4,fin=Y0+(P.q+26-P.y0)*k,sc=(P.pr-P.pp)/B.E;
  const foto=await fotoPerfil(P,y1),fecha=new Date().toLocaleString('es-ES',{dateStyle:'short',timeStyle:'short'});
  const apartado=(h,x,y,t,w)=>{h.texto(x,y+4,t,11,'#0F172A',1);h.linea([[x,y+6.2],[x+w,y+6.2]],AZ,.5);return y+12.5};
  const lista=(x,y,f,w)=>{for(const[t,v,q]of f){a.texto(x+1,y,t,9,G);a.texto(x+w-1,y,v,9,q||'#0F172A',1,1);a.linea([[x,y+2],[x+w,y+2]],L);y+=6}return y};
  a.texto(105,18,'INFORME DE FLOTABILIDAD Y ESTABILIDAD',16,'#0F172A',1,.5);a.texto(105,25,'BUQUE '+B.n.toUpperCase(),12,AZ,1,.5);
  a.texto(105,30.5,`Condición según ${S.src=='carga'?'la carga':'los calados leídos'}. Agua de ${n3(S.dens)} t/m³. ${fecha}`,9,G,0,.5);
  // El buque a flote
  a.foto(M,Y0,W,(y1-P.y0)*k);const ag=x=>Math.min(fin,Math.max(Y0,Y0+(P.q-(c.Cpp+(c.Cpr-c.Cpp)*(x-P.pp)/(P.pr-P.pp))*sc-P.y0)*k));
  a.relleno([[M,ag(0)],[M+W,ag(1400)],[M+W,fin],[M,fin]],AZ,1);a.linea([[M,ag(0)],[M+W,ag(1400)]],COL.agua,.4);
  a.texto(M,fin+5,`Popa ${n3(c.Cpp)} m`,10,COL.agua,1);a.texto(105,fin+5,`Medio ${n3(c.Cm)} m`,10,COL.agua,1,.5);a.texto(M+W,fin+5,`Proa ${n3(c.Cpr)} m`,10,COL.agua,1,1);
  let y=fin+9;for(const q of c.av){let l='';for(const p of q.split(' ')){if(a.ancho(l+' '+p,9,1)>W){a.texto(M,y+3,l,9,R,1);y+=4.5;l=p}else l=l?l+' '+p:p}a.texto(M,y+3,l,9,R,1);y+=6}
  const w=86,x2=M+94,h=c.h;
  const ya=lista(M,apartado(a,M,y,'Flotación',w),[['Desplazamiento',n1(c.D)+' t',COL.carena],['Peso muerto',n1(c.PM)+' t'],['Asiento',sg(c.A,3)+' m',COL.agua],['Toneladas por centímetro, Tc',n2(h.Tc)+' t/cm'],['Momento unitario, Mu',n2(h.Mu)+' t·m/cm'],['G desde la maestra (+ a popa)',sg(c.XG,3)+' m'],['Eslora entre perpendiculares',n2(B.E)+' m'],['Manga y puntal',`${n2(B.M)} m y ${n2(B.P)} m`],['Calado de verano',n2(B.Cv)+' m']],w);
  const yb=lista(x2,apartado(a,x2,y,'Estabilidad',w),[['KC',n3(h.KC)+' m'],['KM',n3(h.KM)+' m'],['KG de los pesos',n3(c.KG)+' m'],['Corrección por superficies libres',n3(c.GGv)+' m'],['GM corregido',n3(c.GM)+' m',c.GM>0?'':R],['G desde crujía (+ a estribor)',sg(c.YG,3)+' m'],['Escora',escora()],['GZ máximo',`${n3(c.gmax)} m a ${n1(c.tmax)}°`],['Ángulo de inundación',n1(c.tf)+'°']],w);
  y=Math.max(ya,yb)+1;
  // Curva GZ
  const T=c.kn.max,gy=apartado(a,M,y,'Curva de brazos adrizantes, GZ (m)',w)-3,gx=M+9,gw=w-10,gh=46,g=[];let mn=0;for(let t=0;t<=T;t++){const v=c.gz(t);mn=Math.min(mn,v);g.push([t,v])}
  const su=Math.max(.25,c.gmax*1.1),lo=Math.max(mn,-Math.max(c.gmax,.5))*1.1,ex=t=>gx+gw*t/T,ey=v=>gy+gh*(su-Math.max(lo,v))/(su-lo),st=[.05,.1,.2,.25,.5,1].find(s=>(su-lo)/s<=7)||2;
  for(let i=Math.ceil(lo/st);i*st<su;i++){a.linea([[gx,ey(i*st)],[gx+gw,ey(i*st)]],i?L:'#0F172A');a.texto(gx-1.5,ey(i*st)+1,n2(i*st),7,G,0,1)}
  for(let t=0;t<=T;t+=10)a.texto(ex(t),gy+gh+4,t+'°',7,G,0,.5);
  if(c.tf<=T){a.linea([[ex(c.tf),gy],[ex(c.tf),gy+gh]],COL.agua,.15,'3 3');a.texto(ex(c.tf)+1,gy+2,'inundación',7,COL.agua)}
  let tr=[];const saca=()=>{if(tr.length>1)a.linea(tr,AZ,.6);tr=[]};g.forEach((q,i)=>{if(q[1]>lo||g[i-1]?.[1]>lo||g[i+1]?.[1]>lo)tr.push([ex(q[0]),ey(q[1])]);else saca()});saca(); // lo que se sale por abajo no se dibuja
  // Criterios
  const q=criterios(c),fi=e=>e.map(i=>[i.t.replace(' (mejor, más de 30°)',''),i.v,i.ok?V:R]);let yc=lista(x2,apartado(a,x2,y,'Criterio de la IMO',w),fi(q.imo),w);const ok=q.imo.every(i=>i.ok);a.texto(x2+1,yc+.5,ok?'CUMPLE todos los puntos':'NO CUMPLE: los puntos en rojo',10,ok?V:R,1);
  // Pesos
  const b=PDF.hoja(),X=[M+1,M+74,M+92,M+112,M+135,M+156,M+W-1];let z=apartado(b,M,14,'Pesos a bordo',W)-1;
  const fila=(v,n=0,f)=>{if(f)b.relleno([[M,z-4],[M+W,z-4],[M+W,z+2],[M,z+2]],f);v.forEach((t,i)=>t!==''&&b.texto(X[i],z,t,8.5,'#0F172A',n,i?1:0));b.linea([[M,z+2],[M+W,z+2]],L);z+=6};
  fila(['Compartimento','Peso, t','Llenado','KG, m','Maestra, m','Crujía, m','Sup. libre, t·m'],1,'#E2E8F0');fila(['Buque en rosca',n2(B.rosca[0]),'',n3(B.rosca[1]),sg(B.rosca[2],3),'0,000','']);
  B.t.forEach((t,i)=>{const p=S.p[c.b][i];if(!(p>0))return;const u=tanque(c.b,i,p);fila([t[0],n2(p),n0(100*p/t[3])+' %',n3(u.KG),sg(u.XG,3),sg(u.YG,3),u.SL>0?n2(u.SL):''])});
  const e=S.x[c.b];if(+e.p)fila(['Peso añadido',n2(+e.p),'',n3(+e.kg||0),sg(+e.xg||0,3),sg(+e.yg||0,3),'']);
  fila(['Total',n2(c.w.D),'',n3(c.w.KG),sg(c.w.XG,3),sg(c.w.YG,3),n2(c.w.SL)],1,'#F1F5F9');z+=1;
  const nota=['Distancias a la cuaderna maestra, positivas a popa. Distancias a crujía, positivas a estribor.'];if(S.src!='carga')nota.push('El desplazamiento y los calados del informe salen de los calados leídos, no de esta suma de pesos.');
  if(c.b=='sirius')nota.push('Los tanques 2, 6, 10 y 11 a medio llenar van según las curvas de sonda del libro (pp. 289 y 290).','Los tanques 0, 6 a 11 y los laterales del 5 están exceptuados de la corrección por superficies libres (p. 287).');nota.forEach(t=>{b.texto(M+1,z+1,t,8,G);z+=4});
  [a,b].forEach((h,i)=>{h.texto(105,285,'Según Joan Olivella Puig, Teoría del buque. Flotabilidad y estabilidad, Edicions UPC. Herramienta para estudiar: no sirve para decidir a bordo.',7.5,G,0,.5);h.texto(105,288.6,`Página ${i+1} de 2`,7.5,G,0,.5)});
  const u=URL.createObjectURL(new Blob([PDF.monta([a,b],foto)],{type:'application/pdf'})),d=document.createElement('a');d.href=u;d.download=`Informe_Buque_${B.n}.pdf`;document.body.append(d);d.click();d.remove();setTimeout(()=>URL.revokeObjectURL(u),6e4)}
