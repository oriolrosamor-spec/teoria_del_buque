/* Qué hace cada herramienta y dónde está */
const INV=[
['Disposición general','Zonas sensibles sobre el plano del Echo y tabla de capacidades con filtro.','Planos','planos'],
['Plano de formas','Cuadernas, líneas de agua y zonas sobre la lámina del Echo.','Planos','planos'],
['Curvas del Echo en A3','Lámina con lupa, regla de calados y nombre de cada curva.','Tablas, en una lámina nueva que se acerca como un mapa, y con el escaneo a un toque','tablas'],
['Buscador de tablas hidrostáticas','De un calado, el valor de la curva y los centímetros de regla. Al buscar o pinchar una curva, se enciende con su color.','Tablas, para los dos buques y también al revés: del valor al calado','tablas'],
['Ábaco interactivo','Curvas normalizadas con cursor y once parámetros.','Tablas','tablas'],
['Simulador de calados y asientos','De los calados de popa y proa, asiento, corrección, calado medio y desplazamiento.','Calados, y manda sobre todo lo demás si lo eliges','calados'],
['Condición de carga y calados finales','Tabla de tanques, momentos, superficies libres, calados y GM.','Carga','carga'],
['Plano de tanques en colores','Nivel de cada tanque sobre el perfil y la planta.','Arriba, siempre a la vista, y en Carga','carga'],
['Vista de la escora','La sección con el buque escorado.','Estabilidad, con cursor de escora','estabilidad'],
['Curva GZ y criterio IMO','Curva con KN y tabla de cumple o no cumple.','Estabilidad, con el criterio de Rahola al lado','estabilidad'],
['Disco de Plimsoll','Marcas de verano, tropical, invierno, dulce y Atlántico Norte.','Río y mar, con la flotación actual','rio'],
['Permiso de río: río a mar y mar a río','Calado de salida y de llegada con consumos y densidad.','Río y mar, con los dos resultados','rio'],
['Formulario por temas','Veintisiete resolvedores.','Formulario, relleno con tu buque y con buscador','formulario'],
['Ficha en Excel y «PDF»','Descarga de los datos del buque.','Informe, con la condición actual lista para copiar','informe'],
['Avisos','Salirse de las tablas, pasar del calado de verano o quedarse sin equilibrio.','Debajo del buque, en todas las secciones','carga']];
const FUENTES=[
['Capacidades y centros de gravedad del Echo','p. 278','Se lee perfectamente','Definitivo, salvo ℄G de los deep tanks centrales (±3,20 m), que la lámina deja en blanco'],
['Capacidades y superficies libres del Sirius','pp. 285 a 287','Se lee perfectamente','Definitivo'],
['Escoras de inundación del Sirius','p. 288','Se lee perfectamente','Definitivo'],
['Curvas hidrostáticas del Echo','escaneo A3 de la app','Se lee bien','Provisional: leído con el ordenador, con unos 30 t de margen en el desplazamiento'],
['Curvas KN e inundación del Echo','p. 283','Se lee, con poca resolución','Provisional: margen de 1 a 2 cm. Pendiente de escaneo'],
['Curvas KN del Sirius','p. 280','Se lee, con poca resolución','Provisional. Pendiente de escaneo'],
['Curvas hidrostáticas del Sirius','p. 279','Casi ilegible','Provisional. Pendiente de escaneo: las escalas de ⊗C y ⊗F (0,2 m por cm) no se leen y el KM longitudinal por encima de 4 m está estimado'],
['Plano de formas del Echo','escaneo A3 de la app','Se lee bien','El rótulo pone 6,15 m de puntal a la cubierta superior; las demás láminas, 8,90. Por comprobar en el original']];
