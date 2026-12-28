{
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
var num=window.num=s=>{s=String(s).trim().replace('−','-').replace(/\s/g,'');if(s.includes(','))s=s.replace(/\./g,'').replace(',','.');return s===''?NaN:+s};
const ver=v=>String(+(+v).toFixed(4)).replace('.',','); // número para una casilla
const SEC=[['carga','Carga'],['calados','Calados'],['estabilidad','Estabilidad'],['tablas','Tablas'],['planos','Planos'],['rio','Río y mar'],['formulario','Formulario'],['informe','Informe'],['cambios','Datos y colores']];
const PRE={rosca:['En rosca',()=>0],lastre:['En lastre',t=>t[1]=='C'?0:1],verano:['Plena carga, verano',t=>t[1]=='L'?0:1],llegada:['Llegada, consumos al 10 %',t=>t[1]=='L'?0:t[1]=='C'?1:t[1]=='V'&&t[0].startsWith('Trip')?1:.1]};
const lleno=(b,k)=>BUQUES[b].t.map(t=>+(t[3]*PRE[k][1](t)).toFixed(3));
const NUEVO=()=>({b:'echo',src:'carga',dens:1.025,p:{echo:lleno('echo','verano'),sirius:lleno('sirius','verano')},x:{echo:{},sirius:{}},c:{echo:{pp:6,pr:5.5},sirius:{pp:4.2,pr:3.9}},te:20,tc:null,paso:.1,off:['Sm','SF','KML'],cv:['D'],cn:'D',bk:'D',bv:null,cap:'',cu:10,la:7,r:{},f:{},ft:'1',fb:'',sel:null,z:{}});
let S=NUEVO(),antes=[],c;
const guarda=()=>{try{localStorage.setItem('simulador-calados',JSON.stringify(S))}catch{}};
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
  const B=c.B,P=B.perfil,w=$('mar').clientWidth,k=1440/Math.min(w,1400),fs=Math.min(40,13.5*k),pie=fs*3.1,y0=P.y0,H=P.y1-y0+pie,sc=(P.pr-P.pp)/B.E,xm=(P.pp+P.pr)/2,Y=z=>P.q-z*sc;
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
function lista(){const B=c.B,e=$('lista');
  if(e._b!==c.b){e._b=c.b;let g='';e.innerHTML=B.t.map((t,i)=>{let h='';if(t[1]!=g){g=t[1];h=`<div class="gr"><span style="color:${GRUPOS[g][1]}">${GRUPOS[g][0]}</span><span id="g-${g}"></span></div>`}
    return h+`<div class="tq" id="q${i}"><span>${t[0]}<small>KG ${n2(t[4])} · ⊗G ${sg(t[5],2)}${t[6]?' · ℄G '+sg(t[6],2):''}</small></span><input type="range" id="t${i}" min="0" max="100" step="1" aria-label="Llenado de ${t[0]}" style="accent-color:${colT(t)}"><input id="n${i}" inputmode="decimal" autocomplete="off" aria-label="Toneladas en ${t[0]}"></div>`}).join('');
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
  v.innerHTML=`<defs><clipPath id="cz"><rect x="${x0}" y="${y0-6}" width="${x1-x0}" height="${y1-y0+6}"/></clipPath></defs>${g.join('')}<g clip-path="url(#cz)"><polygon points="${X(0)},${F1(Y(0))} ${ar.join(' ')} ${F1(X(l))},${F1(Y(0))}" fill="#8B1E24" opacity=".12"/>${gmL}<polyline points="${pa.join(' ')}" fill="none" stroke="#8B1E24" stroke-width="3"/></g>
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
  const ys=[];K.filter(k=>!S.off.includes(k)).forEach((k,n)=>{const a=Math.min(...T[k]),z=Math.max(...T[k]),X=q=>x0+6+(x1-x0-40)*(q-a)/(z-a);g.push(`<polyline fill="none" stroke="${CURVA[k]}" stroke-width="2.2" points="${T.C.map((q,i)=>F1(X(T[k][i]))+','+F1(Y(q))).join(' ')}"/>`);
    const i=Math.round((n+1.5)/(K.length+2)*(T.C.length-1)),x=X(T[k][i]),y=Y(T.C[i]);lab.push(`<text x="${F1(x+5)}" y="${F1(y+4)}" fill="${CURVA[k]}" style="paint-order:stroke;stroke:#fff;stroke-width:5px">${MAG[k][0].replace(/<.*?>/g,'')}</text>`);if(C>=A&&C<=Z)lab.push(`<circle cx="${F1(X(interp(T.C,T[k],C)))}" cy="${F1(Y(C))}" r="4.5" fill="${CURVA[k]}" stroke="#fff" stroke-width="1.5"/>`)});
  if(C>=A&&C<=Z)g.push(`<line x1="${x0}" x2="${x1}" y1="${F1(Y(C))}" y2="${F1(Y(C))}" stroke="#0369A1" stroke-width="2"/>`);v.innerHTML=g.join('')+lab.join('');
  /* buscador inverso */
  if($('busca')._b!==1){$('busca')._b=1;$('busca').innerHTML=`<label>Curva<select id="bk">${K.map(k=>`<option value="${k}">${MAG[k][0].replace(/<.*?>/g,'')}, ${MAG[k][1].toLowerCase()}</option>`).join('')}</select></label><label>Valor<input id="bv" inputmode="decimal" autocomplete="off"></label>`;$('bk').onchange=e=>{S.bk=e.target.value;S.bv=null;pinta()};alEscribir.bv=q=>S.bv=isFinite(q)?q:null}
  const m=MAG[S.bk];$('bk').value=S.bk;const val=S.bv??h[S.bk];if(document.activeElement!==$('bv'))$('bv').value=ver(+val.toFixed(m[3]+1));
  const dn=['D','Tc','Mu'].includes(S.bk)?S.dens/1.025:1,vv=val/dn,sol=[];T.C.forEach((q,i)=>{if(!i)return;const a=T[S.bk][i-1],z=T[S.bk][i];if((a-vv)*(z-vv)<=0&&a!=z&&(z!=vv||i==T.C.length-1))sol.push(T.C[i-1]+(vv-a)/(z-a)*(q-T.C[i-1]))});
  const rg=T[S.bk].map(q=>q*dn);pone('r-busca',sol.length?kv(sol.map((q,i)=>[(sol.length>1?`Calado ${i+1} de ${sol.length}`:'Calado')+` con ${m[0]} = ${nd(val,m[3])} ${m[2]}`,n3(q)+' m',COL.agua,1])):`<p class="nota">Ese valor no aparece en la curva, que va de ${nd(Math.min(...rg),m[3])} a ${nd(Math.max(...rg),m[3])} ${m[2]}.</p>`);
  segm('paso',[[.01,'cada 1 cm'],[.05,'cada 5 cm'],[.1,'cada 10 cm']],S.paso);
  const n=30,p=S.paso,i0=Math.round(C/p),ks=['D','Tc','Mu','KC','KM','KML','XC','XF'],cab=`<tr><th>Calado</th>${ks.map(k=>`<th style="color:${CURVA[k]}">${MAG[k][0]}</th>`).join('')}</tr>`;let f='';
  for(let i=i0-n;i<=i0+n;i++){const q=i*p;if(q<A-1e-9||q>Z+1e-9)continue;const e=hidro(b,q,S.dens);f+=`<tr${i==i0?' class="on"':''}><td><b>${n2(q)}</b></td>${ks.map(k=>`<td>${nd(e[k],MAG[k][3])}</td>`).join('')}</tr>`}
  const L=$('r-larga'),k0=[b,i0,p].join();pone('r-larga',`<table>${cab}${f}</table>`);if(L._k!==k0){L._k=k0;const o=L.querySelector('.on');if(o)L.scrollTop=o.offsetTop-L.clientHeight/2}
  buscaCurvas();lamina('cu');etiqueta()}

/* buscador de curvas: cada una con su color, desde el nombre o desde la propia lámina */
const CLAVE={KMT:'KM',CML:'KML',C:'XC',F:'XF'},trazo=()=>Object.entries(TABLAS[c.b].tr).map(([k,p])=>[CLAVE[k]||k,p,k]);
const llano=x=>x.replace(/<.*?>/g,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const datoCurva=(k,o)=>{const C=TC(),h=hidro(c.b,C,S.dens);if(k=='Corr'){const v=Math.abs(h.Tc*h.XF/c.B.E);return{s:'Corr',n:NOTAS.Corr[0],v:n3(v),u:'t por cm',cm:v*1.025/S.dens/.05}}if(COEF[k])return{s:k,n:COEF[k][0],v:n3(h[COEF[k][1]]),u:'',cm:h[COEF[k][1]]/.02};const m=MAG[k];
  if(o=='CML')return{s:'CML',n:'Radio metacéntrico longitudinal',v:n1(h.KML-h.KC),u:'m',cm:(h.KML-h.KC)/6};
  const g=m[6],u=['D','Tc','Mu'].includes(k)?h[k]*1.025/S.dens:h[k];return{s:m[0],n:m[1],v:g?sg(h[k],m[3]):nd(h[k],m[3]),u:m[2],cm:g?g[c.b]-h[k]/m[5][c.b]:u/m[5][c.b]}};
const enciende=k=>{const on=S.cv.includes(k);S.cv=on?S.cv.filter(q=>q!=k):[...S.cv,k];S.cn=on?(S.cn==k?null:S.cn):k;pinta()};
/* la etiqueta explica la última curva encendida: junto a su punto en pantalla ancha, debajo de la lámina en el móvil */
function etiqueta(){const e=$('cu-et'),q=S.cv.includes(S.cn)&&trazo().find(a=>a[0]==S.cn);e.hidden=!q;if(!q)return;const[k,,o]=q,C=TC(),h=hidro(c.b,C,S.dens),d=datoCurva(k,o);
  pone('cu-et',etiquetaCurva(o=='CML'?'CML':k,d.s,(d.v+' '+d.u).trim(),CURVA[k],h.XC,h.XF));e.style.borderColor=CURVA[k];
  const L=$('l-cu'),v=L.querySelector('svg').getBoundingClientRect(),m=L.getBoundingClientRect();if(m.width<760){e.style.left=e.style.top='';return}
  const T=TABLAS[c.b].h.C,x=v.left-m.left+interp(T,q[1].slice(-T.length).map(a=>a[0]),C)*v.width,y=v.top-m.top+interp(T,q[1].slice(-T.length).map(a=>a[1]),C)*v.height,w=e.offsetWidth,z=e.offsetHeight;
  e.style.left=Math.max(8,Math.min(m.width-w-8,x>m.width/2?x-w-44:x+44))+'px';e.style.top=Math.max(8,Math.min(m.height-z-8,y+30))+'px'}
const halladas=()=>{const q=llano($('cq').value).trim(),L=trazo().sort((a,b)=>Object.keys(CURVA).indexOf(a[0])-Object.keys(CURVA).indexOf(b[0]));if(!q)return L;
  const p=([k,,o])=>{const d=datoCurva(k,o),x=llano(d.s);return x==q||k.toLowerCase()==q?0:x.startsWith(q)?1:llano(d.n+' '+ALIAS[k]).includes(q)?2:9};return L.map(l=>[p(l),l]).filter(l=>l[0]<9).sort((a,b)=>a[0]-b[0]).map(l=>l[1])};
function buscaCurvas(){const L=halladas(),on=trazo().filter(q=>S.cv.includes(q[0])).sort((a,b)=>S.cv.indexOf(a[0])-S.cv.indexOf(b[0]));
  pone('cu-k',(L.length?L.map(([k,,o])=>{const d=datoCurva(k,o),e=S.cv.includes(k);return`<button data-k="${k}" aria-pressed="${e}" title="${d.n}" style="border-color:${CURVA[k]};${e?'background:'+CURVA[k]:'color:'+CURVA[k]}">${d.s}</button>`}).join(''):'<span class="nota">Ninguna curva de esta lámina se llama así.</span>')+(on.length>1?'<button data-k="*">Apagar todas</button>':''));
  pone('r-cu',on.map(([k,,o])=>{const d=datoCurva(k,o);return`<div style="border-color:${CURVA[k]}">${d.s}<b style="color:${CURVA[k]}">${d.v} ${d.u}</b><small>${d.n}<br>${n1(d.cm)} cm en la lámina</small></div>`}).join(''))}
/* la curva más cercana al puntero, a menos de 14 px */
const cerca=(e,v)=>{const r=v.getBoundingClientRect(),X=e.clientX-r.left,Y=e.clientY-r.top;let m=14,g=null;for(const[k,p]of trazo())for(let i=1;i<p.length;i++){const ax=p[i-1][0]*r.width,ay=p[i-1][1]*r.height,dx=p[i][0]*r.width-ax,dy=p[i][1]*r.height-ay,t=Math.max(0,Math.min(1,((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy||1))),d=Math.hypot(X-ax-t*dx,Y-ay-t*dy);if(d<m){m=d;g=k}}return g};
$('l-cu').addEventListener('click',e=>{const v=$('l-cu').querySelector('svg'),k=v&&cerca(e,v);if(k)enciende(k)});
$('l-cu').addEventListener('pointermove',e=>{if(e.pointerType=='touch')return;const v=$('l-cu').querySelector('svg'),k=v&&cerca(e,v);if(!v)return;v.style.cursor=k?'pointer':'';v.querySelectorAll('.cv').forEach(p=>p.style.opacity=p.dataset.c==k||S.cv.includes(p.dataset.c)?'':0);const o=k&&trazo().find(q=>q[0]==k);$('l-cu').title=o?datoCurva(...[o[0],o[2]]).n:''});
$('l-cu').addEventListener('pointerleave',()=>$('l-cu').querySelectorAll('.cv').forEach(p=>p.style.opacity=S.cv.includes(p.dataset.c)?'':0));
$('l-cu').addEventListener('scroll',etiqueta);$('cu-et').addEventListener('click',e=>{if(e.target.closest('.et-x')){S.cn=null;pinta()}});
$('cq').addEventListener('input',()=>pinta());$('cq').addEventListener('keydown',e=>{if(e.key!='Enter')return;const k=halladas()[0]?.[0];if(k&&$('cq').value.trim()){if(!S.cv.includes(k))enciende(k)}});
const larga=()=>{const T=TABLAS[c.b].h,K=Object.keys(MAG),r=[['Calado',...K.map(k=>MAG[k][0].replace(/<.*?>/g,'')+' ('+MAG[k][2]+')')]];for(let i=Math.ceil(T.C[0]/S.paso-1e-9);i*S.paso<=T.C.at(-1)+1e-9;i++){const h=hidro(c.b,i*S.paso,S.dens);r.push([i*S.paso,...K.map(k=>h[k])].map(v=>String(+v.toFixed(3)).replace('.',',')))}return r.map(q=>q.join('\t')).join('\n')};

/* ---- láminas ---- */
function lamina(q){const e=$('l-'+q),B=c.B,T=TABLAS[c.b],z=S.z[q]||1;let f,r,s='';
  if(q=='cu'){f=B.curvas.f;r=B.curvas.r;const C=TC(),u=1e3/Math.max(200,(e.clientWidth||1000)*z),p=[],den=C>=T.h.C[0]&&C<=T.h.C.at(-1),xy=a=>F1(a[0]*1e3)+','+F1(a[1]*1e3/r);
    for(const[k,t,o]of trazo()){const on=S.cv.includes(k),q=t.map(xy).join(' ');s+=`<g class="cv" data-c="${k}"${on?'':' style="opacity:0"'}><polyline points="${q}" fill="none" stroke="#fff" stroke-width="${F1(7*u)}" opacity=".75"/><polyline points="${q}" fill="none" stroke="${CURVA[k]}" stroke-width="${F1(3.4*u)}" stroke-linecap="round"/></g>`;if(den)p.push([interp(T.h.C,t.map(a=>a[0]),C)*1e3,interp(T.h.C,t.map(a=>a[1]),C)*1e3/r,k,o,on])}
    p.sort((a,b)=>a[0]-b[0]);if(p.length)s+=`<polyline points="0,${F1(p[0][1])} ${p.map(a=>F1(a[0])+','+F1(a[1])).join(' ')} 1000,${F1(p.at(-1)[1])}" fill="none" stroke="#0369A1" stroke-width="${F1(1.4*u)}" opacity=".7"/>`;
    const pu=[];for(const[x,y,k,o,on]of p){if(!on){s+=`<circle cx="${F1(x)}" cy="${F1(y)}" r="${F1(2.5*u)}" fill="#64748B"/>`;continue}
      const d=datoCurva(k,o),tx=`${d.s.replace(/<.*?>/g,'')} ${d.v} ${d.u}`.trim(),w=tx.length*7.6*u,iz=x+w+9*u>1000,x0=iz?x-w-9*u:x+9*u;let yy=y-9*u;for(const n of[-9,21,-27,39,-45,57,-63,75]){yy=y+n*u;if(yy>14*u&&!pu.some(a=>x0<a[0]+a[2]&&a[0]<x0+w&&Math.abs(a[1]-yy)<17*u))break}pu.push([x0,yy,w]);
      s+=`<circle cx="${F1(x)}" cy="${F1(y)}" r="${F1(5.5*u)}" fill="${CURVA[k]}" stroke="#fff" stroke-width="${F1(1.6*u)}"/><text x="${F1(x0)}" y="${F1(yy)}" fill="${CURVA[k]}" style="font:700 ${F1(14*u)}px system-ui,sans-serif;paint-order:stroke;stroke:#fff;stroke-width:${F1(5*u)}px">${tx}</text>`}}
  if(q=='kn'){f=B.kn.f;r=B.kn.r;const D=c.D,k=T.kn;if(!c.kn.fuera){const p=T.tk.map(t=>[interp(k.D,t.map(a=>a[0]),D)*1e3,interp(k.D,t.map(a=>a[1]),D)*1e3/r]);s=`<line x1="${F1(p[0][0])}" x2="${F1(p[0][0])}" y1="${F1(1e3/r*.06)}" y2="${F1(1e3/r*.95)}" stroke="#0F766E" stroke-width="1.6"/>`+p.map(a=>`<circle cx="${F1(a[0])}" cy="${F1(a[1])}" r="4" fill="#8B1E24" stroke="#fff"/>`).join('')}}
  if(q=='fo'){f='echo-formas.webp';r=2;const x=(373.5+93.6*S.cu-140)/2.32,zl=Math.max(0,(S.la-.5)*15.385),yl=(555.9-zl-225)/2.32;s=`<line x1="${F1(x)}" x2="${F1(x)}" y1="25" y2="330" stroke="#B91C1C" stroke-width="2" opacity=".7"/><line x1="0" x2="1000" y1="${F1(yl)}" y2="${F1(yl+13)}" stroke="#0369A1" stroke-width="2" opacity=".7"/>`}
  const cl=f+z;if(e._f!==cl){e._f=cl;e.innerHTML=`<div style="width:${z*100}%"><img src="${f}" alt="Lámina original del libro" style="aspect-ratio:${r}"><svg viewBox="0 0 1000 ${1000/r}" preserveAspectRatio="none"></svg></div>`}e.querySelector('svg').innerHTML=s}
document.querySelectorAll('.zoom').forEach(e=>{const q=e.dataset.z;e.innerHTML='<button data-d="1.5">Acercar</button><button data-d="0">Entera</button>';e.onclick=v=>{const d=v.target.dataset.d;if(d==null)return;const L=$('l-'+q),a=S.z[q]||1;S.z[q]=+d?Math.min(6,a*d):1;const cx=(L.scrollLeft+L.clientWidth/2)/L.scrollWidth,cy=(L.scrollTop+L.clientHeight/2)/L.scrollHeight;pinta();L.scrollLeft=cx*L.scrollWidth-L.clientWidth/2;L.scrollTop=cy*L.scrollHeight-L.clientHeight/2}});

/* ---- planos ---- */
function planos(){const B=c.B,G=[...new Set(B.t.map(t=>t[1]))];segm('cap-k',[['','Todo'],...G.map(g=>[g,GRUPOS[g][0]])],S.cap);
  const f=[...(S.cap?[]:[['Buque en rosca','',0,B.rosca[0],B.rosca[1],B.rosca[2],0,0]]),...B.t.filter(t=>!S.cap||t[1]==S.cap)],n=(v,d)=>v?sg(v,d):'—';
  pone('r-cap',`<table><tr><th>Espacio</th><th>Capacidad<br>m³</th><th>Peso<br>t</th><th>KG<br>m</th><th>Momento vertical<br>t·m</th><th>⊗G<br>m</th><th>Momento longitudinal<br>t·m</th><th>℄G<br>m</th><th>Momento transversal<br>t·m</th><th>Superficie libre<br>t·m</th></tr>${f.map(t=>`<tr><td class="name">${t[0]}</td><td>${t[2]?n2(t[2]):'—'}</td><td>${n2(t[3])}</td><td>${n3(t[4])}</td><td>${n1(t[3]*t[4])}</td><td>${sg(t[5],3)}</td><td>${sg(t[3]*t[5],1)}</td><td>${n(t[6],3)}</td><td>${n(t[3]*t[6],1)}</td><td>${t[7]?n2(t[7]):'—'}</td></tr>`).join('')}</table>`);
  const e=c.b=='echo';$('formas').hidden=!e;$('sinformas').hidden=e;if(e){$('cu').value=S.cu;$('la').value=S.la;$('o-cu').textContent=S.cu+(S.cu==0?', perpendicular de popa':S.cu==20?', perpendicular de proa':S.cu==10?', maestra':`, a ${n1(S.cu*5.5)} m de popa`);$('o-la').textContent=`${S.la}, a ${n2(Math.max(0,S.la-.5)*5.8/6.5)} m`+(S.la==7?', verano':S.la==0?', plano base':'');lamina('fo')}}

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

/* ---- datos y colores (fijo) ---- */
$('colores').innerHTML=[['agua','Agua','Calados, flotación, F, Tc'],['carena','Carena','C, volumen, desplazamiento'],['g','Pesos','G, KG, ⊗G, ℄G, superficies libres'],['m','Metacentro','M, KM, GM, Mu'],['gz','Escora','GZ, par adrizante, ángulos']].map(([k,t,d])=>`<div style="background:${COL[k]}"><b>${t}</b>${d}</div>`).join('');
$('r-inv').innerHTML='<div class="cab"><b>Herramienta</b><b>Qué hace</b><b>Dónde está</b></div>'+INV.map(([g,h,a,s])=>`<div><b>${g}</b><span>${h}</span><span><a href="#${s}">${a}</a></span></div>`).join('');
$('r-fue').innerHTML='<div class="cab"><b>Dato</b><b>Fuente</b><b>Estado</b><b>Cómo se lee</b></div>'+FUENTES.map(([d,p,l,e])=>`<div><b>${d}</b><span>${p}</span><span>${e}</span><span>${l}</span></div>`).join('');

/* ---- todo junto ---- */
const PIN={carga(){lista();planta()},calados,estabilidad:estab,tablas,planos,rio,formulario,informe,cambios(){}};
// Dentro de la app el marco no tiene dirección propia: la sección se guarda aquí en vez de en la URL
const MARCO=location.protocol=='about:';let aqui='';const irA=h=>{if(MARCO){aqui=h;dispatchEvent(new Event('hashchange'))}else location.hash=h};
if(MARCO)document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a){e.preventDefault();irA(a.getAttribute('href').slice(1))}});
const sec=()=>{const h=MARCO?aqui:location.hash.slice(1);return PIN[h]?h:'carga'};
function pinta(){c=condicion(S);const s=sec();
  segm('s-buque',Object.keys(BUQUES).map(k=>[k,BUQUES[k].n]),S.b);segm('s-src',[['carga','Según la carga'],['calados','Según los calados leídos']],S.src);if(document.activeElement!==$('dens'))$('dens').value=ver(S.dens);
  pone('cifras',[['Desplazamiento',n0(c.D)+' t','carena'],['Calado de popa',n2(c.Cpp)+' m','agua'],['Calado de proa',n2(c.Cpr)+' m','agua'],['Asiento',sg(c.A,2)+' m','agua'],['GM corregido',n2(c.GM)+' m','m'],['Escora',c.te==null?'zozobra':n1(c.te)+'°','gz'],['GZ máximo',n2(c.gmax)+' m','gz']].map(q=>`<div><span>${q[0]}</span><b style="color:${COL[q[2]]}">${q[1]}</b></div>`).join(''));
  pone('nav',SEC.map(q=>`<a href="#${q[0]}"${q[0]==s?' aria-current="page"':''}>${q[1]}</a>`).join(''));pone('avisos',c.av.map(a=>`<p>${a}</p>`).join(''));
  SEC.forEach(q=>$('p-'+q[0]).classList.toggle('on',q[0]==s));mar();PIN[s]();guarda()}
toca('s-buque',k=>{S.b=k;S.sel=null;S.tc=null;S.bv=null;S.f={};pinta()});
toca('s-src',k=>{if(k=='calados'&&S.src=='carga')Object.assign(S.c[S.b],{pp:+c.Cpp.toFixed(3),pr:+c.Cpr.toFixed(3)});S.src=k;pinta()});
toca('v-mar',elige);toca('v-planta',elige);toca('paso',k=>{S.paso=+k;pinta()});toca('cap-k',k=>{S.cap=k;pinta()});toca('fo-k',k=>{S.ft=k;S.fb='';$('fb').value='';pinta()});
toca('cu-k',k=>{if(k=='*'){S.cv=[];S.cn=null;pinta()}else enciende(k)});toca('ab-k',k=>{S.off=S.off.includes(k)?S.off.filter(q=>q!=k):[...S.off,k];pinta()});
toca('pre',k=>{if(k=='x'){const a=antes.pop();ultimo='';if(a){const[b,p]=JSON.parse(a);S.b=b;S.p[b]=p}}else{ultimo='';antesDe('pre');ultimo='';S.p[S.b]=lleno(S.b,k);S.src='carga'}pinta()});
alEscribir.dens=v=>{if(v>=.95&&v<=1.1)S.dens=v};
const cal=(k,v)=>{if(S.src=='carga'){Object.assign(S.c[S.b],{pp:+c.Cpp.toFixed(3),pr:+c.Cpr.toFixed(3)});S.src='calados'}S.c[S.b][k]=v};
alEscribir.cpp=v=>{if(v>0)cal('pp',v)};alEscribir.cpr=v=>{if(v>0)cal('pr',v)};alEscribir.cmd=v=>{S.c[S.b].md=isFinite(v)?v:undefined};
for(const k of['p','kg','xg','yg'])alEscribir['x'+k]=v=>{S.x[S.b][k]=isFinite(v)?v:undefined;S.src='carga'};
alEscribir.te=v=>S.te=v;alEscribir.tc=v=>S.tc=v;$('tc-ir').onclick=()=>{S.tc=null;pinta()};alEscribir.cu=v=>S.cu=v;alEscribir.la=v=>S.la=v;
addEventListener('focusout',e=>{if(e.target.matches?.('input')){e.target.classList.remove('mal');setTimeout(pinta)}});
addEventListener('hashchange',()=>{pinta();const y=document.querySelector('.barra');const t=$('mar').getBoundingClientRect().bottom+scrollY;if(scrollY>t)scrollTo(0,t);document.querySelector('nav [aria-current]')?.scrollIntoView({block:'nearest',inline:'center'})});
let an=0;const ro=new ResizeObserver(()=>{if(an!==innerWidth){an=innerWidth;pinta()}});ro.observe(document.body);
document.querySelectorAll('details').forEach(d=>d.addEventListener('toggle',()=>pinta()));
const pon=d=>{if(d&&BUQUES[d.b]&&['echo','sirius'].every(b=>d.p?.[b]?.length===BUQUES[b].t.length))S={...NUEVO(),...d,sel:null};pinta()};
const local=()=>{try{return JSON.parse(localStorage.getItem('simulador-calados'))}catch{return null}};
const hot=window.claude?.hot;hot?.snapshot?.(()=>S);if(hot?.ready)hot.ready(d=>pon(d&&d.b?d:local()));else pon(hot?.data??local());
}
