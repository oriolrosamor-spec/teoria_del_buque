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
['Tanques según la sonda','Nuevo. De la altura de líquido, volumen, centro de gravedad e inercia de los tanques 2, 6, 10 y 11 del Sirius.','Planos, y se usa en la carga','planos'],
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
['Curvas hidrostáticas del Echo','lámina A3 escaneada','Se lee bien','Medidas sobre el escaneo. El desplazamiento se ajusta a las 8.200 t que el libro da para 5,80 m; en la lámina se leen hasta 37 t menos'],
['Curvas KN e inundación del Echo','p. 283, escaneada','Se lee bien','Medidas sobre el escaneo, con menos de 1 cm de margen'],
['Tanques 2, 6, 10 y 11 del Sirius según la sonda','p. 289, escaneada, y p. 290, del PDF','Se leen bien','A tanque lleno se ajustan a la tabla del libro, que se desvía como mucho un 2 %'],
['Curvas KN del Sirius','p. 280, escaneada','Se lee bien','Medidas sobre el escaneo, con menos de 1 cm de margen'],
['Curvas hidrostáticas del Sirius','p. 279, escaneada','Se lee bien','Medidas sobre el escaneo. ⊗C y ⊗F van a 0,1 m por cm'],
['Plano de formas del Echo','escaneo A3 de la app','Se lee bien','El rótulo pone 6,15 m de puntal a la cubierta superior; las demás láminas, 8,90. Por comprobar en el original']];
