# Dirección de arte y compra

Este documento registra la versión 1.1. La [versión 1.2](exploracion.md) añade una consulta de materiales, tres propuestas visibles y la elección previa al código.

Una imagen memorable puede explicar el servicio mientras una agenda breve permite solicitarlo. En una primera visita móvil las dos decisiones se toman juntas. La revisión anterior resolvía jerarquía y ejecución. Ahora se define qué papel desempeñan imagen, palabras y controles antes de componer la página.

## Preparar una base que se pueda editar

1. Identifica la tarea, quién la realiza y qué sabe al llegar. Reutiliza el material ya aprobado. Pregunta en bloque por las decisiones que cambiarían el producto. Explica las hipótesis reversibles y sigue si falta una respuesta. Un precio desconocido o un permiso de publicación no se deducen.
2. Estudia el mismo recorrido público en referentes comparables. Separa lo que dice una web, los estados que se pudieron observar y las hipótesis sobre resultados. Registra con enlaces qué adaptarías y qué dejarías fuera. El análisis visual y funcional no necesita acceso interno, datos de clientes ni copiar código o identidad.
3. Compara dos estructuras. Una puede abrir con la escena de uso. Otra puede empezar en la propia elección. Decide cuál reduce mejor la duda del cliente y dónde empieza la acción. Conserva la alternativa descartada y el motivo si sirven para iterar.
4. Antes de programar, deja la decisión en una guía editable, por ejemplo `DESIGN.md`. Si ya existe una guía de marca, conserva su formato. Incluye orden y encuadres por pantalla, tipografía, color, voz, estados y comportamiento. La [especificación de Google Labs](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md) ofrece un formato posible para compartir valores. Aquí no se exige un esquema ni una herramienta.
5. Comprueba las imágenes disponibles. Para un plano o un icono, un vector propio puede ser suficiente. Para una escena encargada sin fotografía, se puede generar una imagen autorizada. Identifica la procedencia en la entrega y evita presentar material sintético como evidencia de instalaciones o clientes reales. Estudia el recorte en el teléfono.
6. Vincula los valores compartidos a los estilos. Recorre el flujo con teclado y tacto. Corrige una mala decisión de jerarquía antes de compensarla con más color o animación.

## Heurísticas que cambian el resultado

| Pregunta | Señal de fallo | Prueba |
|---|---|---|
| ¿Se entiende qué se vende? | La portada podría pertenecer a servicios incompatibles. | Oculta la marca y pide explicar quién hace qué y cómo empezar. |
| ¿Qué concede el gesto? | Elegir o copiar parece confirmar una compra. | Interrumpe el proceso después de cada acción y comprueba qué ocurrió realmente. |
| ¿Qué impide avanzar? | El formulario pide datos ajenos a esta etapa. | Quita cada campo y determina si aún puede prepararse el pedido. |
| ¿Qué puede salir mal? | Una fecha ambigua, un importe ausente o un paso fallido pasan inadvertidos. | Prueba el cambio de día, la ausencia de tarifa y la denegación del portapapeles. |
| ¿Hay salida? | Editar borra el resto o un aviso tapa el botón. | Vuelve al dato, corrige solo uno, revisa de nuevo y localiza el foco. |

