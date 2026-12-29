{
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
var num=window.num=s=>{s=String(s).trim().replace('−','-').replace(/\s/g,'');if(s.includes(','))s=s.replace(/\./g,'').replace(',','.');return s===''?NaN:+s};
const ver=v=>String(+(+v).toFixed(4)).replace('.',','); // número para una casilla
const SEC=[['carga','Carga'],['calados','Calados'],['estabilidad','Estabilidad'],['tablas','Tablas'],['planos','Planos'],['rio','Río y mar'],['formulario','Formulario'],['informe','Informe'],['cambios','Datos y colores']];
const SOLO=window.SOLO;if(SOLO)document.body.classList.add('solo');
const PRE={rosca:['En rosca',()=>0],lastre:['En lastre',t=>t[1]=='C'?0:1],verano:['Plena carga, verano',t=>t[1]=='L'?0:1],llegada:['Llegada, consumos al 10 %',t=>t[1]=='L'?0:t[1]=='C'?1:t[1]=='V'&&t[0].startsWith('Trip')?1:.1]};
const lleno=(b,k)=>BUQUES[b].t.map(t=>+(t[3]*PRE[k][1](t)).toFixed(3));
const NUEVO=()=>({b:'echo',src:'carga',dens:1.025,p:{echo:lleno('echo','verano'),sirius:lleno('sirius','verano')},x:{echo:{},sirius:{}},c:{echo:{pp:6,pr:5.5},sirius:{pp:4.2,pr:3.9}},te:20,tc:null,paso:.1,off:['Sm','SF','KML'],cv:['D'],cn:'D',bk:'D',bv:null,cap:'',cu:10,la:7,r:{},f:{},ft:'1',fb:'',sel:null,z:{}});
let S=NUEVO(),antes=[],c;
const guarda=()=>{if(!SOLO)try{localStorage.setItem('simulador-calados',JSON.stringify(S))}catch{}};
const kv=(f)=>`<table class="kv"><tbody>${f.map(([t,v,k,g])=>`<tr${g?' class="g"':''}><td>${t}</td><td><b style="color:${k||'inherit'}">${v}</b></td></tr>`).join('')}</tbody></table>`;
const pone=(i,h)=>{const e=$(i);if(e._h!==h){e.innerHTML=h;e._h=h}};
const segm=(i,ops,v)=>pone(i,ops.map(([k,t])=>`<button data-k="${k}" aria-pressed="${k==v}">${t}</button>`).join(''));
const toca=(i,f)=>$(i).addEventListener('click',e=>{const q=e.target.closest('[data-k]');if(q&&$(i).contains(q))f(q.dataset.k)});
const ptos=p=>p.length==4?`${p[0]},${p[1]} ${p[2]},${p[1]} ${p[2]},${p[3]} ${p[0]},${p[3]}`:p.reduce((s,v,i)=>s+(i%2?','+v:' '+v),'');
const F1=v=>v.toFixed(1);

/* ---- casillas de texto que conservan lo escrito ---- */
const casillas=(id,L)=>{const e=$(id),k=L.map(l=>l[0]+l[1]).join('|');if(e._k!==k){e._k=k;e.innerHTML=L.map(([i,t,u])=>`<label>${t}${u?', '+u:''}<input id="${i}" inputmode="${u===null?'text':'decimal'}" autocomplete="off"></label>`).join('')}
  L.forEach(([i,,,v])=>{const q=$(i);if(document.activeElement!==q)q.value=typeof v=='number'?ver(+v.toFixed(3)):v??''})};
const alEscribir={}; // id de casilla → función(valor)
document.addEventListener('input',e=>{const q=e.target,f=alEscribir[q.id];if(!f)return;if(q.type=='range')return f(+q.value),pinta();const v=num(q.value),m=q.value.trim()!==''&&!isFinite(v);q.classList.toggle('mal',m);if(!m){f(v);pinta()}});

/* ---- el buque a flote ---- */
function mar(){
  const B=c.B,P=B.perfil,w=$('mar').clientWidth||1400,k=1440/Math.min(w,1400),fs=Math.min(40,13.5*k),pie=fs*3.1,y0=P.y0,H=P.y1-y0+pie,sc=(P.pr-P.pp)/B.E,xm=(P.pp+P.pr)/2,Y=z=>P.q-z*sc;
  const yb=x=>Y(c.Cpp+(c.Cpr-c.Cpp)*(x-P.pp)/(P.pr-P.pp)),L=[],R=[];
  const T={};B.t.forEach((t,i)=>{if(t[8])(T[t[8].join()]??=[]).push(i)});let n=0;
  for(const q in T){const ii=T[q],p=B.t[ii[0]][8],ys=p.length==4?[p[1],p[3]]:p.filter((_,i)=>i%2),a=Math.min(...ys),z=Math.max(...ys),M=ii.reduce((s,i)=>s+B.t[i][3],0),niv={};ii.forEach(i=>{const q=colT(B.t[i]);niv[q]=(niv[q]||0)+S.p[c.b][i]/M});
    let y=z;L.push(`<clipPath id="k${n}"><polygon points="${ptos(p)}"/></clipPath><polygon points="${ptos(p)}" fill="#fff"/>`);for(const q in niv){const h=(z-a)*niv[q];y-=h;if(h>0)L.push(`<rect x="0" y="${F1(y)}" width="1400" height="${F1(h)}" fill="${q}" opacity=".62" clip-path="url(#k${n})"/>`)}n++;
    R.push(`<polygon class="t" data-k="${ii}" points="${ptos(p)}"${S.sel&&ii.includes(S.sel[0])?` style="stroke:#0F172A;stroke-width:${2*k}"`:''}><title>${esc(ii.map(i=>`${B.t[i][0]}: ${n1(S.p[c.b][i])} de ${n1(B.t[i][3])} t`).join('\n'))}</title></polygon>`)}
  const pt=(x,z,s,col,arr=0)=>{const X=xm-x*sc,y=Y(z);return`<circle cx="${F1(X)}" cy="${F1(y)}" r="${F1(4.5*k)}" fill="${col}" stroke="#fff" stroke-width="${F1(1.5*k)}"/><text x="${F1(X+(arr<0?-7:7)*k)}" y="${F1(y+5*k)}" fill="${col}" text-anchor="${arr<0?'end':'start'}" style="paint-order:stroke;stroke:#fff;stroke-width:${3*k}px;font-size:${F1(fs*1.1)}px">${s}</text>`};
  const by=y0+H-fs*.65,m=(x,a,t)=>`<text x="${x}" y="${F1(by)}" text-anchor="${a}" fill="#fff" font-size="${F1(fs*1.25)}">${t}</text>`,yv=Y(B.Cv);
  const v=$('v-mar');v.setAttribute('viewBox',`-20 ${y0} 1440 ${F1(H)}`);v.style.fontSize=F1(fs)+'px';
  v.innerHTML=`<polygon class="agua" points="-3000,${F1(yb(-3000))} 4400,${F1(yb(4400))} 4400,${y0+H+5} -3000,${y0+H+5}" fill="#7CC5EA" opacity=".5"/>${L.join('')}
  <image href="${P.f}" x="0" y="0" width="1400" height="${P.h}" style="clip-path:inset(0 0 ${P.h-P.y1}px 0);mix-blend-mode:multiply"/>
  <rect x="-3000" y="${F1(y0+H-pie*.62)}" width="7400" height="${F1(pie)}" fill="#0369A1"/>
  <line x1="-3000" y1="${F1(yb(-3000))}" x2="4400" y2="${F1(yb(4400))}" stroke="#0369A1" stroke-width="${F1(1.8*k)}"/>
  <path d="M${P.pp} ${F1(yv)}H${P.pr}" stroke="#B91C1C" stroke-width="${F1(1.2*k)}" stroke-dasharray="${8*k} ${5*k}"/>
  ${w>600?pt(c.h.XF,c.Cm,'F',COL.agua,-1):''}${pt(c.h.XC,c.h.KC,'C',COL.carena)}${pt(c.XG,c.KG,'G',COL.g)}
  ${m(0,'start','Popa '+n2(c.Cpp)+' m')}${m(700,'middle','Medio '+n2(c.Cm)+(w>500?' m':''))}${m(1400,'end','Proa '+n2(c.Cpr)+' m')}${R.join('')}`}
function planta(){const B=c.B,P=B.planta,a=[],r=[];B.t.forEach((t,i)=>{if(!t[9])return;const f=S.p[c.b][i]/t[3];if(f>0)a.push(`<polygon points="${ptos(t[9])}" fill="${colT(t)}" opacity="${(.2+.45*f).toFixed(2)}"/>`);
    r.push(`<polygon class="t" data-k="${i}" points="${ptos(t[9])}"><title>${esc(t[0])}: ${n1(S.p[c.b][i])} t</title></polygon>`)});
  $('v-planta').setAttribute('viewBox',`0 0 1400 ${P.h}`);pone('v-planta',`<image href="${P.f}" width="1400" height="${P.h}"/>${a.join('')}${r.join('')}`)}

/* ---- carga ---- */
function lista(){const B=c.B,e=$('lista');$('exc').hidden=$('exc2').hidden=c.b!='sirius';
  if(e._b!==c.b){e._b=c.b;let g='';e.innerHTML=B.t.map((t,i)=>{let h='';if(t[1]!=g){g=t[1];h=`<div class="gr"><span style="color:${GRUPOS[g][1]}">${GRUPOS[g][0]}</span><span id="g-${g}"></span></div>`}
    return h+`<div class="tq" id="q${i}"><span>${t[0]}<small>KG ${n2(t[4])} · ⊗G ${sg(t[5],2)}${t[6]?' · ℄G '+sg(t[6],2):''}${sonda(c.b,i)?`, lleno. <a href="#planos" data-so="${i}">Ver la sonda</a>`:''}</small></span><input type="range" id="t${i}" min="0" max="100" step="1" aria-label="Llenado de ${t[0]}" style="accent-color:${colT(t)}"><input id="n${i}" inputmode="decimal" autocomplete="off" aria-label="Toneladas en ${t[0]}"></div>`}).join('');
    B.t.forEach((t,i)=>{alEscribir['t'+i]=v=>{antesDe('t'+i);S.src='carga';S.p[S.b][i]=+(BUQUES[S.b].t[i][3]*v/100).toFixed(3)};alEscribir['n'+i]=v=>{antesDe('n'+i);S.src='carga';S.p[S.b][i]=Math.min(BUQUES[S.b].t[i][3],Math.max(0,v||0))}})}
  const s={};B.t.forEach((t,i)=>{const p=S.p[c.b][i];s[t[1]]=(s[t[1]]||0)+p;const a=$('t'+i),n=$('n'+i);if(document.activeElement!==a)a.value=p/t[3]*100;if(document.activeElement!==n)n.value=ver(+p.toFixed(2));$('q'+i).classList.toggle('on',!!S.sel?.includes(i))});
  for(const g in s)$('g-'+g).textContent=n1(s[g])+' t';
  const q=$('sel');q.hidden=!S.sel;if(S.sel){const k=S.sel.join();if(q._k!==c.b+k){q._k=c.b+k;q.innerHTML=S.sel.map(i=>`<label>${B.t[i][0]} <output id="so${i}"></output><input type="range" id="s${i}" min="0" max="100"></label>`).join('');S.sel.forEach(i=>alEscribir['s'+i]=alEscribir['t'+i])}
    S.sel.forEach(i=>{const p=S.p[c.b][i];if(document.activeElement!==$('s'+i))$('s'+i).value=p/B.t[i][3]*100;$('so'+i).textContent=`${n1(p)} de ${n1(B.t[i][3])} t`})}
  segm('pre',[...Object.entries(PRE).map(([k,v])=>[k,v[0]]),['x','Deshacer']],Object.keys(PRE).find(k=>lleno(c.b,k).every((v,i)=>Math.abs(v-S.p[c.b][i])<.01)));$('pre').lastChild.disabled=!antes.length;$('pre').lastChild.style.opacity=antes.length?1:.45;
  const x=S.x[c.b];casillas('extra',[['xp','Peso (− si se quita)','t',x.p??''],['xkg','KG','m',x.kg??''],['xxg','⊗G (+ popa)','m',x.xg??''],['xyg','℄G (+ estribor)','m',x.yg??'']]);
  pone('r-carga',kv([['Peso total',n1(c.w.D)+' t',COL.carena],['Peso muerto a bordo',n1(c.w.D-B.rosca[0])+' t'],['Hasta el desplazamiento de verano',n1(B.Dv-c.w.D)+' t'],['KG',n3(c.w.KG)+' m',COL.g],['⊗G',sg(c.w.XG,3)+' m',COL.g],['℄G',sg(c.w.YG,3)+' m',COL.g],
   ...(S.src=='carga'?[['Calado de popa',n3(c.Cpp)+' m',COL.agua,1],['Calado de proa',n3(c.Cpr)+' m',COL.agua,1],['Asiento',sg(c.A,3)+' m '+(Math.abs(c.A)<.0005?'':c.A>0?'(apopado)':'(aproado)'),COL.agua],['Superficies libres',n1(c.SL)+' t·m, suben G '+n3(c.GGv)+' m',COL.g],['GM corregido',n3(c.GM)+' m',COL.m,1],['Escora',escora(),COL.gz,1]]:[['Los calados del dibujo salen ahora de lo que leíste, no de esta carga','']])]))}
let ultimo='';const antesDe=k=>{if(ultimo!==k){antes.push(JSON.stringify([S.b,S.p[S.b]]));if(antes.length>30)antes.shift();ultimo=k}};
const escora=()=>c.te==null?'zozobra':c.te<.05?'adrizado':n1(c.te)+'° '+(Math.abs(c.YG)<5e-5?'a cualquier banda':'a '+c.lado);
const elige=k=>{const v=k.split(',').map(Number);S.sel=S.sel?.join()==v.join()?null:v;if(S.sel&&sec()!='carga')irA('carga');pinta();if(S.sel){const r=$('sel').getBoundingClientRect();if(r.bottom>innerHeight)$('sel').scrollIntoView({block:'center'})}};

/* ---- calados ---- */
function calados(){const q=S.c[c.b],B=c.B;casillas('e-cal',[['cpp','Calado de popa','m',S.src=='calados'?q.pp:c.Cpp],['cpr','Calado de proa','m',S.src=='calados'?q.pr:c.Cpr],['cmd','Calado en el medio, si lo has leído','m',q.md??'']]);
  const f=q.md?q.md-c.Cpm:null,dif=c.D-c.w.D;
  pone('r-cal',kv([['Asiento',sg(c.A,3)+' m',COL.agua],['Calado medio',n3(c.Cm)+' m',COL.agua,1],['Desplazamiento',n1(c.D)+' t',COL.carena,1],['Peso muerto',n1(c.PM)+' t'],['⊗G que explica este asiento',sg(c.XG,3)+' m',COL.g],...(f!=null?[[f>0?'Arrufo':'Quebranto',n1(Math.abs(f)*100)+' cm',COL.agua]]:[]),...(S.src=='calados'?[['Según la pestaña Carga habría',n1(c.w.D)+' t'],['Diferencia',sg(dif,1)+' t']]:[])]));
  const h=c.h,E=B.E,d=c.dens,p=(t,x)=>`<p><b>${t}</b></p><p class="fx">${x}</p>`,a=(s,k)=>`<span style="color:${k}">${s}</span>`;
  const A=a(sg(c.A,3),COL.agua),xf=a(sg(h.XF,3),COL.agua);
  pone('pasos',S.src=='calados'?p('Asiento y calado en el medio',`A = ${n2(c.Cpp)} − ${n2(c.Cpr)} = ${A} m\nCpm = (${n2(c.Cpp)} + ${n2(c.Cpr)}) / 2 = ${n3(c.Cpm)} m`)+p('Corrección por asiento, con ⊗F de las tablas',`CA = A · ⊗F / E = ${A} · ${xf} / ${n2(E)} = ${sg(c.CA,4)} m`)+p('Calado medio',`Cm = ${n3(c.Cpm)} ${c.CA<0?'−':'+'} ${nd(Math.abs(c.CA),4)} = ${a(n3(c.Cm),COL.agua)} m`)+p('Con Cm se entra en las tablas',`V = ${a(n1(h.V),COL.carena)} m³\nD = V · γ = ${n1(h.V)} · ${n3(d)} = ${a(n1(c.D),COL.carena)} t`)
  :p('Con el peso total se busca el calado medio',`D = ${a(n1(c.D),COL.carena)} t, con γ = ${n3(d)}\nCm = ${a(n3(c.Cm),COL.agua)} m`)+p('Asiento: distancia entre G y C',`A = D · (⊗G − ⊗C) / Mu\nA = ${n1(c.D)} · (${a(sg(c.XG,3),COL.g)} − (${a(sg(h.XC,3),COL.carena)})) / ${a(n2(h.Mu),COL.m)} = ${sg(c.A*100,1)} cm`)+p('Corrección y calado en el medio',`CA = A · ⊗F / E = ${A} · ${xf} / ${n2(E)} = ${sg(c.CA,4)} m\nCpm = Cm − CA = ${n3(c.Cpm)} m`)+p('Calados',`Cpp = Cpm + A/2 = ${a(n3(c.Cpp),COL.agua)} m\nCpr = Cpm − A/2 = ${a(n3(c.Cpr),COL.agua)} m`))}

/* ---- estabilidad ---- */
function marco(id,h){const v=$(id),w=v.clientWidth||340;v.setAttribute('viewBox',`0 0 ${w} ${h}`);v.setAttribute('height',h);return[v,w]}
function estab(){const M=c.kn.max;S.te=Math.min(S.te,M);$('te').max=M;$('te').value=S.te;$('o-te').textContent=n1(S.te)+'°';
  const [v,w]=marco("v-gz",322),x0=40,x1=w-14,y0=20,y1=296,mx=Math.max(.25,c.gmax*1.15),mn=Math.min(0,...[0,M].map(c.gz)),lo=Math.max(mn*1.08,-mx*1.2),X=t=>x0+(x1-x0)*t/M,Y=z=>y1-(y1-y0)*(z-lo)/(mx-lo);
  const pa=[];for(let t=0;t<=M;t+=.5)pa.push(X(t).toFixed(1)+','+Y(c.gz(t)).toFixed(1));const st=[.05,.1,.2,.25,.5,1].find(s=>(mx-lo)/s<=7)||1,g=[];
  for(let z=Math.ceil(lo/st)*st;z<=mx;z+=st)g.push(`<line x1="${x0}" x2="${x1}" y1="${F1(Y(z))}" y2="${F1(Y(z))}" stroke="${Math.abs(z)<1e-9?'#0F172A':'#E2E8F0'}"/><text x="${x0-6}" y="${F1(Y(z)+4)}" text-anchor="end" fill="#475569" font-weight="400">${n2(z)}</text>`);
  for(let t=0;t<=M;t+=10)g.push(`<text x="${F1(X(t))}" y="${y1+18}" text-anchor="middle" fill="#475569" font-weight="400">${t}°</text>`);
  const l=Math.min(40,c.tf),ar=[];for(let t=0;t<=l;t+=.5)ar.push(F1(X(t))+','+F1(Y(Math.max(0,c.gz(t)))));const gg=c.gz(S.te),xt=X(S.te),der=xt>w*.72;
  const gmL=c.GM>0&&c.te!=null&&c.te<1?`<path d="M${X(0)} ${F1(Y(0))}L${F1(X(Math.min(57.3,57.3*mx/c.GM)))} ${F1(Y(c.GM*Math.min(1,mx/c.GM)))}" stroke="${COL.m}" stroke-dasharray="5 4"/>`:'';
  v.innerHTML=`<defs><clipPath id="cz"><rect x="${x0}" y="${y0-6}" width="${x1-x0}" height="${y1-y0+6}"/></clipPath></defs>${g.join('')}<g clip-path="url(#cz)"><polygon points="${X(0)},${F1(Y(0))} ${ar.join(' ')} ${F1(X(l))},${F1(Y(0))}" fill="#8B1E24" opacity=".12"/>${gmL}<polyline points="${pa.join(' ')}" fill="none" stroke="#8B1E24" stroke-width="2"/></g>
  <line x1="${F1(X(c.tf))}" x2="${F1(X(c.tf))}" y1="${y0}" y2="${y1}" stroke="#0369A1" stroke-width="1.5" stroke-dasharray="3 4"/><text x="${F1(X(c.tf)+(c.tf>M*.6?-6:6))}" y="${y1-10}" text-anchor="${c.tf>M*.6?'end':'start'}" fill="#0369A1" style="paint-order:stroke;stroke:#fff;stroke-width:4px">inundación ${n1(c.tf)}°</text>
  <line x1="${F1(xt)}" x2="${F1(xt)}" y1="${F1(Y(0))}" y2="${F1(Y(gg))}" stroke="#0F172A" stroke-width="2"/><circle cx="${F1(xt)}" cy="${F1(Y(gg))}" r="6" fill="#8B1E24" stroke="#fff" stroke-width="2"/><text x="${F1(xt+(der?-12:12))}" y="${F1(Math.max(y0+4,Y(gg)-10))}" text-anchor="${der?'end':'start'}" fill="#8B1E24" style="paint-order:stroke;stroke:#fff;stroke-width:4px">GZ ${n3(gg)} m</text>`;
  pone('r-gz',kv([['KN a esta escora, de las curvas',n3(c.kn(S.te))+' m',COL.gz],['KG corregido · sen θ',n3(c.KGc*Math.sin(S.te*rad))+' m',COL.g],['℄G · cos θ',n3(Math.abs(c.YG)*Math.cos(S.te*rad))+' m',COL.g],['GZ',n3(gg)+' m',COL.gz,1],['Par adrizante',n0(gg*c.D)+' t·m',COL.gz],['Escora de equilibrio',escora(),COL.gz],['GZ máximo',n3(c.gmax)+' m a '+n1(c.tmax)+'°',COL.gz],['Se pierde la estabilidad',c.tv?'a '+n1(c.tv)+'°':'más allá de '+M+'°',COL.gz],['Momento para escorar 1°',n1(c.D*c.GM*Math.tan(rad))+' t·m',COL.gz]]));
  const k=criterios(c),t=(n,f)=>`<h3>${n}: ${f.every(q=>q.ok)?'<span class="si">cumple</span>':'<span class="no">no cumple</span>'}</h3><table class="crit"><tbody>${f.map(q=>`<tr><td>${q.t}</td><td>${q.v}</td><td class="${q.ok?'si':'no'}">${q.ok?'Sí':'No'}</td></tr>`).join('')}</tbody></table>`;
  pone('r-crit',t('Criterio de la IMO',k.imo)+t('Criterio de Rahola',k.rahola)+`<p class="nota">El área se corta en 40° o en el ángulo de inundación, lo que llegue antes. El libro da estos criterios para buques de hasta 100 m.${B_E()}</p>`);
  seccion();lamina('kn')}
const B_E=()=>c.B.E>100?` El ${c.B.n} tiene ${c.B.E}: aquí sirven de comparación.`:'';
function seccion(){const B=c.B,[v,w]=marco('v-sec',Math.min(340,Math.max(250,$('v-sec').clientWidth*.62))),H=v.viewBox.baseVal.height,th=S.te*rad,sc=Math.min(w/(B.M*1.35),H/(Math.hypot(B.M,B.P)*1.12)),cx=w/2,m=B.M/2,r=B.M*.09;
  /* flotación: la que deja el mismo calado sobre la quilla en crujía (aprox. isocarena) */
  const X=(y,z)=>cx+(y*Math.cos(th)+(z-c.Cm)*Math.sin(th))*sc,Y=(y,z)=>H*.52-(-y*Math.sin(th)+(z-c.Cm)*Math.cos(th))*sc,P=(y,z)=>F1(X(y,z))+' '+F1(Y(y,z)),su=B.P;
  const bo=`M${P(-m,su)}L${P(-m,r)}Q${P(-m,0)} ${P(-m+r,0)}L${P(m-r,0)}Q${P(m,0)} ${P(m,r)}L${P(m,su)}Q${P(0,su+B.M*.012)} ${P(-m,su)}Z`;
  const KN=c.kn(S.te),G=[0,c.KGc],gz=KN-c.KGc*Math.sin(th),Mz=c.h.KM;
  /* la vertical del empuje pasa a KN del punto K, medido en horizontal */
  const kx=X(0,0),yg=Math.abs(c.YG),gx=X(yg,c.KGc),gy=Y(yg,c.KGc),bx=kx+KN*sc,ly=H*.52,pt=(x,y,s,col,d=1)=>`<circle cx="${F1(x)}" cy="${F1(y)}" r="4.5" fill="${col}" stroke="#fff" stroke-width="1.5"/><text x="${F1(x+9*d)}" y="${F1(y+4)}" text-anchor="${d<0?'end':'start'}" fill="${col}" style="paint-order:stroke;stroke:#fff;stroke-width:4px">${s}</text>`;
  v.innerHTML=`<path d="${bo}" fill="#F1F5F9" stroke="#1E293B" stroke-width="2.5"/><rect x="0" y="${F1(ly)}" width="${w}" height="${H}" fill="#7CC5EA" opacity=".5" style="mix-blend-mode:multiply"/><line x1="0" x2="${w}" y1="${F1(ly)}" y2="${F1(ly)}" stroke="#0369A1" stroke-width="2"/><path d="M${P(0,0)}L${P(0,su*1.12)}" stroke="#64748B" stroke-dasharray="10 4 2 4"/>
  ${S.te<14?pt(X(0,Mz),Y(0,Mz),'M',COL.m):''}<line x1="${F1(bx)}" x2="${F1(bx)}" y1="${F1(H-14)}" y2="${F1(gy)}" stroke="${COL.carena}" stroke-width="2"/><path d="M${F1(bx-5)} ${F1(ly+34)}l5-9 5 9" fill="none" stroke="${COL.carena}" stroke-width="2"/><line x1="${F1(gx)}" x2="${F1(gx)}" y1="${F1(gy)}" y2="${F1(H-14)}" stroke="${COL.g}" stroke-width="2"/><path d="M${F1(gx-5)} ${F1(H-23)}l5 9 5-9" fill="none" stroke="${COL.g}" stroke-width="2"/>
  <line x1="${F1(gx)}" x2="${F1(bx)}" y1="${F1(gy)}" y2="${F1(gy)}" stroke="#8B1E24" stroke-width="4"/>${pt(gx,gy,'G',COL.g,-1)}${pt(kx,Y(0,0),'K','#475569',-1)}${S.te>3?`<text x="${F1(Math.max(gx,bx)+10)}" y="${F1(gy+20)}" fill="#8B1E24" style="paint-order:stroke;stroke:#fff;stroke-width:4px">GZ</text>`:''}<text x="10" y="${H-10}" fill="#0369A1">${n1(S.te)}°</text>`}

/* ---- tablas ---- */
const TC=()=>S.tc??c.Cm;
function tablas(){const b=c.b,T=TABLAS[b].h,C=TC(),h=hidro(b,C,S.dens),K=Object.keys(MAG),r=$('tc');r.min=T.C[0];r.max=T.C.at(-1);if(document.activeElement!==r)r.value=C;$('o-tc').textContent=n2(C)+' m';$('tc-ir').hidden=S.tc==null;
  const reg=(k,v)=>{const m=MAG[k],u=k=='D'||k=='Tc'||k=='Mu'?v*1.025/S.dens:v,o=m[6];return o?o[b]-v/m[5][b]:u/m[5][b]};
  pone('r-tab',K.map(k=>{const m=MAG[k];return`<div style="border-color:${CURVA[k]}">${m[0]}<b style="color:${CURVA[k]}">${m[6]?sg(h[k],m[3]):nd(h[k],m[3])} ${m[2]}</b><small>${m[1]}<br>${n1(reg(k,h[k]))} cm en la lámina</small></div>`}).join('')+[['δ','Coeficiente de bloque',h.bloque],['α','Coeficiente superficial',h.flot],['β','Coeficiente de la maestra',h.maestra],['φ','Coeficiente prismático',h.pris]].map(q=>`<div style="border-color:#94A3B8">${q[0]}<b>${n3(q[2])}</b><small>${q[1]}</small></div>`).join('')+`<div style="border-color:${COL.agua}">PAD<b style="color:${COL.agua}">${n1(h.V*1.025/40/h.Tc*S.dens/1.025)} cm</b><small>Permiso de agua dulce</small></div>`);
  pone('ab-k',K.map(k=>`<button data-k="${k}" aria-pressed="${!S.off.includes(k)}" ${S.off.includes(k)?'':`style="background:${CURVA[k]};border-color:${CURVA[k]}"`}>${MAG[k][0]}</button>`).join(''));
  const [v,w]=marco('v-ab',400),x0=42,x1=w-10,y0=12,y1=386,A=T.C[0],Z=T.C.at(-1),Y=q=>y1-(y1-y0)*(q-A)/(Z-A),g=[],lab=[];
  for(let q=Math.ceil(A*2)/2;q<=Z;q+=.5)g.push(`<line x1="${x0}" x2="${x1}" y1="${F1(Y(q))}" y2="${F1(Y(q))}" stroke="#E2E8F0"/><text x="${x0-6}" y="${F1(Y(q)+4)}" text-anchor="end" fill="#475569" font-weight="400">${n1(q)}</text>`);
  const ys=[];K.filter(k=>!S.off.includes(k)).forEach((k,n)=>{const a=Math.min(...T[k]),z=Math.max(...T[k]),X=q=>x0+6+(x1-x0-40)*(q-a)/(z-a);g.push(`<polyline fill="none" stroke="${CURVA[k]}" stroke-width="1.4" points="${T.C.map((q,i)=>F1(X(T[k][i]))+','+F1(Y(q))).join(' ')}"/>`);
    const i=Math.round((n+1.5)/(K.length+2)*(T.C.length-1)),x=X(T[k][i]),y=Y(T.C[i]);lab.push(`<text x="${F1(x+5)}" y="${F1(y+4)}" fill="${CURVA[k]}" style="paint-order:stroke;stroke:#fff;stroke-width:5px">${MAG[k][0].replace(/<.*?>/g,'')}</text>`);if(C>=A&&C<=Z)lab.push(`<circle cx="${F1(X(interp(T.C,T[k],C)))}" cy="${F1(Y(C))}" r="4.5" fill="${CURVA[k]}" stroke="#fff" stroke-width="1.5"/>`)});
  if(C>=A&&C<=Z)g.push(`<line x1="${x0}" x2="${x1}" y1="${F1(Y(C))}" y2="${F1(Y(C))}" stroke="#0369A1" stroke-width="2"/>`);v.innerHTML=g.join('')+lab.join('');
  /* buscador inverso */
  if($('busca')._b!==1){$('busca')._b=1;$('busca').innerHTML=`<label>Curva<select id="bk">${K.map(k=>`<option value="${k}">${MAG[k][0].replace(/<.*?>/g,'')}, ${MAG[k][1].toLowerCase()}</option>`).join('')}</select></label><label>Valor<input id="bv" inputmode="decimal" autocomplete="off"></label>`;$('bk').onchange=e=>{S.bk=e.target.value;S.bv=null;pinta()};alEscribir.bv=q=>S.bv=isFinite(q)?q:null}
  const m=MAG[S.bk];$('bk').value=S.bk;const val=S.bv??h[S.bk];if(document.activeElement!==$('bv'))$('bv').value=ver(+val.toFixed(m[3]+1));
  const dn=['D','Tc','Mu'].includes(S.bk)?S.dens/1.025:1,vv=val/dn,sol=[];T.C.forEach((q,i)=>{if(!i)return;const a=T[S.bk][i-1],z=T[S.bk][i];if((a-vv)*(z-vv)<=0&&a!=z&&(z!=vv||i==T.C.length-1))sol.push(raiz(C=>suave(T.C,T[S.bk],C)-vv,T.C[i-1],q))});
  const rg=T[S.bk].map(q=>q*dn);pone('r-busca',sol.length?kv(sol.map((q,i)=>[(sol.length>1?`Calado ${i+1} de ${sol.length}`:'Calado')+` con ${m[0]} = ${nd(val,m[3])} ${m[2]}`,n3(q)+' m',COL.agua,1])):`<p class="nota">Ese valor no aparece en la curva, que va de ${nd(Math.min(...rg),m[3])} a ${nd(Math.max(...rg),m[3])} ${m[2]}.</p>`);
  segm('paso',[[.01,'cada 1 cm'],[.05,'cada 5 cm'],[.1,'cada 10 cm']],S.paso);
  const n=30,p=S.paso,i0=Math.round(C/p),ks=['D','Tc','Mu','KC','KM','KML','XC','XF'],cab=`<tr><th>Calado</th>${ks.map(k=>`<th style="color:${CURVA[k]}">${MAG[k][0]}</th>`).join('')}</tr>`;let f='';
  for(let i=i0-n;i<=i0+n;i++){const q=i*p;if(q<A-1e-9||q>Z+1e-9)continue;const e=hidro(b,q,S.dens);f+=`<tr${i==i0?' class="on"':''}><td><b>${n2(q)}</b></td>${ks.map(k=>`<td>${nd(e[k],MAG[k][3])}</td>`).join('')}</tr>`}
  const L=$('r-larga'),k0=[b,i0,p].join();pone('r-larga',`<table>${cab}${f}</table>`);if(L._k!==k0){L._k=k0;const o=L.querySelector('.on');if(o)L.scrollTop=o.offsetTop-L.clientHeight/2}
  buscaCurvas();$('cu-esc').textContent=S.esc?'Ver la lámina nueva':'Ver el escaneo del libro';lamina('cu');etiqueta();correccion()}

/* ---- lámina nueva: se dibuja con las tablas y se mueve como un mapa ---- */
const LAM={echo:{X:53,C0:2,C1:7.2,e:5,ej:35,t:200},sirius:{X:97,C0:0,C1:4.6,e:10,ej:90,t:20}}; // ancho en cm, calados, cm por metro, ordenada de la maestra, toneladas por cm
const CLAVE={KMT:'KM',CML:'KML',C:'XC',F:'XF'},nueva=()=>!S.esc;
const listaCurvas=()=>{const T=TABLAS[c.b],L=Object.keys(T.tr).map(k=>[CLAVE[k]||k,k]);if(nueva())for(const k in COEF)if(!T.tr[k])L.push([k,k]);return L.sort((a,b)=>ORDEN.indexOf(a[0])-ORDEN.indexOf(b[0]))},ORDEN=Object.keys(CURVA);
const llano=x=>x.replace(/<.*?>/g,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
/* dónde cae cada curva, en cm de lámina. h, siempre en agua salada */
const cmCurva=(k,o,h)=>{const b=c.b,B=c.B;if(k=='Corr')return Math.abs(h.Tc*h.XF/B.E)/.05;if(COEF[k])return b=='echo'?h[k]/.02:60+10*h[COEF[k][1]];if(o=='CML')return(h.KML-h.KC)/6;const m=MAG[k],g=m[6];return g?g[b]-h[k]/m[5][b]:h[k]/m[5][b]};
const datoCurva=(k,o,C=TC())=>{const h=hidro(c.b,C,S.dens),cm=cmCurva(k,o,hidro(c.b,C)),r=(s,n,v,u)=>({s,n,v,u,cm});
  if(k=='Corr')return r('Corr',NOTAS.Corr[0],n3(Math.abs(h.Tc*h.XF/c.B.E)),'t por cm');if(COEF[k])return r(k,COEF[k][0],n3(h[k]??h[COEF[k][1]]),'');if(o=='CML')return r('CML','Radio metacéntrico longitudinal',n1(h.KML-h.KC),'m');
  const m=MAG[k];return r(m[0],m[1],m[6]?sg(h[k],m[3]):nd(h[k],m[3]),m[2])};
const escalaDe=(k,o)=>{const b=c.b,f=v=>String(v).replace('.',',');if(k=='Corr')return'1 cm = 0,05 t';if(COEF[k])return b=='echo'?'1 cm = 0,02':'1 cm = 0,1';if(o=='CML')return'1 cm = 6 m';return`1 cm = ${f(MAG[k][5][b])} ${MAG[k][2]}`};
const enciende=k=>{const on=S.cv.includes(k);S.cv=on?S.cv.filter(q=>q!=k):[...S.cv,k];S.cn=on?(S.cn==k?null:S.cn):k;if(!on&&corrige(k)&&S.tc==null)S.tc=(c.Cpp+c.Cpr)/2;pinta()};
/* la corrección se entra con el calado medio de proa y popa. En el Sirius no hay curva propia: se calcula con Tc y ⊗F */
const corrige=k=>k==(c.b=='echo'?'Corr':'XF');
function correccion(){const v=S.cv.some(corrige);$('co-p').hidden=!v;if(!v)return;const C=TC(),h=hidro(c.b,C,S.dens),B=c.B,A=S.as??c.Cpp-c.Cpr,cmA=Math.abs(A)*100,u=Math.abs(h.Tc*h.XF/B.E),k=S.dens/1.025,l=cmCurva('Corr','Corr',hidro(c.b,C)),t=u*cmA,nada=t<.05,su=h.XF*A>0,la=x=>x>0?'popa':'proa',q=Math.abs(k-1)>1e-6;
  casillas('co-e',[['as','Asiento (+ a popa, − a proa)','m',+A.toFixed(3)]]);const m=(c.Cpp+c.Cpr)/2;$('co-b').textContent=`Usar los calados del buque: popa ${n2(c.Cpp)} m, proa ${n2(c.Cpr)} m`;$('co-b').hidden=Math.abs(C-m)<1e-6&&S.as==null;
  pone('co-r',`<li>Entra con el calado medio de proa y popa, <b>${n2(C)} m</b>. La curva D da <b>${n1(h.D)} t</b>.</li>`
  +(c.b=='echo'?`<li>A ese calado, mide desde el borde izquierdo hasta la curva: <b>${n2(l)} cm de lámina</b>.</li><li>Pásalo a toneladas con la escala, 1 cm = 0,05 t: ${n2(l)} × 0,05${q?` × ${n3(S.dens)} / 1,025`:''} = <b>${n3(u)} t por cada cm de asiento</b>.</li>`
    :`<li>El Sirius no trae esta curva, así que se calcula: Tc · ⊗F / E = ${n2(h.Tc)} × ${n2(Math.abs(h.XF))} / ${n2(B.E)} = <b>${n3(u)} t por cada cm de asiento</b>.</li>`)
  +`<li>Multiplica por el asiento en centímetros: ${n3(u)} × ${n1(cmA)} = <b>${n1(t)} t</b>.</li>`
  +(nada?`<li>No hay nada que corregir: <b class="co-d">D = ${n1(h.D)} t</b></li>`:`<li>Pon el signo. F está a ${la(h.XF)} de la maestra y el asiento es a ${la(A)}: ${su?'mismo lado, <span class="mas"><i>+</i>se suma</span>':'lados contrarios, <span class="menos"><i>−</i>se resta</span>'}</li><li>Desplazamiento corregido: ${n1(h.D)} ${su?'+':'−'} ${n1(t)} = <b class="co-d">${nd(h.D+(su?t:-t),0)} t</b></li>`))}
const halladas=()=>{const q=llano($('cq').value).trim(),L=listaCurvas();if(!q)return L;
  const p=([k,o])=>{const d=datoCurva(k,o),x=llano(d.s);return x==q||k.toLowerCase()==q?0:x.startsWith(q)?1:llano(d.n+' '+ALIAS[k]).includes(q)?2:9};return L.map(l=>[p(l),l]).filter(l=>l[0]<9).sort((a,b)=>a[0]-b[0]).map(l=>l[1])};
function buscaCurvas(){const L=halladas(),on=listaCurvas().filter(q=>S.cv.includes(q[0])).sort((a,b)=>S.cv.indexOf(a[0])-S.cv.indexOf(b[0]));
  pone('cu-k',(L.length?L.map(([k,o])=>{const d=datoCurva(k,o),e=S.cv.includes(k);return`<button data-k="${k}" aria-pressed="${e}" title="${d.n}" style="border-color:${CURVA[k]};${e?'background:'+CURVA[k]:'color:'+CURVA[k]}">${d.s}</button>`}).join(''):'<span class="nota">Ninguna curva de esta lámina se llama así.</span>')+(on.length>1?'<button data-k="*">Apagar todas</button>':''));
  pone('r-cu',on.map(([k,o])=>{const d=datoCurva(k,o);return`<div style="border-color:${CURVA[k]}">${d.s}<b style="color:${CURVA[k]}">${d.v} ${d.u}</b><small>${d.n}<br>${n1(d.cm)} cm en la lámina</small></div>`}).join(''))}
/* la etiqueta explica la última curva encendida: junto a su punto en pantalla ancha, debajo de la lámina en el móvil */
let PM={}; // punto de cada curva al calado elegido, en px de la lámina
function etiqueta(){const e=$('cu-et'),q=S.cv.includes(S.cn)&&listaCurvas().find(a=>a[0]==S.cn);e.hidden=!q;if(!q)return;const[k,o]=q,h=hidro(c.b,TC(),S.dens),d=datoCurva(k,o),B=c.B;
  let x=etiquetaCurva(o=='CML'?'CML':k,d.s,(d.v+' '+d.u).trim(),CURVA[k],h.XC,h.XF);if(COEF[k]&&h[k]!=null)x+=`<p>La lámina del libro da ${n3(h[k])}. Con la fórmula y las otras curvas sale ${n3(h[COEF[k][1]])}.</p>`;
  pone('cu-et',x);e.style.borderColor=CURVA[k];const m=$('l-cu'),W=m.clientWidth,H=m.clientHeight,p=PM[k];if(matchMedia('(max-width:800px)').matches||!p){e.style.left=e.style.top='';return}
  const w=e.offsetWidth,z=e.offsetHeight;e.style.left=Math.max(50,Math.min(W-w-10,p[0]>W/2?p[0]-w-44:p[0]+44))+'px';e.style.top=Math.max(8,Math.min(H-z-8,p[1]+30))+'px'}

/* símbolo de la cuaderna maestra como en la lámina del libro: un círculo y dos arcos que se tocan en el centro, con sus flechas */
const maestra=(x,y,R)=>{const k=1.13*R,a=s=>`M${F1(x+s*k)} ${F1(y-k)}A${F1(k)} ${F1(k)} 0 0 ${s<0?1:0} ${F1(x+s*k)} ${F1(y+k)}`,f=(s,t)=>{const X=x+s*k,Y=y+t*k;return`M${F1(X+s*R*.42)} ${F1(Y)}l${F1(-s*R*.42)} ${F1(-R*.15)}v${F1(R*.3)}z`};return`<circle cx="${F1(x)}" cy="${F1(y)}" r="${R}" style="fill:#fff;fill-opacity:.85;stroke:#1E293B;stroke-width:1.5"/><path d="${a(-1)}${a(1)}" style="fill:none;stroke:#1E293B;stroke-width:1.5"/><path d="${f(-1,-1)}${f(-1,1)}${f(1,-1)}${f(1,1)}" style="stroke:none"/>`};
const CAM={echo:{z:1},sirius:{z:1}};let G=null,encima=null,marco1=0,sitios={},firma='',tSit=0;
const paso1=(L,min,s)=>L.find(p=>p*s>=min)??L.at(-1);
function geo(){const b=c.b,a=CAM[b],w=$('l-cu').clientWidth,l=w<600?{...LAM[b],e:LAM[b].e*1.9}:LAM[b],H=(l.C1-l.C0)*l.e,m={l:w<600?34:46,t:24,r:12,b:34},pw=w-m.l-m.r,h=Math.round(Math.max(230,Math.min(680,m.t+m.b+pw*H/l.X))),ph=h-m.t-m.b,s=Math.min(pw/l.X,ph/H)*a.z,vx=pw/s,vy=ph/s,lim=(v,V,T)=>V>=T?T/2:Math.max(V/2,Math.min(T-V/2,v??T/2));
  a.x=lim(a.x,vx,l.X);a.y=lim(a.y,vy,H);const x0=m.l+pw/2-a.x*s,y0=m.t+ph/2+a.y*s;return{b,l,a,w,h,m,pw,ph,s,H,X:v=>x0+v*s,Y:C=>y0-(C-l.C0)*l.e*s,iX:x=>(x-x0)/s,iY:y=>l.C0+(y0-y)/s/l.e}}
/* puntos de una curva en pantalla, solo en el tramo de calados que se ve: al acercarse, más finos */
function puntos(g,k,o,n=240){const T=TABLAS[g.b].h.C,a=Math.max(T[0],g.iY(g.m.t+g.ph+30)),z=Math.min(T.at(-1),g.iY(g.m.t-30)),P=[];if(a>=z)return P;const pico=k=='Corr'?picoCorr(g.b):null;
  for(let i=0;i<=n;i++)P.push(a+(z-a)*i/n);if(pico&&pico>a&&pico<z){P.push(pico);P.sort((q,r)=>q-r)}return P.map(C=>[g.X(cmCurva(k,o,hidro(g.b,C))),g.Y(C),C])}
const PICO={},picoCorr=b=>{if(PICO[b]!=null)return PICO[b];let a=TABLAS[b].h.C[0],z=TABLAS[b].h.C.at(-1),f=C=>hidro(b,C).XF;if(f(a)*f(z)>0)return PICO[b]=0;for(let i=0;i<50;i++){const m=(a+z)/2;f(a)*f(m)<=0?z=m:a=m}return PICO[b]=a};
/* la corrección tiene dos ramas y en cada una los signos son los contrarios: un rótulo por rama, como en la lámina del libro */
const rotulos=cur=>cur.flatMap(q=>{if(q.k!='Corr')return[{...q,id:q.k}];const c0=picoCorr(c.b),R=(id,p,x,y)=>({...q,id,p,t:[`Corrección por cm de asiento · 1 cm = 0,05 t · asiento: ${x} a popa, ${y} a proa`,`1 cm = 0,05 t · asiento: ${x} a popa, ${y} a proa`,`Corr · ${x} a popa, ${y} a proa`,`${x} popa ${y} proa`,'Corr']});return[R('Corr-a',q.p.filter(p=>p[2]>=c0),'+','−'),R('Corr-b',q.p.filter(p=>p[2]<=c0),'−','+')]});
/* sitio de cada rótulo: donde menos pisa a otras curvas y a otros rótulos */
function coloca(g,cur){const ocup=[],R={},gr=cur.map(q=>q.p.filter((_,i)=>i%5==0)),dentro=p=>p[0]>g.m.l+4&&p[0]<g.w-g.m.r-4&&p[1]>g.m.t+4&&p[1]<g.m.t+g.ph-4;
  [...cur.keys()].sort((a,b)=>S.cv.includes(cur[b].k)-S.cv.includes(cur[a].k)).forEach(n=>{const q=cur[n],P=q.p.filter(dentro);if(P.length<4)return;if(P[0][0]>P.at(-1)[0])P.reverse();const ac=[0];for(let i=1;i<P.length;i++)ac.push(ac[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const tot=ac.at(-1);let best=null;
    for(const tx of q.t){const w=tx.length*5.9;if(w>tot-12)continue;for(const f of[.5,.38,.62,.26,.74,.14,.86])for(const d of[-1,1]){const m=w/2+6+(tot-w-12)*f;let j=0,co=Math.abs(f-.5)*2+(d>0?.4:0),sale=0;
        for(let u=m-w/2;u<=m+w/2;u+=11){while(j<ac.length-2&&ac[j+1]<u)j++;const A=P[j],B=P[j+1],L=ac[j+1]-ac[j]||1,t=(u-ac[j])/L,X=A[0]+(B[0]-A[0])*t+(B[1]-A[1])/L*-7*d,Y=A[1]+(B[1]-A[1])*t+(B[0]-A[0])/L*7*d;if(!dentro([X,Y]))sale++;for(const r of ocup)if(Math.abs(r[0]-X)<12&&Math.abs(r[1]-Y)<12)co+=30;gr.forEach((r,i)=>{if(i!=n)for(const p of r)if(Math.abs(p[0]-X)<8&&Math.abs(p[1]-Y)<8){co+=1.5;break}})}
        co+=sale*30;if(!best||co<best.co)best={co,tx,m:m/tot,d,w}}if(best&&best.co<30)break}
    if(best&&best.co<60){R[q.id]=best;const m=best.m*tot;let j=0;for(let u=m-best.w/2;u<=m+best.w/2;u+=11){while(j<ac.length-2&&ac[j+1]<u)j++;const A=P[j],B=P[j+1],L=ac[j+1]-ac[j]||1,t=(u-ac[j])/L;ocup.push([A[0]+(B[0]-A[0])*t-(B[1]-A[1])/L*7*best.d,A[1]+(B[1]-A[1])*t+(B[0]-A[0])/L*7*best.d])}}});return R}
function mapa(){const L=$('l-cu');if(!L.clientWidth)return;const g=G=geo(),{l,m,w,h,pw,ph,s}=g,x1=m.l+pw,y1=m.t+ph,C=TC(),T=TABLAS[g.b].h.C,o=[],ej=[];
  L.classList.add('mapa');if(L._m!==g.b+w+h){L._m=g.b+w+h;L._f='';L.innerHTML=`<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="Curvas hidrostáticas, lámina dibujada"></svg>`}
  L.style.touchAction=g.a.z>1?'none':'pan-y';
  /* cuadrícula que se subdivide al acercarse */
  const xa=Math.max(0,g.iX(m.l)),xz=Math.min(l.X,g.iX(x1)),ca=Math.max(l.C0,g.iY(y1)),cz=Math.min(l.C1,g.iY(m.t)),PX=[.01,.05,.1,.5,1,5,10],PC=g.b=='echo'?[.002,.01,.02,.1,.2,1]:[.001,.005,.01,.05,.1,.5,1];
  const fin=(P,min,k)=>{const i=P.findIndex(p=>p*k>=min);return[P[i],P[i+1]??P[i]]},[fx,Fx]=fin(PX,8,s),[fc,Fc]=fin(PC,8,s*l.e),linea=(a,z,p,f)=>{let r='';for(let i=Math.ceil(a/p-1e-6);i*p<=z+1e-9;i++)r+=f(i*p);return r},Xa=F1(g.X(xa)),Xz=F1(g.X(xz)),Yz=F1(g.Y(cz)),Ya=F1(g.Y(ca));
  const vx=v=>`M${F1(g.X(v))} ${Yz}V${Ya}`,hc=v=>`M${Xa} ${F1(g.Y(v))}H${Xz}`;
  o.push(`<path d="${linea(xa,xz,fx,vx)}${linea(ca,cz,fc,hc)}" stroke="#E2E8F0" fill="none"/><path d="${linea(xa,xz,Fx,vx)}${linea(ca,cz,Fc,hc)}" stroke="#B6C2D1" fill="none"/>`);
  if(l.ej>=xa&&l.ej<=xz){const X=g.X(l.ej);o.push(`<path d="M${F1(X)} ${Yz}V${Ya}" stroke="#475569" stroke-width="1.6" stroke-dasharray="9 4 2 4"/>`);const R=w<600?9:13,Y=m.t+R+7,cabe=X+R+52<x1;ej.push(`<g class="ro" style="fill:#1E293B">${maestra(X,Y,R)}<text x="${F1(X-R-9)}" y="${Y+4}" text-anchor="end">${cabe?'+ popa':'+'}</text><text x="${F1(X+R+(cabe?9:5.5))}" y="${Y+4}">${cabe?'− proa':'−'}</text></g>`)}
  if(g.b=='sirius'&&w>600){const Y=F1(g.Y(.3))*1;ej.push(`<g class="ro"><path d="M${F1(g.X(60))} ${Y}H${F1(g.X(70))}" stroke="#475569" stroke-width="1.5"/>${[0,.5,1].map(v=>`<path d="M${F1(g.X(60+10*v))} ${Y-4}v8" stroke="#475569"/><text x="${F1(g.X(60+10*v))}" y="${Y+16}" text-anchor="middle">${String(v).replace('.',',')}</text>`).join('')}<text x="${F1(g.X(65))}" y="${Y-7}" text-anchor="middle">Coeficientes</text></g>`)}
  /* curvas */
  const cur=listaCurvas().map(([k,q])=>{const d=datoCurva(k,q),y=llano(d.s)==k.toLowerCase()?k:d.s.replace(/<.*?>/g,'');return{k,o:q,p:puntos(g,k,q),t:w>700?[`${y}, ${(NOTAS[q=='CML'?'CML':k][0]).toLowerCase()} · ${escalaDe(k,q)}`,`${y} · ${escalaDe(k,q)}`,y]:[y]}});g.cur=cur;
  const f=[g.b,w,g.a.z,g.a.x,g.a.y,S.cv].join();if(firma!==f){firma=f;clearTimeout(tSit);if(sitios.b!==g.b||sitios.w!==w)sitios={b:g.b,w,r:coloca(g,rotulos(cur))};else tSit=setTimeout(()=>{sitios={b:g.b,w,r:coloca(G,rotulos(G.cur))};mapa()},90)}
  const on=q=>S.cv.includes(q.k),d=q=>q.p.map((a,i)=>(i?'L':'M')+a[0].toFixed(2)+' '+a[1].toFixed(2)).join(''),dentro=p=>p[0]>m.l+4&&p[0]<x1-4&&p[1]>m.t+4&&p[1]<y1-4,rot=[];
  for(const q of[...cur].sort((a,b)=>on(a)-on(b))){if(q.p.length<2)continue;const a=on(q),e=encima?.k==q.k,co=a||e?CURVA[q.k]:'#475569';
    o.push((a?`<path d="${d(q)}" fill="none" stroke="#fff" stroke-width="3.6" opacity=".85"/>`:'')+`<path class="cv" data-c="${q.k}" d="${d(q)}" fill="none" stroke="${co}" stroke-width="${a?1.6:e?1.5:.8}" stroke-linejoin="round"/>`);
    for(const v of rotulos([q])){const r=sitios.r[v.id],P=v.p.filter(dentro);if(!r||P.length<4)continue;if(P[0][0]>P.at(-1)[0])P.reverse();const tx=q.k=='Corr'?r.tx.replace(/[+−]/g,x=>`<tspan style="fill:${x=='+'?'#15803D':'#B91C1C'};font-weight:800">${x}</tspan>`):r.tx;
      rot.push(`<path id="rt-${v.id}" d="${d({p:P})}" fill="none"/><text class="ro" dy="${r.d<0?-4.5:12.5}" style="fill:${co};${a?'font-weight:700':''}"><textPath href="#rt-${v.id}" startOffset="${(r.m*100).toFixed(1)}%" text-anchor="middle">${tx}</textPath></text>`)}}
  /* calado elegido y lectura de las curvas encendidas */
  PM={};const pu=[],lec=[],yc=g.Y(C),ve=C>=T[0]-1e-6&&C<=T.at(-1)+1e-6;
  if(ve)for(const q of cur)PM[q.k]=[g.X(cmCurva(q.k,q.o,hidro(g.b,C))),yc];
  const L2=cur.filter(q=>on(q)&&PM[q.k]&&dentro(PM[q.k])).sort((a,b)=>PM[a.k][0]-PM[b.k][0]);
  for(const q of L2){const[x]=PM[q.k],t=datoCurva(q.k,q.o),tx=q.k=='Corr'?`${n2(t.cm)} cm × 0,05 = ${n3(t.cm*.05)} t`:`${t.s.replace(/<.*?>/g,'')} ${t.v} ${t.u}`.trim(),tw=tx.length*7.7,X=x+tw+12>x1?x-tw-10:x+10;let Y=yc-10;for(const n of[-10,22,-28,40,-46,58,-64,76]){Y=yc+n;if(Y>m.t+14&&Y<y1-4&&!pu.some(a=>X<a[0]+a[2]&&a[0]<X+tw&&Math.abs(a[1]-Y)<17))break}pu.push([X,Y,tw]);if(q.k=='Corr'){let r='';for(let i=0;i<=t.cm;i++)r+=`M${F1(g.X(i))} ${F1(yc-6)}v12`;lec.push(`<path d="M${F1(g.X(0))} ${F1(yc)}H${F1(x)}${r}" stroke="${CURVA.Corr}" stroke-width="3" fill="none"/>`)}lec.push(`<circle cx="${F1(x)}" cy="${F1(yc)}" r="4" fill="${CURVA[q.k]}" stroke="#fff" stroke-width="1.2"/><text class="le" x="${F1(X)}" y="${F1(Y)}" style="fill:${CURVA[q.k]}">${tx}</text>`)}
  const vis=yc>=m.t&&yc<=y1;
  /* reglas en los bordes, siempre a la vista */
  const rx=paso1([.1,.5,1,5,10,20],46,s),rt=paso1([.1,.5,1,5,10,20],58,s),rc=paso1(g.b=='echo'?[.01,.02,.1,.2,.5,1]:[.01,.05,.1,.5,1],24,s*l.e),de=p=>Math.max(0,Math.ceil(-Math.log10(p)-1e-9)),nu=(v,p)=>nd(v,de(p));
  const reg=linea(xa,xz,rx,v=>`<text x="${F1(g.X(v))}" y="${m.t-8}" text-anchor="middle">${nu(v,rx)}</text>`)+linea(xa,xz,rt,v=>`<text x="${F1(g.X(v))}" y="${y1+14}" text-anchor="middle">${nd(v*l.t,rt*l.t<1?1:0)}</text>`)+linea(ca,cz,rc,v=>`<text x="${m.l-7}" y="${F1(g.Y(v)+4)}" text-anchor="end">${nu(v,rc)}</text>`);
  const en=encima&&encima.C?(()=>{const q=cur.find(q=>q.k==encima.k);if(!q)return'';const t=datoCurva(q.k,q.o,encima.C),tx=`${t.s.replace(/<.*?>/g,'')} ${t.v} ${t.u} a ${n3(encima.C)} m`.replace('  ',' '),tw=tx.length*7+16,X=Math.min(x1-tw,encima.x+12),Y=Math.max(m.t+2,encima.y-34);return`<circle cx="${F1(encima.px)}" cy="${F1(encima.py)}" r="4" fill="#fff" stroke="${CURVA[q.k]}" stroke-width="2.5"/><rect x="${F1(X)}" y="${F1(Y)}" width="${F1(tw)}" height="24" rx="5" fill="${CURVA[q.k]}"/><text x="${F1(X+8)}" y="${F1(Y+16)}" style="fill:#fff;font:700 12.5px Maestra,system-ui,sans-serif">${tx}</text>`})():'';
  const v=L.firstElementChild;v.innerHTML=`<clipPath id="cl-m"><rect x="${m.l}" y="${m.t}" width="${pw}" height="${ph}"/></clipPath><g clip-path="url(#cl-m)">${o.join('')}${rot.join('')}${ej.join('')}${vis?`<path d="M${m.l} ${F1(yc)}H${x1}" stroke="#0369A1" stroke-width="1"/>`:''}${lec.join('')}${en}</g><rect x="${m.l}" y="${m.t}" width="${pw}" height="${ph}" fill="none" stroke="#334155" stroke-width="1.4"/><g class="rg">${reg}<text x="4" y="${m.t-8}">cm</text><text x="${m.l+pw/2}" y="${h-5}" text-anchor="middle">${w<600?'Desplazamiento D, en t':'Desplazamiento en toneladas, para la curva D'+(g.b=='echo'?' (también m³ en la curva V)':'')}</text></g>${vis?`<g class="mando"><rect x="0" y="${F1(yc-11)}" width="${m.l-2}" height="22" rx="4" fill="#0369A1"/><text x="${(m.l-2)/2}" y="${F1(yc+4.5)}" text-anchor="middle">${n2(C)}</text></g>`:''}`}
let pend=0;const pideMapa=()=>{if(!pend)pend=requestAnimationFrame(()=>{pend=0;if(sec()=='tablas'&&nueva()){mapa();etiqueta()}})};
const acerca=(f,x,y)=>{const g=geo(),a=CAM[c.b],X=g.iX(x??g.m.l+g.pw/2),C=g.iY(y??g.m.t+g.ph/2);a.z=Math.max(1,Math.min(60,a.z*f));const n=geo();a.x+=X-n.iX(x??n.m.l+n.pw/2);a.y+=(C-n.iY(y??n.m.t+n.ph/2))*n.l.e;encima=null;pideMapa()};
/* la curva más cercana al puntero, a menos de 14 px */
const masCerca=(L,X,Y)=>{let m=14,g=null;for(const[k,p]of L)for(let i=1;i<p.length;i++){const[ax,ay]=p[i-1],dx=p[i][0]-ax,dy=p[i][1]-ay,t=Math.max(0,Math.min(1,((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy||1))),d=Math.hypot(X-ax-t*dx,Y-ay-t*dy);if(d<m){m=d;g={k,px:ax+t*dx,py:ay+t*dy,C:p[i][2]!=null?p[i-1][2]+t*(p[i][2]-p[i-1][2]):null,x:X,y:Y}}}return g};
const puntero=e=>{const L=$('l-cu'),v=L.querySelector('svg');if(!v)return null;const r=v.getBoundingClientRect(),X=e.clientX-r.left,Y=e.clientY-r.top;if(nueva())return G&&X>G.m.l&&X<G.w-G.m.r&&Y>G.m.t&&Y<G.m.t+G.ph?masCerca(G.cur.map(q=>[q.k,q.p]),X,Y):null;return masCerca(Object.entries(TABLAS[c.b].tr).map(([k,p])=>[CLAVE[k]||k,p.map(a=>[a[0]*r.width,a[1]*r.height])]),X,Y)};
{const L=$('l-cu'),D=new Map();let mov=0,regla=false,dp=0;const loc=e=>{const r=L.getBoundingClientRect();return[e.clientX-r.left-L.clientLeft,e.clientY-r.top-L.clientTop]};
  const mueve=C=>{const T=TABLAS[c.b].h.C;S.tc=Math.max(T[0],Math.min(T.at(-1),Math.round(C*100)/100));pinta()};
  L.addEventListener('wheel',e=>{if(!nueva()||(e.deltaY>0&&CAM[c.b].z<=1))return;e.preventDefault();acerca(Math.exp(-Math.max(-60,Math.min(60,e.deltaY*(e.deltaMode?20:1)))*.006),...loc(e))},{passive:false});
  L.addEventListener('pointerdown',e=>{if(!nueva()){D.clear();mov=0;return}const p=loc(e);if(!D.size)mov=0;D.set(e.pointerId,p);regla=D.size==1&&e.target.closest?.('.mando')!=null;if(D.size==2){const[a,b]=[...D.values()];dp=Math.hypot(a[0]-b[0],a[1]-b[1]);mov=99}});
  addEventListener('pointermove',e=>{if(!D.has(e.pointerId))return;const p=loc(e),q=D.get(e.pointerId);D.set(e.pointerId,p);if(regla){mov=99;return mueve(geo().iY(p[1]))}
    if(D.size==2){const[a,b]=[...D.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(dp)acerca(d/dp,(a[0]+b[0])/2,(a[1]+b[1])/2);dp=d;return}mov+=Math.hypot(p[0]-q[0],p[1]-q[1]);const g=geo();if(g.a.z>1&&mov>4){g.a.x-=(p[0]-q[0])/g.s;g.a.y+=(p[1]-q[1])/g.s;encima=null;L.style.cursor='grabbing';pideMapa()}});
  const suelta=e=>{D.delete(e.pointerId);if(D.size<2)dp=0;if(!D.size){regla=false;L.style.cursor=''}};addEventListener('pointerup',suelta);addEventListener('pointercancel',suelta);
  L.addEventListener('click',e=>{if(mov>5)return;const q=puntero(e);if(q)enciende(q.k)});
  L.addEventListener('pointermove',e=>{if(e.pointerType=='touch'||D.size)return;const q=puntero(e);L.style.cursor=e.target.closest?.('.mando')?'ns-resize':q?'pointer':nueva()&&CAM[c.b].z>1?'grab':'';if(nueva()){if(q||encima){encima=q;pideMapa()}}else{L.querySelectorAll('.cv').forEach(p=>p.style.opacity=p.dataset.c==q?.k||S.cv.includes(p.dataset.c)?'':0);const o=q&&listaCurvas().find(a=>a[0]==q.k);L.title=o?datoCurva(...o).n:''}});
  L.addEventListener('pointerleave',()=>{if(encima){encima=null;pideMapa()}if(!nueva())L.querySelectorAll('.cv').forEach(p=>p.style.opacity=S.cv.includes(p.dataset.c)?'':0)})}
$('l-cu').addEventListener('scroll',etiqueta);$('cu-et').addEventListener('click',e=>{if(e.target.closest('.et-x')){S.cn=null;pinta()}});
$('cq').addEventListener('input',()=>pinta());$('cq').addEventListener('keydown',e=>{if(e.key!='Enter')return;const k=halladas()[0]?.[0];if(k&&$('cq').value.trim()){if(!S.cv.includes(k))enciende(k)}});
const larga=()=>{const T=TABLAS[c.b].h,K=Object.keys(MAG),r=[['Calado',...K.map(k=>MAG[k][0].replace(/<.*?>/g,'')+' ('+MAG[k][2]+')')]];for(let i=Math.ceil(T.C[0]/S.paso-1e-9);i*S.paso<=T.C.at(-1)+1e-9;i++){const h=hidro(c.b,i*S.paso,S.dens);r.push([i*S.paso,...K.map(k=>h[k])].map(v=>String(+v.toFixed(3)).replace('.',',')))}return r.map(q=>q.join('\t')).join('\n')};

/* ---- láminas ---- */
function lamina(q){if(q=='cu'&&nueva())return mapa();const e=$('l-'+q),B=c.B,T=TABLAS[c.b],z=S.z[q]||1;let f,r,s='';
  if(q=='cu'){if(e.classList.contains('mapa')){e.classList.remove('mapa');e._m='';e._f='';e.style.touchAction=''}
    f=B.curvas.f;r=B.curvas.r;const C=TC(),u=1e3/Math.max(200,(e.clientWidth||1000)*z),p=[],den=C>=T.h.C[0]&&C<=T.h.C.at(-1),xy=a=>F1(a[0]*1e3)+','+F1(a[1]*1e3/r),pc=picoCorr(c.b);PM={};
    for(const[k,o]of listaCurvas()){const t=T.tr[o],on=S.cv.includes(k),q=t.map(xy).join(' '),Cs=k=='Corr'?[...T.h.C,pc].sort((a,b)=>a-b):T.h.C;s+=`<g class="cv" data-c="${k}"${on?'':' style="opacity:0"'}><polyline points="${q}" fill="none" stroke="#fff" stroke-width="${(3.4*u).toFixed(2)}" opacity=".8"/><polyline points="${q}" fill="none" stroke="${CURVA[k]}" stroke-width="${(1.6*u).toFixed(2)}" stroke-linecap="round"/></g>`;if(den){const x=interp(Cs,t.map(a=>a[0]),C),y=interp(Cs,t.map(a=>a[1]),C);p.push([x*1e3,y*1e3/r,k,o,on]);PM[k]=[x*e.clientWidth*z-e.scrollLeft,y*e.clientWidth*z/r-e.scrollTop]}}
    p.sort((a,b)=>a[0]-b[0]);if(p.length)s+=`<polyline points="0,${F1(p[0][1])} ${p.map(a=>F1(a[0])+','+F1(a[1])).join(' ')} 1000,${F1(p.at(-1)[1])}" fill="none" stroke="#0369A1" stroke-width="${F1(1.4*u)}" opacity=".7"/>`;
    const pu=[];for(const[x,y,k,o,on]of p){if(!on){s+=`<circle cx="${F1(x)}" cy="${F1(y)}" r="${F1(2.5*u)}" fill="#64748B"/>`;continue}
      const d=datoCurva(k,o),tx=`${d.s.replace(/<.*?>/g,'')} ${d.v} ${d.u}`.trim(),w=tx.length*7.6*u,iz=x+w+9*u>1000,x0=iz?x-w-9*u:x+9*u;let yy=y-9*u;for(const n of[-9,21,-27,39,-45,57,-63,75]){yy=y+n*u;if(yy>14*u&&!pu.some(a=>x0<a[0]+a[2]&&a[0]<x0+w&&Math.abs(a[1]-yy)<17*u))break}pu.push([x0,yy,w]);
      s+=`<circle cx="${F1(x)}" cy="${F1(y)}" r="${F1(5.5*u)}" fill="${CURVA[k]}" stroke="#fff" stroke-width="${F1(1.6*u)}"/><text x="${F1(x0)}" y="${F1(yy)}" fill="${CURVA[k]}" style="font:700 ${F1(14*u)}px Maestra,system-ui,sans-serif;paint-order:stroke;stroke:#fff;stroke-width:${F1(5*u)}px">${tx}</text>`}}
  if(q=='kn'){f=B.kn.f;r=B.kn.r;const D=c.D,k=T.kn;if(!c.kn.fuera){const p=T.tk.map(t=>[interp(k.D,t.map(a=>a[0]),D)*1e3,interp(k.D,t.map(a=>a[1]),D)*1e3/r]);s=`<line x1="${F1(p[0][0])}" x2="${F1(p[0][0])}" y1="${F1(1e3/r*.06)}" y2="${F1(1e3/r*.95)}" stroke="#0F766E" stroke-width="1.6"/>`+p.map(a=>`<circle cx="${F1(a[0])}" cy="${F1(a[1])}" r="4" fill="#8B1E24" stroke="#fff"/>`).join('')}}
  if(q=='fo'){f='echo-formas.webp';r=2;const x=(373.5+93.6*S.cu-140)/2.32,zl=Math.max(0,(S.la-.5)*15.385),yl=(555.9-zl-225)/2.32;s=`<line x1="${F1(x)}" x2="${F1(x)}" y1="25" y2="330" stroke="#B91C1C" stroke-width="2" opacity=".7"/><line x1="0" x2="1000" y1="${F1(yl)}" y2="${F1(yl+13)}" stroke="#0369A1" stroke-width="2" opacity=".7"/>`}
  const cl=f+z;if(e._f!==cl){e._f=cl;e.innerHTML=`<div style="width:${z*100}%"><img src="${f}" alt="Lámina original del libro" style="aspect-ratio:${r}"><svg viewBox="0 0 1000 ${1000/r}" preserveAspectRatio="none"></svg></div>`}e.querySelector('svg').innerHTML=s}
document.querySelectorAll('.zoom').forEach(e=>{const q=e.dataset.z;e.innerHTML='<button data-d="1.5">Acercar</button>'+(q=='cu'?'<button data-d="0.6667">Alejar</button>':'')+'<button data-d="0">Entera</button>'+(q=='cu'?'<button id="cu-esc"></button>':'');e.onclick=v=>{if(v.target.id=='cu-esc'){S.esc=!S.esc;encima=null;return pinta()}const d=v.target.dataset.d;if(d==null)return;if(q=='cu'&&nueva()){if(+d)acerca(+d);else{CAM[c.b]={z:1};pideMapa()}return}const L=$('l-'+q),a=S.z[q]||1;S.z[q]=+d?Math.max(1,Math.min(6,a*d)):1;const cx=(L.scrollLeft+L.clientWidth/2)/L.scrollWidth,cy=(L.scrollTop+L.clientHeight/2)/L.scrollHeight;pinta();L.scrollLeft=cx*L.scrollWidth-L.clientWidth/2;L.scrollTop=cy*L.scrollHeight-L.clientHeight/2}});

/* ---- planos ---- */
/* ---- tanques según la sonda (p. 289) ---- */
const CSO=[['V','Volumen','m³',2,'#4D7C0F'],['I','Inercia','m⁴',2,'#7C3AED'],['KG','KG','m',3,'#B45309'],['YG','℄G','m',2,'#2563EB'],['XG','⊗G','m',2,'#DC2626']];
function sondas(){const b=c.b,L=c.B.t.map((t,i)=>i).filter(i=>sonda(b,i));$('sondas').hidden=!L.length;if(!L.length)return;const i=L.includes(S.so)?S.so:L[0],t=c.B.t[i],s=sonda(b,i),g=t[3]/t[2],H=s.h.at(-1),B0=s.h[0],ha=alturaSonda(s,(S.p[b][i]||0)/g),h=Math.max(B0,Math.min(H,S.sh??ha)),v=suave(s.h,s.V,h),q=tanque(b,i,v*g),M=s.max;
  segm('so-k',L.map(n=>[n,c.B.t[n][0]]),String(i));const r=$('so');r.min=B0;r.max=H;if(document.activeElement!==r)r.value=h;$('o-so').textContent=B0?`${n2(h)} m, entre ${n2(B0)} y ${n2(H)}`:`${n2(h)} m de ${n2(H)}`;$('so-b').hidden=Math.abs(h-ha)<.004;$('so-b')._f=()=>{ultimo='';antesDe('so');ultimo='';S.p[b][i]=Math.min(t[3],+(v*g).toFixed(3));S.sh=null;S.src='carga';pinta()};
  const val={V:q.V,I:q.I,KG:q.KG,YG:q.YG,XG:q.XG};
  pone('r-so',`<div style="border-color:#334155">Peso<b>${n2(v*g)} t</b><small>${n0(v/t[2]*100)} % del tanque, a ${n3(g)} t/m³</small></div>`+CSO.filter(([k])=>s[k]).map(([k,n,u,d,co])=>`<div style="border-color:${co}">${n}<b style="color:${co}">${k=='YG'||k=='XG'?sg(val[k],d):nd(val[k],d)} ${u}</b><small>${k=='V'?`lleno, ${n2(t[2])} m³`:k=='I'?`superficie libre, ${n2(q.I*g)} t·m${exceptuado(b,i)?', exceptuada':''}`:k=='KG'?(q.KG>h+.002&&h>0?'así lo da el libro, aunque pase del nivel':B0&&q.KG<B0?`así lo da el libro, aunque el fondo está a ${n2(B0)} m`:'sobre la base'):k=='YG'?(t[6]<0?'a babor':'a estribor'):(t[5]<0?'a proa':'a popa')+' de la maestra'}</small></div>`).join(''));
  const w=Math.max(320,Math.min(760,Math.round($('v-so').getBoundingClientRect().width)||720)),x0=44,x1=w-12,y0=16,y1=w<520?300:350,ex=M.ext||1,X=f=>x0+(x1-x0)*f/ex,fr=(k,v)=>(v-(M[k+'0']||0))/(M[k]-(M[k+'0']||0)),M0=M.h0||0,Y=a=>y1-(y1-y0)*(a-M0)/(M.h-M0);let o='';for(let n=0;n<=20*ex+.01;n++)o+=`<path d="M${F1(X(n/20))} ${y0}V${y1}" stroke="${n%5?'#E2E8F0':'#B6C2D1'}"/>`;for(let a=M0;a<=M.h+1e-9;a+=M0?.3:.1){const e=M0?Math.round((a-M0)*10)%15==0:Math.round(a*10)%5==0;o+=`<path d="M${x0} ${F1(Y(a))}H${x1}" stroke="${e?'#B6C2D1':'#E2E8F0'}"/>`+((M0?Math.round((a-M0)*10)%6==0||e:Math.round(a*10)%2==0)?`<text x="${x0-8}" y="${F1(Y(a)+5)}" text-anchor="end">${n1(a)}</text>`:'')}
  o+=`<path d="M${x0} ${F1(Y(H))}H${x1}" stroke="#334155" stroke-dasharray="10 4 2 4"/><text x="${x0+6}" y="${F1(Y(H)-5)}">Techo, ${n2(H)} m</text>`;
  const CS=CSO.filter(([k])=>s[k]),P=[];if(B0)o+=`<path d="M${x0} ${F1(Y(B0))}H${x1}" stroke="#334155" stroke-dasharray="10 4 2 4"/><text x="${x1-6}" y="${F1(Y(B0)+14)}" text-anchor="end">Fondo, ${n2(B0)} m</text>`;for(const[k,,,,co]of CS){const T0=B0||(k=='YG'||k=='XG'?.05:0);let d='';for(let n=0;n<=200;n++){const a=T0+(H-T0)*n/200;d+=(n?'L':'M')+X(fr(k,suave(s.h,s[k],a))).toFixed(2)+' '+Y(a).toFixed(2)}o+=`<path d="${d}" fill="none" stroke="${co}" stroke-width="1.4"/>`;P.push([X(fr(k,suave(s.h,s[k],h))),k,co])}
  o+=`<path d="M${x0} ${F1(Y(h))}H${x1}" stroke="#0369A1" stroke-width="1"/>`+P.map(([x,,co])=>`<circle cx="${F1(x)}" cy="${F1(Y(h))}" r="4" fill="${co}" stroke="#fff" stroke-width="1.2"/>`).join('');
  CS.forEach(([k,n,u,,co],j)=>{const y=y1+22+j*25;o+=`<path d="M${x0} ${y}H${x1}" stroke="${co}" stroke-width="1.2"/>`;for(let m=0;m<=4;m+=w<520?2:1){const a=(M[k+'0']||0)+(M[k]-(M[k+'0']||0))*m/4;o+=`<path d="M${F1(X(m/4))} ${y-4}v8" stroke="${co}" stroke-width="1.2"/>`+(m?`<text x="${F1(X(m/4)-5)}" y="${y-6}" text-anchor="end" style="fill:${co}">${String(+a.toFixed(2)).replace('.',',')} ${u}</text>`:`<text x="${x0+5}" y="${y-6}" style="fill:${co};font-weight:700">${k=='V'?'V':k=='I'?'I':n}${M[k+'0']?`, desde ${M[k+'0']} m`:''}</text>`)}});
  const e=$('v-so');e.setAttribute('viewBox',`0 0 ${w} ${y1+130}`);pone('v-so',o);e._g={y0,y1,m:M.h,M0,B0,H}}
function planos(){const B=c.B,G=[...new Set(B.t.map(t=>t[1]))];segm('cap-k',[['','Todo'],...G.map(g=>[g,GRUPOS[g][0]])],S.cap);
  const f=[...(S.cap?[]:[['Buque en rosca','',0,B.rosca[0],B.rosca[1],B.rosca[2],0,0]]),...B.t.filter(t=>!S.cap||t[1]==S.cap)],n=(v,d)=>v?sg(v,d):'—';
  pone('r-cap',`<table><tr><th>Espacio</th><th>Capacidad<br>m³</th><th>Peso<br>t</th><th>KG<br>m</th><th>Momento vertical<br>t·m</th><th>⊗G<br>m</th><th>Momento longitudinal<br>t·m</th><th>℄G<br>m</th><th>Momento transversal<br>t·m</th><th>Superficie libre<br>t·m</th></tr>${f.map(t=>`<tr><td class="name">${t[0]}</td><td>${t[2]?n2(t[2]):'—'}</td><td>${n2(t[3])}</td><td>${n3(t[4])}</td><td>${n1(t[3]*t[4])}</td><td>${sg(t[5],3)}</td><td>${sg(t[3]*t[5],1)}</td><td>${n(t[6],3)}</td><td>${n(t[3]*t[6],1)}</td><td>${t[7]?n2(t[7])+(exceptuado(c.b,B.t.indexOf(t))?' *':''):'—'}</td></tr>`).join('')}</table>`);
  const e=c.b=='echo';$('formas').hidden=!e;$('sinformas').hidden=e;sondas();if(e){$('cu').value=S.cu;$('la').value=S.la;$('o-cu').textContent=S.cu+(S.cu==0?', perpendicular de popa':S.cu==20?', perpendicular de proa':S.cu==10?', maestra':`, a ${n1(S.cu*5.5)} m de popa`);$('o-la').textContent=`${S.la}, a ${n2(Math.max(0,S.la-.5)*5.8/6.5)} m`+(S.la==7?', verano':S.la==0?', plano base':'');lamina('fo')}}

/* ---- río y mar ---- */
function rio(){const b=c.b,B=c.B,hv=hidro(b,B.Cv),pad=B.Dv/40/hv.Tc/100,ti=B.Cv/48,R=S.r[b]??={},ani=B.E<=100;
  const L=[['TD',B.Cv+ti+pad,1],['D',B.Cv+pad,1],['T',B.Cv+ti,0],['V',B.Cv,0],['I',B.Cv-ti,0],...(ani?[['ANI',B.Cv-ti-.05,0]]:[])];
  const [v,w]=marco('v-pl',340),H=340,k=H/(2*(ti+pad)*1.75),cy=H*.52,Y=z=>cy-(z-B.Cv)*k,a=w*.26,q=w*.6,rr=Math.min(58,w*.14),t=(x,y,s,an)=>`<text x="${F1(x)}" y="${F1(y+5)}" text-anchor="${an}" fill="#fff" font-size="14">${s}</text>`,ya=Math.max(-10,Math.min(H+10,Y(c.Cm)));
  const ln=(x1,y1,x2,y2,g=5)=>`<line x1="${F1(x1)}" y1="${F1(y1)}" x2="${F1(x2)}" y2="${F1(y2)}" stroke="#fff" stroke-width="${g}"/>`,u=w<460?20:34;
  v.innerHTML=`<rect width="${w}" height="${F1(cy)}" fill="#1E293B"/><rect y="${F1(cy)}" width="${w}" height="${H}" fill="#8B2A2E"/><circle cx="${F1(a)}" cy="${F1(cy)}" r="${rr}" fill="none" stroke="#fff" stroke-width="6"/>${ln(a-rr*1.5,cy,a+rr*1.5,cy,6)}${ln(q,Y(L[0][1]),q,Y(L.at(-1)[1]))}${L.map(l=>l[2]?ln(q-u,Y(l[1]),q,Y(l[1]))+t(q-u-6,Y(l[1]),`${l[0]} ${n3(l[1])}`,'end'):ln(q,Y(l[1]),q+u,Y(l[1]))+t(q+u+6,Y(l[1])+(l[0]=='V'?-11:l[0]=='ANI'?8:l[0]=='I'&&ani?-4:0),`${l[0]} ${n3(l[1])}`,'start')).join('')}
  <rect y="${F1(ya)}" width="${w}" height="${H}" fill="#38BDF8" opacity=".33"/><line x1="0" x2="${w}" y1="${F1(ya)}" y2="${F1(ya)}" stroke="#7DD3FC" stroke-width="3"/><text x="10" y="${F1(ya<30?ya+22:ya>H-10?H-10:ya-8)}" fill="#BAE6FD" font-size="14">${ya>H?'Flota más abajo: ':''}${n3(c.Cm)} m</text>`;
  pone('r-pl',kv([['Permiso de agua dulce, D / 40Tc',n1(pad*100)+' cm',COL.agua,1],['Tropical e invierno, Cv / 48',n1(ti*100)+' cm',COL.agua],['Línea azul: calado medio actual',n3(c.Cm)+' m',COL.agua]])+(ani?'':`<p class="nota">Con ${n0(B.E)} m de eslora no lleva marca de invierno en el Atlántico Norte, que es para buques de hasta 100 m.</p>`));
  const v1={c:B.Cv,d:1.006,q:b=='echo'?35:4},v2={c:Math.min(c.Cm,TABLAS[b].h.C.at(-1)-.05),d:1.004,q:b=='echo'?120:10,m:B.Cv},g=(o,z)=>k=>R[z+k]??o[k],p=g(v1,'a'),s=g(v2,'b');
  casillas('e-rm',[['ac','Calado permitido en la mar','m',p('c')],['ad','Densidad en el río','t/m³',p('d')],['aq','Consumo hasta la mar','t',p('q')]]);casillas('e-mr',[['bc','Calado al salir de la mar','m',s('c')],['bd','Densidad en el río','t/m³',s('d')],['bq','Consumo de la travesía','t',s('q')],['bm','Calado máximo en el puerto','m',s('m')]]);
  const h=hidro(b,p('c')),pr=h.D/40/h.Tc*(1.025-p('d'))/.025,ap=p('c')+(pr+p('q')/h.Tc)/100,ex=calado(b,h.D+p('q'),p('d'));
  pone('r-rm',kv([['Permiso de río',n1(pr)+' cm',COL.agua],['Sobrecarga que admite',n1(pr*h.Tc+p('q'))+' t',COL.carena],['Calado al desatracar, por la fórmula del libro',n3(ap)+' m',COL.agua,1],['El mismo, entrando en las tablas',n3(ex)+' m',COL.agua]]));
  const h2=hidro(b,s('c')),em=s('q')/h2.Tc,im=(h2.D-s('q'))/40/h2.Tc*(1.025-s('d'))/.025,fi=s('c')+(im-em)/100,e2=calado(b,h2.D-s('q'),s('d')),mg=s('m')-fi;
  pone('r-mr',kv([['Sube por el consumo',n1(em)+' cm',COL.agua],['Baja por la densidad',n1(im)+' cm',COL.agua],['Calado al llegar, por la fórmula del libro',n3(fi)+' m',COL.agua,1],['El mismo, entrando en las tablas',n3(e2)+' m',COL.agua],[mg>=0?'Sobran bajo el límite':'Se pasa del límite',`<span class="${mg>=0?'si':'no'}">${n1(Math.abs(mg)*100)} cm${mg<0?', aligerar '+n0(-mg*100*h2.Tc)+' t':''}</span>`]]))}
for(const z of['ac','ad','aq','bc','bd','bq','bm'])alEscribir[z]=v=>{if(isFinite(v))S.r[S.b][z]=v;else delete S.r[S.b][z]};

/* ---- formulario ---- */
const TE=[...new Set(FORM.map(f=>f[0]))],plano=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const vals=i=>Object.fromEntries(FORM[i][3].map(([k,,,d])=>[k,S.f[i+k]??(typeof d=='function'?+d(c).toPrecision(7):d)]));
const saca=i=>{const v=vals(i);for(const k in v)if(typeof v[k]=='string'&&k!='y')v[k]=num(v[k]);return kv(FORM[i][4](v).map(r=>r.length==1?[r[0],'']:[r[0],(nd(r[1],r[2])+(r[3]=='°'?'':' ')+r[3]).trim(),r[4]]))};
function formulario(){segm('fo-k',TE.map(t=>[t,/\d/.test(t)?'Tema '+t:t]),S.fb?'':S.ft);const q=plano(S.fb),L=FORM.map((f,i)=>i).filter(i=>q?plano(FORM[i][1]+' '+FORM[i][3].map(e=>e[1]).join(' ')).includes(q):FORM[i][0]==S.ft),e=$('fo'),k=L.join()+S.b;
  if(e._k!==k){e._k=k;e.innerHTML=L.length?L.map(i=>{const f=FORM[i];return`<div class="fm"><h3>${f[1]}</h3><div><p class="fx">${f[2]}</p><div class="ent">${f[3].map(([a,t,u])=>`<label${a=='y'?' style="grid-column:1/-1"':''}>${t}${u?', '+u:''}<input id="f${i}-${a}" ${a=='y'?'':'inputmode="decimal"'} autocomplete="off"></label>`).join('')}</div><div id="fr${i}"></div></div></div>`}).join(''):'<p class="nota">No hay ninguna fórmula con esa palabra.</p>'}
  L.forEach(i=>{const v=vals(i);FORM[i][3].forEach(([a])=>{const q=$(`f${i}-${a}`);if(document.activeElement!==q)q.value=a=='y'?v[a]:ver(v[a])});pone('fr'+i,saca(i))})}
$('fo').addEventListener('input',e=>{const m=e.target.id.match(/^f(\d+)-(.+)$/);if(!m)return;const v=m[2]=='y'?e.target.value:num(e.target.value),mal=m[2]!='y'&&e.target.value.trim()!==''&&!isFinite(v);e.target.classList.toggle('mal',mal);if(mal)return;if(m[2]!='y'&&!isFinite(v))delete S.f[m[1]+m[2]];else S.f[m[1]+m[2]]=v;pone('fr'+m[1],saca(m[1]));guarda()});
$('fb').addEventListener('input',e=>{S.fb=e.target.value;pinta()});$('fo-0').onclick=()=>{S.f={};pinta()};

/* ---- informe ---- */
function ficha(){const B=c.B,k=criterios(c),h=c.h;return[['Buque',B.tipo],['La condición sale de',S.src=='carga'?'la carga':'los calados leídos'],['Densidad del agua',n3(S.dens)+' t/m³'],['Calado de popa',n3(c.Cpp)+' m',COL.agua],['Calado de proa',n3(c.Cpr)+' m',COL.agua],['Calado en el medio',n3(c.Cpm)+' m',COL.agua],['Calado medio',n3(c.Cm)+' m',COL.agua],['Asiento',sg(c.A,3)+' m',COL.agua],['Desplazamiento',n1(c.D)+' t',COL.carena],['Peso muerto',n1(c.PM)+' t'],['Volumen de carena',n1(h.V)+' m³',COL.carena],['Tc',n2(h.Tc)+' t/cm',COL.agua],['Mu',n2(h.Mu)+' t·m/cm',COL.m],['KC',n3(h.KC)+' m',COL.carena],['KM',n3(h.KM)+' m',COL.m],['KG, según la carga',n3(c.KG)+' m',COL.g],['Corrección por superficies libres',n3(c.GGv)+' m',COL.g],['GM corregido',n3(c.GM)+' m',COL.m],['⊗G',sg(c.XG,3)+' m',COL.g],['℄G',sg(c.YG,3)+' m',COL.g],['Escora',escora(),COL.gz],['GZ máximo',n3(c.gmax)+' m a '+n1(c.tmax)+'°',COL.gz],['Ángulo de inundación',n1(c.tf)+'°',COL.agua],['Criterio de la IMO',k.imo.every(q=>q.ok)?'cumple':'no cumple'],['Criterio de Rahola',k.rahola.every(q=>q.ok)?'cumple':'no cumple']]}
const pesos=()=>[['Buque en rosca',c.B.rosca[0]],...c.B.t.map((t,i)=>[t[0],S.p[c.b][i]]).filter(q=>q[1]>0),...(+S.x[c.b].p?[['Peso añadido',+S.x[c.b].p]]:[])];
function informe(){pone('r-inf',`<div class="dos"><div>${kv(ficha())}</div><div><h3>Pesos a bordo</h3>${kv([...pesos().map(q=>[q[0],n2(q[1])+' t']),['Total',n2(c.w.D)+' t',COL.carena,1]])}${c.av.length?`<h3>Avisos</h3>${c.av.map(a=>`<p class="no">${a}</p>`).join('')}`:''}</div></div>`)}
document.addEventListener('click',e=>{const q=e.target.closest('[data-c]');if(!q)return;const x=q.dataset.c=='larga'?larga():[...ficha().map(f=>[f[0],f[1]]),[],['Pesos a bordo','t'],...pesos().map(f=>[f[0],String(f[1]).replace('.',',')])].map(f=>f.join('\t')).join('\n'),o=q._t??=q.textContent,di=s=>{q.textContent=s;setTimeout(()=>q.textContent=o,1800)};
  const plan=()=>{const a=document.createElement('textarea');a.value=x;a.rows=8;a.style.width='100%';a.setAttribute('aria-label','Texto para copiar');q.nextElementSibling?.tagName=='TEXTAREA'&&q.nextElementSibling.remove();q.after(a);a.select();di('Cópialo de aquí abajo')};try{navigator.clipboard.writeText(x).then(()=>di('Copiado'),plan)}catch{plan()}});

$('b-pdf').onclick=async e=>{const q=e.currentTarget,t=q.textContent;q.disabled=true;try{await informePDF(c,S,COL,escora)}catch{q.textContent='No se ha podido crear el PDF';setTimeout(()=>q.textContent=t,2500)}q.disabled=false};

/* ---- datos y colores (fijo) ---- */
$('colores').innerHTML=[['agua','Agua','Calados, flotación, F, Tc'],['carena','Carena','C, volumen, desplazamiento'],['g','Pesos','G, KG, ⊗G, ℄G, superficies libres'],['m','Metacentro','M, KM, GM, Mu'],['gz','Escora','GZ, par adrizante, ángulos']].map(([k,t,d])=>`<div style="background:${COL[k]}"><b>${t}</b>${d}</div>`).join('');
$('r-inv').innerHTML='<div class="cab"><b>Herramienta</b><b>Qué hace</b><b>Dónde está</b></div>'+INV.map(([g,h,a,s])=>`<div><b>${g}</b><span>${h}</span><span><a href="#${s}">${a}</a></span></div>`).join('');
$('r-fue').innerHTML='<div class="cab"><b>Dato</b><b>Fuente</b><b>Estado</b><b>Cómo se lee</b></div>'+FUENTES.map(([d,p,l,e])=>`<div><b>${d}</b><span>${p}</span><span>${e}</span><span>${l}</span></div>`).join('');

/* ---- todo junto ---- */
const PIN={carga(){lista();planta()},calados,estabilidad:estab,tablas,planos,rio,formulario,informe,cambios(){}};
// Dentro de la app el marco no tiene dirección propia: la sección se guarda aquí en vez de en la URL
const MARCO=location.protocol=='about:';let aqui='';const irA=h=>{if(MARCO){aqui=h;dispatchEvent(new Event('hashchange'))}else location.hash=h};
if(MARCO)document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a){e.preventDefault();irA(a.getAttribute('href').slice(1))}});
const sec=()=>{if(SOLO)return'tablas';const h=MARCO?aqui:location.hash.slice(1);return PIN[h]?h:'carga'};
function pinta(){c=condicion(S);const s=sec();
  segm('s-buque',Object.keys(BUQUES).map(k=>[k,BUQUES[k].n]),S.b);segm('s-src',[['carga','Según la carga'],['calados','Según los calados leídos']],S.src);if(document.activeElement!==$('dens'))$('dens').value=ver(S.dens);
  pone('cifras',[['Desplazamiento',n0(c.D)+' t','carena'],['Calado de popa',n2(c.Cpp)+' m','agua'],['Calado de proa',n2(c.Cpr)+' m','agua'],['Asiento',sg(c.A,2)+' m','agua'],['GM corregido',n2(c.GM)+' m','m'],['Escora',c.te==null?'zozobra':n1(c.te)+'°','gz'],['GZ máximo',n2(c.gmax)+' m','gz']].map(q=>`<div><span>${q[0]}</span><b style="color:${COL[q[2]]}">${q[1]}</b></div>`).join(''));
  pone('nav',SEC.map(q=>`<a href="#${q[0]}"${q[0]==s?' aria-current="page"':''}>${q[1]}</a>`).join(''));pone('avisos',c.av.map(a=>`<p>${a}</p>`).join(''));
  SEC.forEach(q=>$('p-'+q[0]).classList.toggle('on',q[0]==s));mar();PIN[s]();guarda()}
toca('s-buque',k=>{S.b=k;S.sel=null;S.tc=null;S.as=null;S.sh=null;S.bv=null;S.f={};pinta()});
toca('s-src',k=>{if(k=='calados'&&S.src=='carga')Object.assign(S.c[S.b],{pp:+c.Cpp.toFixed(3),pr:+c.Cpr.toFixed(3)});S.src=k;pinta()});
toca('v-mar',elige);toca('v-planta',elige);toca('paso',k=>{S.paso=+k;pinta()});toca('cap-k',k=>{S.cap=k;pinta()});toca('so-k',k=>{S.so=+k;S.sh=null;pinta()});alEscribir.so=v=>S.sh=v;$('so-b').onclick=e=>e.currentTarget._f?.();{const e=$('v-so');let on=false;const va=q=>{const g=e._g,r=e.getBoundingClientRect(),y=(q.clientY-r.top)*e.viewBox.baseVal.height/r.height;S.sh=Math.max(g.B0,Math.min(g.H,Math.round((g.M0+(g.y1-y)/(g.y1-g.y0)*(g.m-g.M0))*100)/100));pinta()};e.addEventListener('pointerdown',q=>{on=true;try{e.setPointerCapture(q.pointerId)}catch{}va(q)});e.addEventListener('pointermove',q=>{if(on)va(q)});for(const f of['pointerup','pointercancel'])e.addEventListener(f,()=>on=false)}toca('fo-k',k=>{S.ft=k;S.fb='';$('fb').value='';pinta()});
toca('cu-k',k=>{if(k=='*'){S.cv=[];S.cn=null;pinta()}else enciende(k)});toca('ab-k',k=>{S.off=S.off.includes(k)?S.off.filter(q=>q!=k):[...S.off,k];pinta()});
toca('pre',k=>{if(k=='x'){const a=antes.pop();ultimo='';if(a){const[b,p]=JSON.parse(a);S.b=b;S.p[b]=p}}else{ultimo='';antesDe('pre');ultimo='';S.p[S.b]=lleno(S.b,k);S.src='carga'}pinta()});
alEscribir.dens=v=>{if(v>=.95&&v<=1.1)S.dens=v};
const cal=(k,v)=>{if(S.src=='carga'){Object.assign(S.c[S.b],{pp:+c.Cpp.toFixed(3),pr:+c.Cpr.toFixed(3)});S.src='calados'}S.c[S.b][k]=v};
alEscribir.cpp=v=>{if(v>0)cal('pp',v)};alEscribir.cpr=v=>{if(v>0)cal('pr',v)};alEscribir.cmd=v=>{S.c[S.b].md=isFinite(v)?v:undefined};
for(const k of['p','kg','xg','yg'])alEscribir['x'+k]=v=>{S.x[S.b][k]=isFinite(v)?v:undefined;S.src='carga'};
alEscribir.as=v=>S.as=isFinite(v)?v:null;$('co-b').onclick=()=>{S.as=null;S.tc=(c.Cpp+c.Cpr)/2;pinta()};alEscribir.te=v=>S.te=v;alEscribir.tc=v=>S.tc=v;$('tc-ir').onclick=()=>{S.tc=null;pinta()};alEscribir.cu=v=>S.cu=v;alEscribir.la=v=>S.la=v;
document.addEventListener('click',e=>{const a=e.target.closest?.('[data-so]');if(!a)return;S.so=+a.dataset.so;S.sh=null;setTimeout(()=>{pinta();$('sondas').scrollIntoView({block:'start'})},120)});
addEventListener('focusout',e=>{if(e.target.matches?.('input')){e.target.classList.remove('mal');setTimeout(pinta)}});
addEventListener('hashchange',()=>{pinta();const y=document.querySelector('.barra');const t=$('mar').getBoundingClientRect().bottom+scrollY;if(scrollY>t)scrollTo(0,t);document.querySelector('nav [aria-current]')?.scrollIntoView({block:'nearest',inline:'center'})});
let an=0;const ro=new ResizeObserver(()=>{if(an!==innerWidth){an=innerWidth;pinta()}});ro.observe(document.body);
document.querySelectorAll('details').forEach(d=>d.addEventListener('toggle',()=>pinta()));
const pon=d=>{if(d&&BUQUES[d.b]&&['echo','sirius'].every(b=>d.p?.[b]?.length===BUQUES[b].t.length))S={...NUEVO(),...d,sel:null};pinta()};
const local=()=>{if(SOLO)return{...NUEVO(),b:SOLO};try{return JSON.parse(localStorage.getItem('simulador-calados'))}catch{return null}};
const hot=window.claude?.hot;hot?.snapshot?.(()=>S);if(hot?.ready)hot.ready(d=>pon(d&&d.b?d:local()));else pon(hot?.data??local());
}
