/* Cálculo: una sola condición del buque para todas las herramientas. Sin nada de pantalla. */
const rad=Math.PI/180;
function interp(X,Y,x){const n=X.length;let i=1;while(i<n-1&&X[i]<x)i++;const t=(x-X[i-1])/(X[i]-X[i-1]);return Y[i-1]+t*(Y[i]-Y[i-1])}
/* Interpolación cúbica monótona (PCHIP), la misma que usa la app. Fuera de la tabla sigue recta */
const PEN=new WeakMap();
function pendientes(X,Y){let d=PEN.get(Y);if(d)return d;const n=X.length,h=[],m=[];for(let i=0;i<n-1;i++){h.push(X[i+1]-X[i]);m.push((Y[i+1]-Y[i])/h[i])}d=Array(n).fill(0);
  for(let i=1;i<n-1;i++)if(m[i-1]*m[i]>0){const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];d[i]=(a+b)/(a/m[i-1]+b/m[i])}
  const ex=(h0,h1,m0,m1)=>{let v=((2*h0+h1)*m0-h0*m1)/(h0+h1);if(v*m0<=0)v=0;else if(m0*m1<=0&&Math.abs(v)>3*Math.abs(m0))v=3*m0;return v};d[0]=ex(h[0],h[1],m[0],m[1]);d[n-1]=ex(h[n-2],h[n-3],m[n-2],m[n-3]);PEN.set(Y,d);return d}
function suave(X,Y,x){const n=X.length;if(x<X[0]||x>X[n-1])return interp(X,Y,x);let i=1;while(i<n-1&&X[i]<x)i++;const d=pendientes(X,Y),h=X[i]-X[i-1],t=(x-X[i-1])/h,u=1-t;return u*u*(1+2*t)*Y[i-1]+t*t*(3-2*t)*Y[i]+h*t*u*(u*d[i-1]-t*d[i])}
function raiz(f,a,z){let s=f(a);if(s===0)return a;for(let i=0;i<60;i++){const m=(a+z)/2,v=f(m);if(v*s>0)a=m;else z=m}return(a+z)/2}
/* Hidrostáticas a un calado y una densidad. D, Tc y Mu dependen del agua; lo demás es geometría */
function hidro(b,C,dens=1.025){
  const h=TABLAS[b].h,B=BUQUES[b],r={C};for(const k in h)if(k!='C')r[k]=suave(h.C,h[k],C);
  r.D=r.V*dens;r.Tc*=dens/1.025;r.Mu*=dens/1.025;
  r.fuera=C<h.C[0]-1e-6||C>h.C.at(-1)+1e-6;
  r.bloque=r.V/(B.E*B.M*C);r.flot=r.SF/(B.E*B.M);r.maestra=r.Sm/(B.M*C);r.pris=r.V/(r.Sm*B.E);return r}
const calado=(b,D,dens=1.025)=>{const{V,C}=TABLAS[b].h,v=D/dens;if(v<=V[0]||v>=V.at(-1))return interp(V,C,v);let i=1;while(V[i]<v)i++;return raiz(q=>suave(C,V,q)-v,C[i-1],C[i])};
/* Spline cúbico de KN(θ) a un desplazamiento: sale del origen con pendiente KM y es natural al final */
function curvaKN(b,D,KM){
  const k=TABLAS[b].kn,x=[0,...k.a.map(a=>a*rad)],y=[0,...k.v.map(v=>interp(k.D,v,D))],n=x.length,h=[],A=[],d=[];
  for(let i=0;i<n-1;i++)h.push(x[i+1]-x[i]);
  A.push([0,2*h[0],h[0]]);d.push(6*((y[1]-y[0])/h[0]-KM));
  for(let i=1;i<n-1;i++){A.push([h[i-1],2*(h[i-1]+h[i]),h[i]]);d.push(6*((y[i+1]-y[i])/h[i]-(y[i]-y[i-1])/h[i-1]))}
  A.push([0,1,0]);d.push(0);
  for(let i=1;i<n;i++){const w=A[i][0]/A[i-1][1];A[i][1]-=w*A[i-1][2];d[i]-=w*d[i-1]}
  const m=Array(n);m[n-1]=d[n-1]/A[n-1][1];for(let i=n-2;i>=0;i--)m[i]=(d[i]-A[i][2]*m[i+1])/A[i][1];
  const f=g=>{const t=g*rad;let i=0;while(i<n-2&&t>x[i+1])i++;const a=x[i+1]-t,c=t-x[i],H=h[i];
    return m[i]*a**3/(6*H)+m[i+1]*c**3/(6*H)+(y[i]/H-m[i]*H/6)*a+(y[i+1]/H-m[i+1]*H/6)*c};
  f.max=k.a.at(-1);f.fuera=D<k.D[0]-60||D>k.D.at(-1)+60;return f}
