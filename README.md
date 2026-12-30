# Teoría del Buque — Flotabilidad y Estabilidad (App Interactiva)

Aplicación web interactiva desarrollada en **Python y Streamlit** basada en la obra académica *Teoría del buque. Flotabilidad y estabilidad* (Colección Politext, Edicions UPC) del Capitán de la Marina Mercante **Joan Olivella Puig**.

## Funcionalidades Principales

1. **Curvas Hidrostáticas y Brazos KN:** Interpolación cúbica (PCHIP) al centímetro para los buques de referencia del Apéndice I (**Buque Sirius** y **Buque Echo**) con tablas editables en tiempo real.
2. **Simulador de Calados y Asientos:** Cálculo de asiento ($A = C_{pp} - C_{pr}$), corrección por asiento ($C_A$), calado medio verdadero ($C_m$) y perfil vectorial SVG dinámico.
3. **Condición de Carga, Calados Finales y Curva GZ:** Cuadro de momentos interactivo por tanque/bodega, corrección por superficies libres ($GG'_v$), equilibrio transversal (escora), disposición gráfica de tanques en perfil/planta y verificación automática de los **criterios de estabilidad IMO**.
4. **Permiso de Río y Corrección por Densidad:** Cálculo bidireccional **Puerto de Río ↔ Mar**, diagrama reglamentario del **Disco Plimsoll** y peine de líneas de carga (`TD, D, T, V, I, ANI`).
5. **Formulario Interactivo Completo:** Resolución paso a paso de todas las fórmulas numeradas del manual (Capítulos 1 al 13) con renderizado LaTeX y sección de **Despejes Inversos de Examen**.
6. **Exportación de Memoria de Cálculo:** Descarga directa en **Excel (`.xlsx`)** y **Ficha Técnica imprimible en PDF**.
7. **Simulador de Calados:** una sola pantalla con el buque a flote, carga, calados, estabilidad, tablas, planos, río y formulario, para los dos buques (`core/simulador`).

## Los tres libros

La app se abre con una tarjeta por libro (`core/biblioteca.py`), y cada uno tiene su módulo en `core/libros`:

| Libro | Dirección | Estado |
|---|---|---|
| *Flotabilidad y estabilidad* | `?libro=flotabilidad` | Completo: es todo lo descrito arriba. Se entra por una portada con una tarjeta por capítulo y por herramienta (`core/portada_flotabilidad.py`), y cada una tiene su dirección: `&ver=cap6`, `&ver=curvas`... |
| *Estabilidad, varada e inundación* | `?libro=varada` | Simuladores de varada (`core/varada.py`) e inundación (`core/inundacion.py`), el libro entero en línea, con sus 10 capítulos, la bibliografía y los apéndices del Echo y del Sirius (`core/libro/paginas_varada`), e índice |
| *Ola trocoidal, movimientos y esfuerzo* | `?libro=ola` | Simulador de olas (`core/olas`), el libro entero en línea, con sus 4 capítulos de figuras animadas, el apéndice y la bibliografía (`core/libro/paginas_ola`) e índice |

«Sobre el autor» (`core/autor.py`) se abre desde la barra lateral de la entrada y, en el móvil, también desde el pie. El correo de contacto es una dirección pública de la web (`CORREO`, en ese mismo archivo).

## Instalación y Ejecución Local

```bash
git clone https://github.com/oriolrosamor-spec/teoria_del_buque.git
cd teoria_del_buque
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Referencia Académica
* Olivella Puig, J. (1994). *Teoría del buque. Flotabilidad y estabilidad*. Edicions UPC (Politext 34).
* Olivella Puig, J. (1996). *Teoría del buque. Estabilidad, varada e inundación*. Edicions UPC (Politext 52).
* Olivella Puig, J. (1998). *Teoría del buque. Ola trocoidal, movimientos y esfuerzo*. Iniciativa Digital Politècnica, UPC (Politext 71).
