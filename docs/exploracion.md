# De la marca a tres propuestas visuales

[Instrucciones de dirección](../skills/caba-diseno/references/direccion.md) · [Comparación visual](../skills/caba-diseno/references/arte.md) · [Prueba de decisiones](design-flow.md)

En un diseño nuevo, la primera entrega es una comparación visual que se pueda discutir. Se construye una sola dirección. Si el cliente ya aprobó la composición y pide extender la página, se conserva la portada y se comprueba el cambio con capturas.

## 1. Saber qué existe

Revisa primero los materiales que el cliente ya entregó. Si falta esa información, basta una pregunta concreta.

> ¿Tienes una carpeta de Drive, un enlace o adjuntos con el logo, el manual y fotos de la empresa, el equipo o sus eventos? ¿Qué podemos usar en esta pieza?

Añade solo lo que cambie el resultado, por ejemplo quién llega, qué necesita hacer y hasta dónde se puede llegar en una prueba. Un enlace privado sin acceso requiere un enlace correcto o una selección autorizada. Se puede avanzar con contenido provisional y esquemas reversibles. No se sustituye la identidad de la empresa por una inventada.

| Situación | Primera entrega |
|---|---|
| Material autorizado | Tres composiciones visuales con los recursos reales y el lenguaje de la marca. Mantener los originales. |
| No hay imágenes y se puede generar | Tres bocetos visibles con ImageGen. Pueden ir juntos en una lámina comparable. |
| Solo falta una parte | Acordar qué falta, mantener el material disponible y resolver esa pieza. |
| Generación no disponible | Avisar y mostrar bocetos por otro medio disponible, como SVG. Nunca presentar como generada una imagen que no se produjo. |
| Portada aprobada o edición literal | Conservar lo elegido. Comprobar que el cambio no altere otras partes. |

Un activo ilustrativo no acredita la presencia de empleados, clientes o instalaciones. El [estudio de NN/g sobre imágenes generadas](https://www.nngroup.com/articles/ai-generated-images/) midió percepción en una web ficticia. No justifica sustituir documentación de una empresa real.

## 2. Traducir referentes a decisiones

Estudiar el mismo recorrido en empresas del sector y en un servicio afín. Registrar enlace, observación, adaptación, límite y prueba. Las cifras de otro operador nunca se transfieren. Si no se puede ver una interacción, identificar qué se deduce de una guía pública.

Por ejemplo, para una viña que recibe visitantes, [Rome2Rio](https://www.rome2rio.com/blog/2025/12/02/how-to-use-rome2rio/) permite buscar un lugar conocido en vez de escribir una dirección precisa. Si la viña organiza traslados, mostrar el nombre y la ubicación de cada punto de encuentro evita pedir al visitante una dirección que quizá desconoce. Si solo se visita la bodega, basta su dirección. La prueba consiste en pedir a alguien nuevo que señale dónde debe presentarse sin ayuda.

## 3. Comparar antes de construir

Usar la misma oferta, el mismo público y el mismo ancho de pantalla. Cambiar la estructura, el papel de la imagen y, si lo permite el encargo, la primera decisión. Una escena de uso con una acción, una comparación de opciones y una elección directa de fecha ofrecen ventajas y costes distintos. Si al tapar color y logo se ven tres siluetas casi iguales, sustituir la variante redundante. El cliente debe poder mirar las tres propuestas antes de votar. Se registra la elección o mezcla en la guía editable del proyecto. Si delegó la decisión, el agente elige, justifica e implementa.

[Tohidi y colaboradores](https://www.billbuxton.com/rightDesign.pdf) observaron diferencias en la franqueza de la crítica al presentar alternativas. [Dow y colaboradores](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-final.pdf) estudiaron exploración en paralelo para anuncios. Tres es una decisión de este flujo. Los estudios no establecen una cantidad óptima para cualquier proyecto.

[Unslop de Damir Sokolovsky](https://github.com/heydamir/unslop) y [unslop-ui de Felipe Basurto](https://github.com/felipebasurto/unslop-ui) plantean líneas de revisión distintas, la identidad de la pantalla y la conservación de aquello que ya está resuelto. Esta guía plantea sus propias comprobaciones, sin imponer una fuente o un color universal. El [hilo de r/vibecoding](https://www.reddit.com/r/vibecoding/comments/1y6f591/for_someone_who_legit_sucks_at_ui_what_is_the/) aporta experiencias individuales con vistas alternativas. [Procedencia y límites](criterio.md).

## 4. De la portada a una solicitud

Una portada sencilla tiene que poder empezar la compra. Quien necesite más contexto puede explorar la historia de la empresa, el proceso y cifras con fuente y período debajo. Si la pantalla parece terminar en la primera acción, prueba si los visitantes descubren el resto. Un acceso desde la ayuda puede conservar una portada aprobada. La [ilusión de final](https://www.nngroup.com/articles/illusion-of-completeness/) es un riesgo que debe verificarse.

Antes de añadir un campo, explica para qué cambia la decisión. Si hora y fecha se necesitan juntas, separarlas añade navegación. Comprueba el error más probable y el regreso a lo ya escrito. [GOV.UK sobre formularios](https://www.gov.uk/service-manual/design/form-structure) y [pruebas de tareas](https://www.gov.uk/service-manual/measuring-success/usability-benchmarking-a-website-or-whole-service) orientan esta revisión.

Pregúntale a una persona qué acaba de pasar y qué queda por hacer. Una copia local prueba que se preparó el texto. La recepción requiere una señal del canal, la cotización una respuesta y la venta una confirmación comercial. Sin evidencia, dejar el resultado sin medir. Evitar registrar mensajes o direcciones para calcular estas etapas.

## 5. Qué se midió

Dos sesiones independientes de GPT-6 recibieron los mismos [ocho casos ficticios](../evals/design-flow.json). Una recibió la entrada de v1.1 con sus referencias y otra la de v1.2. Sin perfil local ni otras fuentes, cada sesión redactó planes de hasta 65 palabras por caso. La [rúbrica](../evals/design-rubric.json) se fijó antes de leer los planes. Se sorteó el orden dentro de cada par y se entregó la misma mezcla a dos evaluadores del mismo modelo, sin nombres de versión. Se acreditó solo el acuerdo positivo.

La revisión pasó de 10 a 14 de 15 criterios. Se explicitó dónde pedir material y cuándo mostrar tres alternativas. En la viña, ambos planes omitieron justificar una adaptación de los referentes. El ejemplo anterior aborda esa omisión. Las respuestas de la prueba se mantienen intactas. Los criterios evalúan principalmente cumplimiento del flujo solicitado. Un plan no demuestra buen gusto, acceso real a Drive, generación de imágenes, uso por ambos clientes ni mejora de conversión.

Para repetirlo, parte de la entrada y la guía de arte de [v1.2](../evals/design-v12/), junto con las demás referencias compartidas. Prepara dos carpetas con los archivos públicos de diseño. En una reemplaza la entrada y las tres referencias modificadas por las copias de [v1.1](../evals/field-v11/), renombrando caba-diseno.md a SKILL.md. Presenta los casos en orden sin criterios ni resultados y pide las decisiones, entregables y punto de parada. Evalúa los pares mezclados y compara cada criterio con las [respuestas archivadas](../evals/design-results.json). El comando `python3 -m lab.build --check` verifica huellas, estructura y cálculo. En v1.2 las entradas de dirección y arte junto a la cabecera cuestan 2.711 bytes UTF-8. Con compra y controles suman 4.498. Las imágenes y herramientas tienen un coste aparte.