/* Un tanque a medio llenar. Los que tienen curvas de sonda en el libro usan su centro de gravedad y su inercia reales; los demás, los del tanque lleno */
const sonda=(b,i)=>{const m=/^Tanque (\d+), (babor|estribor|popa)$/.exec(BUQUES[b].t[i]?.[0]||'');return m&&TABLAS[b].son?.[m[1]]||null};
const alturaSonda=(s,v)=>{const{h,V}=s;if(v<=0)return h[0];if(v>=V.at(-1))return h.at(-1);let i=1;while(V[i]<v)i++;return raiz(q=>suave(h,V,q)-v,h[i-1],h[i])};
/* Tanques exceptuados de la corrección por superficies libres, porque su momento a 30° no llega a D mínimo/100 (pp. 286 y 287). El libro solo da la tabla del Sirius */
const exceptuado=(b,i)=>b=='sirius'&&/^Tanque ((0|6|7|8|9|10|11),|5, (babor|estribor))/.test(BUQUES[b].t[i][0]);
function tanque(b,i,p){const t=BUQUES[b].t[i],s=sonda(b,i),l=exceptuado(b,i)?0:p/t[3];if(!s)return{KG:t[4],XG:t[5],YG:t[6],SL:l>.02&&l<.98?t[7]:0};
  const g=t[3]/t[2],h=alturaSonda(s,p/g),f=k=>suave(s.h,s[k],h);return{h,V:p/g,g,I:f('I'),KG:f('KG'),XG:Math.sign(t[5])*f('XG'),YG:s.YG?Math.sign(t[6])*f('YG'):t[6],SL:l>.02&&l<.98?f('I')*g:0}}
/* Suma de pesos */
function carga(b,pesos,extra){
  const B=BUQUES[b],f=[[B.rosca[0],B.rosca[1],B.rosca[2],0,0],...B.t.map((t,i)=>{const p=pesos[i]||0,q=tanque(b,i,p);return[p,q.KG,q.XG,q.YG,q.SL]})];
  if(extra&&+extra.p)f.push([+extra.p,+extra.kg||0,+extra.xg||0,+extra.yg||0,0]);
  const s=f.reduce((s,[p,z,x,y,l])=>[s[0]+p,s[1]+p*z,s[2]+p*x,s[3]+p*y,s[4]+l],[0,0,0,0,0]);
  return{D:s[0],Mz:s[1],Mx:s[2],My:s[3],SL:s[4],KG:s[1]/s[0],XG:s[2]/s[0],YG:s[3]/s[0]}}
/* La condición completa */
function condicion(S){
  const b=S.b,B=BUQUES[b],w=carga(b,S.p[b],S.x[b]),c={b,B,w,src:S.src,dens:S.dens,av:[]},T=TABLAS[b].h;
  if(S.src=='carga'){c.D=w.D;c.Cm=calado(b,c.D,S.dens);c.h=hidro(b,c.Cm,S.dens);c.XG=w.XG;c.A=c.D*(c.XG-c.h.XC)/c.h.Mu/100;c.CA=c.A*c.h.XF/B.E;c.Cpm=c.Cm-c.CA;c.Cpp=c.Cpm+c.A/2;c.Cpr=c.Cpm-c.A/2}
  else{c.Cpp=S.c[b].pp;c.Cpr=S.c[b].pr;c.A=c.Cpp-c.Cpr;c.Cpm=(c.Cpp+c.Cpr)/2;c.CA=c.A*hidro(b,c.Cpm,S.dens).XF/B.E;c.Cm=c.Cpm+c.CA;c.h=hidro(b,c.Cm,S.dens);c.D=c.h.D;c.XG=c.h.XC+c.A*100*c.h.Mu/c.D}
  c.KG=w.KG;c.YG=w.YG;c.SL=w.SL;c.GGv=c.SL/c.D;c.KGc=c.KG+c.GGv;c.GMs=c.h.KM-c.KG;c.GM=c.h.KM-c.KGc;c.GML=c.h.KML-c.KG;
  Object.assign(c,estabilidad(b,c.D,c.h.KM,c.KGc,Math.abs(c.YG)<5e-5?0:Math.abs(c.YG)));
  c.lado=c.YG>0?'estribor':'babor';c.PM=c.D-B.rosca[0];c.resto=B.Dv-c.D;
  if(c.Cm<T.C[0]||c.Cm>T.C.at(-1))c.av.push(`El calado medio (${n2(c.Cm)} m) se sale de las tablas, que van de ${n2(T.C[0])} a ${n2(T.C.at(-1))} m. Los números siguientes están extrapolados.`);
  if(c.kn.fuera)c.av.push('El desplazamiento se sale de las curvas KN del libro: la curva GZ no es fiable.');
  if(c.D/S.dens*1.025>B.Dv+.5)c.av.push(`El buque pasa del calado de verano (${n2(B.Cv)} m): sobran ${n0(c.D/S.dens*1.025-B.Dv)} t.`);
  if(c.Cpr<0||c.Cpp<0)c.av.push('Uno de los calados sale negativo: con esta carga, la perpendicular queda fuera del agua.');
  if(c.te==null)c.av.push('No hay ángulo de equilibrio: con esta carga el buque zozobra.');else if(c.GM<0)c.av.push(`GM negativo: el buque no se aguanta adrizado y cae hasta ${n1(c.te)}°.`);
  return c}