La [evaluación heurística de Nielsen](https://www.nngroup.com/articles/ten-usability-heuristics/) orienta la visibilidad de estado, el control del usuario y la prevención de errores. [Baymard](https://baymard.com/research-articles/checkout-flow-average-form-fields) explica el coste de pedir datos innecesarios en comercio electrónico. Su investigación no mide la conversión de esta página. [GOV.UK](https://design-system.service.gov.uk/components/button/) y [W3C](https://www.w3.org/WAI/ARIA/apg/patterns/radio/) distinguen acciones y selección. [Emil Kowalski](https://emilkowal.ski/ui/7-practical-animation-tips) ilustra la respuesta a la pulsación. Un cambio inmediato de estado puede bastar en un control recurrente.

### Comparar servicios sin copiar sus condiciones

[ClearDrive](https://cleardrive.cl/) distingue servicios y permite cotizar. [Mi Vuelta](https://mivuelta.cl/) diferencia agendar un recorrido y coordinar el pago por mensajería. [VueltaSegura](https://vueltasegura.cl/) ofrece consulta directa y explicación del proceso. De estos flujos se puede abstraer la secuencia de explicar el servicio, preparar el trayecto y dar al cliente control sobre el siguiente paso. Los medios de pago, las tarifas y los plazos pertenecen a cada operador.

En otra categoría, [La Puntilla](https://visitapichilemu.cl/actividades/la-puntilla-escuela-de-surf-pichilemu/) publica modalidades con unidades de cobro diferentes. [The Wave](https://www.thewave.com/surf/) distingue clase guiada de sesión libre. Identificar la modalidad antes del precio evita comparar opciones incompatibles. La información consultada es pública. No se hicieron reservas.

## Ensayo de una cotización móvil

El 14 de diciembre de 2026 tres sesiones separadas de GPT-6 recibieron idéntico encargo, dos fotos sintéticas y la misma posibilidad de investigar. Se entregó una carpeta vacía de instrucciones al control, la [entrada de la revisión](../evals/revision/caba-diseno.md) y sus referencias a la segunda sesión y [la guía de diseño v1.1](../evals/field-v11/caba-diseno.md) a la tercera. El perfil de preferencias estuvo ausente en los tres casos. Cada sesión pudo revisar su implementación antes de entregar. Se sorteó el orden después del trabajo. Las capturas, los HTML y la correspondencia con cada variante quedan fuera del repositorio. Las [huellas y mediciones agregadas](../evals/field.json) permiten comprobar cambios en las entradas sin publicar el caso de cliente.

La tarea era explicar quién conduce el auto de un invitado que vuelve de una fiesta. El visitante llega desde redes sociales. Necesita indicar retiro, destino, fecha y hora, revisar el texto y copiar una consulta de disponibilidad y precio. No se puede presuponer una tarifa ni realizar un envío. Para repetir el diseño experimental, elige una marca autorizada, usa una foto de la entrega de llaves y otra del camino, congela tus archivos y pide un HTML local por sesión. Cambia solo la guía disponible. Pide a quien evalúa que describa el servicio y prepare una consulta antes de enseñarle la correspondencia.

### Qué se observó

Una sesión escribió la dirección visual del proyecto antes de programar. Las tres abrieron con la misma escena y colocaron el formulario después en móvil y al lado en escritorio. También coincidieron en usar un acento amarillo. La planificación dejó decisiones editables, pero aquí no produjo una composición claramente distinta. Una única muestra por condición y dos fotos compartidas limitan lo que se puede atribuir a la guía.

| Medición por motor | Chromium 159 | WebKit 27.2 |
|---|---:|---:|
| Flujo completo en archivo individual | 9 de 9 | 9 de 9 |
| Flujo completo dentro del comparador | 9 de 9 | 9 de 9 |
| Vistas con infracciones detectadas por axe | 0 de 18 | 0 de 18 |
| Botón de revisión entero sin desplazar a 320 × 740, archivo individual | 1 de 3 | 1 de 3 |
| A 390 × 844 y a 1440 × 900, por tamaño | 3 de 3 | 3 de 3 |

Se usó Playwright 1.65.1 sin conexión, con la hora fijada en diciembre de 2026, zona de Santiago y movimiento reducido. En cada ancho se rechazaron campos vacíos y un retiro en el pasado. Se comprobó el sábado 9 de enero de 2027 a las 00:15, se cambió el destino, se verificaron los otros tres datos y se contrastó la selección manual con el texto esperado tras denegar la copia. El portapapeles era simulado. Se comprobó el ancho del documento y la carga de imágenes. El empaquetado inicial bloqueó las fotos incrustadas. Se cambió únicamente la política de imágenes para esa distribución y se volvió a medir. Las pruebas de axe-core 4.14.0 cubren las etiquetas WCAG 2.0 y 2.1 A y AA de los estados inicial y de revisión en los archivos individuales. Los resultados no acreditan accesibilidad completa, dispositivos físicos, preferencia humana ni conversión.

El siguiente contraste útil sería abrir con la ruta y usar la entrega de llaves para explicar quién maneja. Se mantendrían los campos y el texto de la consulta. Mediríamos comprensión, errores de fecha y facilidad para copiar antes de comparar gustos. La variedad visual solo sirve si mejora una decisión del visitante.

La entrada junto con dirección y arte suma 2.615 bytes UTF-8, unos 593 tokens con o200k_base. Con compra y controles suma 4.390 bytes, unos 986 tokens. Son costes de lectura de esos archivos. El perfil, las demás referencias, las herramientas y el razonamiento se miden aparte.
