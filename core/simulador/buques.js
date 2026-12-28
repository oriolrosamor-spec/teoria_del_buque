/* Buques: capacidades y centros de gravedad copiados de las láminas del libro (Echo, p. 278; Sirius, pp. 285 y 286).
   Convenio del libro: ⊗G + a popa, − a proa; ℄G + a estribor, − a babor.
   Tanque: [nombre, grupo, capacidad m³, peso t, KG, ⊗G, ℄G, momento de superficies libres t·m, contorno en perfil, contorno en planta]
   Contornos en píxeles del plano a 1400 de ancho: [x0,y0,x1,y1] rectángulo, o lista de más puntos. */
const mm=v=>v*8200/1000; // Echo: el libro da mm de pérdida de GM a 8.200 t; aquí se pasa a momento
const BUQUES={
echo:{n:'Echo',tipo:'Buque tipo «E»',E:110,M:17.3,P:8.9,Cv:5.8,Dv:8200,perfil:{f:'echo-perfil.webp',w:1400,h:441,y0:48,y1:346,pp:90,pr:1336,q:343},planta:{f:'echo-planta.webp',h:457},
 curvas:{f:'echo-curvas.webp',r:2400/1204},kn:{f:'echo-kn.webp',r:2048/960},
 rosca:[3050,6.45,9.5],
 t:[
 ['Tanque 11, babor','G',70,60,.6,20.7,-3.5,mm(40),[426,327,560,343]],
 ['Tanque 12, estribor','G',70,60,.6,20.7,3.5,mm(40),[426,327,560,343]],
 ['Tanque 13, babor','G',105,90,.75,34.4,-3,mm(30),[148,321,426,343]],
 ['Tanque 14, estribor','G',105,90,.75,34.4,3,mm(30),[148,321,426,343]],
 ['Tanque 15, babor','G',43,37,7.7,22.2,-1.5,mm(1.7),[426,236,482,265],[427,96,482,129]],
 ['Tanque 16, estribor','G',43,37,7.7,22.2,1.5,mm(1.7),[426,236,482,265],[427,129,482,164]],
 ['Lubricante','U',25,20,7.5,28.3,0,0],
 ['Tanque 7, babor','A',100,100,.6,7.8,-4,mm(9),[562,327,710,343]],
 ['Tanque 8, estribor','A',100,100,.6,7.8,4,mm(9),[562,327,710,343]],
 ['Tanque 9, babor','A',20,20,10.4,24,-5.1,mm(1.4),[427,204,450,236],[427,47,450,96]],
 ['Tanque 10, estribor','A',20,20,10.4,24,5.1,mm(1.4),[427,204,450,236],[427,164,450,210]],
 ['Provisiones y víveres','V',0,15,7.7,32.4,0,0],
 ['Tripulación y efectos','V',0,5,13,38.4,0,0],
 ['Bodega 1','C',1390,700,4.3,-32,0,0,[997,263.5,1185,256,1185,327,997,327],[997,254.5,1046,262,1095,272,1139,283.5,1182,298,1182,390,1139,405.5,1095,417,1046,426.5,997,433.5]],
 ['Bodega 2','C',1540,770,3.22,-18.4,0,0,[798,267.5,997,263.5,997,327,798,327],[798,249,910,250,954,251.5,997,254.5,997,433.5,954,437.5,901,440,798,439.5]],
 ['Bodega 3','C',2052,1026,3.41,12,0,0,[426,265.5,710,268,710,327,426,327],[426,254,454,250,493,248,710,248.5,710,440,507,441,463,440,426,435]],
 ['Entrepuente 1','C',920,460,7.4,-35,0,0,[997,232,1104,226,1185,224,1263,219.5,1263,253,1185,256,997,263.5],[997,47.5,1068,51.5,1126,58.5,1179,68.5,1223,78,1262,90,1262,166,1214,180,1165,190,1112,198,1060,204,997,207.5]],
 ['Entrepuente 2','C',1340,660,7.7,-13,0,0,[710,237,798,235.5,963,232.5,997,232,997,263.5,798,267.5,710,268],[710,47,997,48,997,208,710,210]],
 ['Entrepuente 3','C',1050,530,7.7,12.8,0,0,[482,236.5,710,237,710,268,482,266],[482,47,710,47,710,210,482,210]],
 ['Deep tank central, babor','C',350,175,3.65,-3.3,-3.2,mm(50),[710,268,798,327],[710,249,798,249,798,343,710,343]],
 ['Deep tank central, estribor','C',350,175,3.65,-3.3,3.2,mm(50),[710,268,798,327],[710,343,798,343,798,440,710,440]],
 ['Pique de proa','L',100,102.5,4.1,-50,0,mm(2.5),[1263,253,1350,246,1337,282,1328,315,1323,331,1313,341,1300,343,1263,343],[1262,313,1358,343,1262,375]],
 ['Deep tank de proa','L',360,369.3,3.97,-44.7,0,mm(30),[1185,256,1263,253,1263,343,1185,343],[1182,286,1262,313,1262,375,1182,402]],
 ['Pique de popa','L',40,41.04,5.23,51.5,0,mm(10),[90,224,148,226,148,343,122,343,121,300,117,293,110,289,90,281],[114,316,148,302,148,384,114,370]],
 ['Tanque 1, estribor','L',90,92.34,.65,-32.1,3.2,mm(45),[997,327,1185,343]],
 ['Tanque 2, babor','L',90,92.34,.65,-32.1,-3.2,mm(45),[997,327,1185,343]],
 ['Tanque 3, babor','L',130,133.38,.6,-16.4,-3.9,mm(110),[798,327,997,343]],
 ['Tanque 4, estribor','L',130,133.38,.6,-16.4,3.9,mm(110),[798,327,997,343]],
 ['Tanque 5, babor','L',60,61.56,.6,-3.3,-3.9,mm(50),[710,327,798,343]],
 ['Tanque 6, estribor','L',60,61.56,.6,-3.3,3.9,mm(50),[710,327,798,343]]]},
sirius:{n:'Sirius',tipo:'Buque de carga «Sirius»',E:50.9,M:9.5,P:5.35,Cv:4.2,Dv:1485.845,perfil:{f:'sirius-perfil.webp',w:1400,h:347,y0:12,y1:347,pp:103,pr:1350,q:330},planta:{f:'sirius-planta.webp',h:362},
 curvas:{f:'sirius-curvas.webp',r:1822/922},kn:{f:'sirius-kn.webp',r:1570/1109},
 rosca:[528.61,4.25,3.692],
 t:[
 ['Tanque 5, central','G',20.4,17.325,.4,9.5,0,20.91,[390,308,592,330],[401,151,609,239]],
 ['Tanque 6, babor','G',8.8,7.48,.59,15.8,-1.4,4.13,[290,304,375,304,375,316,340,316,340,328,290,328],[297,137,344,120,385,107,385,181,297,181]],
 ['Tanque 6, estribor','G',8.8,7.48,.59,15.8,1.4,4.13,[290,304,375,304,375,316,340,316,340,328,290,328],[297,213,385,213,385,284,335,272,297,256.5]],
 ['Tanque 7, central','G',.8,.68,.28,14.9,0,.14,[340,316,375,328],[352,183,385,211.5]],
 ['Tanque 10, babor','G',3.63,3.08,1.72,20.38,-2.35,2.94,[163,230,243,233,243,299,203,293,163,281.5],[171,117,211,107.5,252,99,252,156,171,156]],
 ['Tanque 10, estribor','G',3.63,3.08,1.72,20.38,2.35,2.94,[163,230,243,233,243,299,203,293,163,281.5],[171,236,252,236,252,291.5,211,283,171,272]],
 ['Tanque de uso diario','G',0,3.07,8.95,20.2,0,0],
 ['Tanque 8, babor','U',2.5,2.25,.57,18.25,-.9,.39,[243,304,290,328],[252,159.5,297,137.5,297,194,252,194]],
 ['Tanque 8, estribor','U',2.5,2.25,.57,18.25,.9,.39,[243,304,290,328],[252,194,297,194,297,256,252,236]],
 ['Tanque 9, central','A',2.12,2.12,.46,21,0,1.11,[174,306,243,328],[184,178,235,165,235,228,184,212]],
 ['Tanque 11, popa','A',10.2,10.2,3.48,23.32,0,32.76,[42,226,52,237,69,251,86,261.5,106,270,119,280,125,287,150,287,150,230],[48,194,54,178.5,64,165,79,152,114,136.5,155,121.5,155,270,114,257.5,79,242,64,227,54,210.5]],
 ['Tripulación y efectos','V',0,2,6.05,18.9,0,0],
 ['Víveres','V',0,2,5,21.6,0,0],
 ['Tanque de compensación','V',.5,.5,8.95,18.6,0,0],
 ['Bodega 1','C',632,399.61,1.96,-3.153,0,0,[563,251,1199,307]],
 ['Entrepuente 1','C',583,358.58,4.26,-5.465,0,0,[563,206.5,750,208,866,207.5,975,205,1052,201.5,1126,197,1199,190,1199,250,563,250]],
 ['Bodega 2, refrigerada','C',108.6,81.55,1.7,7.734,0,0,[390,251,563,307]],
 ['Entrepuente 2, refrigerado','C',97.74,54,4.49,10.15,0,0,[390,205.5,563,206.5,563,250,390,250]],
 ['Tanque 0, rasel de proa','L',32,32.82,4.8,-23.65,0,2.6,[1268,182,1367,172,1351,212,1333,249,1312,287,1299,309,1284,322,1268,330],[1298,160,1353,179,1363,187,1365.5,194,1363,202,1350,209,1298,231]],
 ['Tanque 1, central','L',49.3,50.55,3.45,-20.73,0,15.63,[1199,190,1268,184,1268,330,1199,330],[1228,133,1298,160,1298,232,1228,255]],
 ['Tanque 2, babor','L',17.15,17.61,.41,-14.35,-.95,14.11,[986,308,1199,330],[1011,113,1086,131,1157,153.5,1228,180,1228,194,1011,194]],
 ['Tanque 2, estribor','L',17.15,17.61,.41,-14.35,.95,14.11,[986,308,1199,330],[1011,194,1228,194,1228,209.5,1165,235,1095,259.5,1011,279]],
 ['Tanque 3, babor','L',17.9,18.31,.42,-5.93,-2.6,10.49,[784,308,986,330],[805,86.5,883,93,945,101,1011,112,1011,151,805,151]],
 ['Tanque 3, estribor','L',17.9,18.31,.42,-5.93,2.6,10.49,[784,308,986,330],[805,239,1011,239,1011,279,945,291,879,299.5,805,303.5]],
 ['Tanque 3, central','L',21,21.53,.4,-6.65,0,25.23,[784,308,986,330],[805,151,1011,239]],
 ['Tanque 4, babor','L',18.75,19.26,.41,.94,-2.6,18.9,[592,308,784,330],[609,86.5,805,86,805,151,609,151]],
 ['Tanque 4, estribor','L',18.75,19.26,.41,.94,2.6,18.9,[592,308,784,330],[609,239,805,304]],
 ['Tanque 4, central','L',21,21.53,.4,1.42,0,25.23,[592,308,784,330],[609,151,805,239]],
 ['Tanque 5, babor','L',12.7,13.04,.42,9.13,-2.6,20.74,[390,308,592,330],[402,117,440,107,485,97,529,91,573,88,609,86.5,609,151,402,151]],
 ['Tanque 5, estribor','L',12.7,13.04,.42,9.13,2.6,20.74,[390,308,592,330],[402,239,609,239,609,304,529,302,485,297.5,440,288.5,402,278.5]]]}
};
const GRUPOS={G:['Combustible','#3F3F46'],U:['Lubricante','#8A8580'],A:['Agua dulce','#22A7D0'],V:['Tripulación y consumos','#64748B'],C:['Carga','#CF5C3C'],L:['Agua de lastre','#1D4ED8']};
/* Un color por magnitud: el mismo en los capítulos, las tablas y el simulador */
const COL={agua:'#0369A1',carena:'#0F766E',g:'#B45309',m:'#6D28D9',gz:'#8B1E24',t:'#0F172A',s:'#475569'};
const MAG={ // clave: [símbolo, nombre, unidad, decimales, color, escala en la lámina {echo,sirius} por cm, origen cm]
 D:['D','Desplazamiento','t',0,COL.carena,{echo:200,sirius:20}],
 V:['V','Volumen de carena','m³',0,COL.carena,{echo:200,sirius:20}],
 Tc:['Tc','Toneladas por centímetro','t/cm',2,COL.agua,{echo:1,sirius:.1}],
 Mu:['Mu','Momento de asiento unitario','t·m/cm',2,COL.m,{echo:5,sirius:.5}],
 KC:['KC','Altura del centro de carena','m',3,COL.carena,{echo:.25,sirius:.1}],
 KM:['KM','Altura del metacentro transversal','m',3,COL.m,{echo:.25,sirius:.4}],
 KML:['KM<sub>L</sub>','Altura del metacentro longitudinal','m',1,COL.m,{echo:6,sirius:10}],
 XC:['⊗C','Centro de carena desde la maestra','m',2,COL.carena,{echo:.25,sirius:.2},{echo:35,sirius:90}],
 XF:['⊗F','Centro de flotación desde la maestra','m',2,COL.agua,{echo:.25,sirius:.2},{echo:35,sirius:90}],
 SF:['Sf','Superficie de flotación','m²',0,COL.agua,{echo:100,sirius:15}],
 Sm:['Sm','Superficie sumergida de la maestra','m²',1,COL.agua,{echo:5,sirius:2.5}]};