function estabilidad(b,D,KM,KG,y){
  const kn=curvaKN(b,D,KM),gz=t=>kn(t)-KG*Math.sin(t*rad)-y*Math.cos(t*rad),r={kn,gz,te:null,tv:null,gmax:-9,tmax:0,gm30:-9},M=kn.max;
  let q=gz(.02);if(q>=0&&y==0)r.te=0;
  for(let t=.1;t<=M+1e-9;t+=.1){const v=gz(t);if(r.te==null&&q<0&&v>=0)r.te=t-.1*v/(v-q);if(r.te!=null&&r.tv==null&&q>0&&v<=0&&t>r.te+.3)r.tv=t-.1*v/(v-q);if(v>r.gmax){r.gmax=v;r.tmax=t}if(t>29.95&&v>r.gm30)r.gm30=v;q=v}
  const [Di,I]=TABLAS[b].inu;r.tf=interp(Di,I,Math.min(Di.at(-1),Math.max(Di[0],D)));
  r.area=(a,z)=>{let s=0;const n=Math.max(1,Math.round((z-a)*5));for(let i=0;i<=n;i++)s+=Math.max(0,gz(a+(z-a)*i/n))*(i&&i<n?1:.5);return z>a?s*(z-a)/n*rad:0};return r}
const n0=v=>v.toLocaleString('es-ES',{maximumFractionDigits:0,useGrouping:'always'}).replace('-','−'),nd=(v,d)=>!isFinite(v)?'—':((+v.toFixed(d)||0).toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d,useGrouping:'always'})).replace('-','−'),n1=v=>nd(v,1),n2=v=>nd(v,2),n3=v=>nd(v,3),sg=(v,d)=>(+v.toFixed(d)>0?'+':'')+nd(v,d);
function criterios(c){const l=Math.min(40,c.tf),a=c.area,k=[];
  const f=(t,v,m,u,d,ok=v>=m)=>({t,v:nd(v,d)+(u=='°'?'':' ')+u,m,ok});
  return{l,imo:[f('GM corregido ≥ 0,150 m',c.GM,.15,'m',3),f('GZ ≥ 0,200 m a 30° o más',c.gm30,.2,'m',3),f('GZ máximo a 25° o más (mejor, más de 30°)',c.tmax,25,'°',1),f('Área de 0° a 30° ≥ 0,055 m·rad',a(0,30),.055,'m·rad',3),f(`Área de 0° a ${n1(l)}° ≥ 0,090 m·rad`,a(0,l),.09,'m·rad',3),f(`Área de 30° a ${n1(l)}° ≥ 0,030 m·rad`,a(30,l),.03,'m·rad',3)],
  rahola:[f('GZ a 20° ≥ 0,140 m',c.gz(20),.14,'m',3),f('GZ a 30° ≥ 0,200 m',c.gz(30),.2,'m',3),f('GZ a 40° ≥ 0,200 m',c.gz(40),.2,'m',3),f('GZ máximo entre 30° y 40°',c.tmax,30,'°',1,c.tmax>=30&&c.tmax<=40),f(`Brazo dinámico a ${n1(l)}° ≥ 0,080 m·rad`,a(0,l),.08,'m·rad',3)]}}