const colT=t=>t[0].startsWith('Entrepuente')?'#F2B84B':GRUPOS[t[1]][1]; // los entrepuentes, aparte de las bodegas
/* Un color propio por curva. Kb, Ks, Km y Kp solo están en la lámina del Echo */
const CURVA={'D': '#0F766E', 'V': '#65A30D', 'Tc': '#0369A1', 'SF': '#0891B2', 'Mu': '#6D28D9', 'KC': '#B45309', 'KM': '#DB2777', 'KML': '#9F1239', 'XC': '#DC2626', 'XF': '#2563EB', 'Sm': '#713F12', 'Kb': '#475569', 'Kp': '#C026D3', 'Ks': '#059669', 'Km': '#EA580C', 'Corr': '#92400E'};
const COEF={Kb:['Coeficiente de bloque','bloque'],Kp:['Coeficiente prismático','pris'],Ks:['Coeficiente de la flotación','flot'],Km:['Coeficiente de la maestra','maestra']};
const ALIAS={D:'toneladas peso delta',V:'volumen nabla',Tc:'toneladas por centimetro inmersion',SF:'area superficie flotacion af',Mu:'momento unitario asiento',KC:'centro de carena vertical altura kb',KM:'metacentro transversal kmt altura',KML:'metacentro longitudinal cml radio',XC:'centro de carena longitudinal xc lcb',XF:'centro de flotacion longitudinal xf lcf',Sm:'seccion maestra area cuaderna',Kb:'bloque cb delta afinamiento',Kp:'prismatico cp fi afinamiento',Ks:'superficial flotacion cwp alfa afinamiento',Km:'maestra cm beta afinamiento',Corr:'correccion asiento sumar restar'};
