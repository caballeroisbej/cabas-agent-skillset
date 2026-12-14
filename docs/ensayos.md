# Qué cambió al usar la guía

14 de diciembre de 2026 · [Respuestas y puntuaciones](transfer.md) · [Estudio anterior](evaluation.md) · [Criterios y fuentes](criterio.md)

## Transferencia a tareas nuevas

Este estudio corresponde a la [entrada anterior a la revisión de dirección de arte](../evals/revision/caba-diseno.md). En los datos archivados la condición `current` denomina ese momento. Para obtener esas instrucciones utiliza `revision`. Los dos ensayos web de esta página también son anteriores. Consulta la [prueba posterior](direccion.md).

El resultado más útil apareció en una prueba de un carrito. La interfaz mostraba el pago antes de que el servidor lo confirmara. La respuesta con la revisión propuso un importe calculado aparte, un fallo deliberado en el redondeo y una comprobación final del pago. Con la guía anterior faltó la contraprueba del cálculo. El [caso completo](../evals/transfer-results.json) permite discutir ese juicio.

| Condición | Criterios cumplidos | Diferencia observada |
|---|---:|---|
| Sin guía | 15 de 21 | Resolvió los dos ejemplos de redacción y los dos de investigación. |
| Versión anterior | 18 de 21 | Añadió lectura del diagrama, revisión del corte y espera del pago. |
| Revisión | 21 de 21 | También cubrió alternativa al arrastre, control del adjunto y cálculo independiente. |

Tres sesiones nuevas de GPT-6 resolvieron [once encargos](../evals/transfer.json) por separado con un límite de 85 palabras por respuesta. Cada sesión vio el lote completo en el mismo orden. Se entregó directamente una entrada y una referencia por tarea. La prueba literal recibió solo la entrada. En v1 se usó la referencia más próxima, sin orientación para investigación. El caso del taller recibió dirección visual. La web completa utilizó dos referencias en un ensayo aparte.

Se mezcló el orden de las tres respuestas dentro de cada pregunta antes de entregarlas sin etiquetas a dos evaluadores del mismo modelo. Solo cuentan criterios que ambos dieron por cumplidos. Ambos vieron la misma mezcla. La coincidencia puede reflejar sesgos compartidos. Las preguntas comprueban decisiones próximas a la guía. Una ejecución por condición no mide un efecto estable ni permite declarar superioridad estética.

Para repetir, genera los archivos siguientes desde la raíz. Entrega cada archivo a una sesión limpia sin acceso a otras respuestas. Evalúa según `checks` sin mostrar el nombre de la condición. El compilador comprueba la huella de las guías y la batería y vuelve a calcular el informe. El piloto y la primera revisión se reconstruyen desde sus entradas archivadas.

```sh
mkdir -p out
for arm in none v1 revision
do
  python3 -m lab.transfer "$arm" > "out/$arm.json"
done
python3 -m lab.build --check
python3 -m lab.demo
```

## Dos sitios funcionales

**[Cartelera](../evals/cartelera.txt).** Cuatro sesiones independientes del mismo modelo recibieron el mismo encargo. Sin guía, con v1 y con un borrador aparecieron fondos crema, detalles rojos y un signo junto al título. El borrador quitó la nota de producción. Tras introducir la comparación de estructuras y una prueba de los clichés del propio sector, la cuarta versión prescindió del signo y cambió la paleta. Conservó la secuencia de afiche, hora y acción. El formato de lista es útil para elegir función. El cambio cromático por sí solo aporta poca evidencia de variedad. La última edición de la guía posterior a esa prueba añadió encuadre fotográfico y lectura protegida de preferencias.

**[Escuela de surf](../evals/escuela.txt).** Tres sesiones nuevas dispusieron de dos imágenes sintéticas idénticas entre condiciones, una toma horizontal de una surfista con tabla amarilla y otra vertical de la preparación de la tabla. Las tres recibieron un HTML local como objetivo. El control no recibió guía. V1 recibió interfaz y la revisión recibió interfaz y dirección. Sin perfil personal en los tres casos. En dos portadas apareció el mismo eslogan con la última palabra en cursiva. Una dio más peso al precio y a los horarios. La disposición siguió siendo parecida. Son observaciones de una muestra, sin juicio ciego de preferencia.

| Comprobación local | Resultado |
|---|---|
| Anchura de documento a 320, 390 y 1440 px en los siete HTML | 21 vistas sin desborde horizontal |
| Cine a 390 y 1440 px | 24 ciclos de reserva y vuelta atrás, con puntero los dos días y teclado el viernes |
| Surf a 320, 390 y 1440 px | 36 combinaciones con total de 32.000 o 64.000 CLP y selección conservada al editar |
| Surf con teclado | 9 recorridos al segundo horario, dos personas y revisión del total |
| axe-core 4.14.0 | Sin infracciones detectadas en 8 vistas iniciales de cine y 18 vistas iniciales o de resumen de surf |

Chromium 159 con Playwright 1.65.1, red bloqueada y movimiento reducido. Una comprobación de identidad literal del texto falló al deshacer en el cine porque el anuncio de estado también cambia. Se verificó la desaparición de Deshacer y el retorno de la acción disponible. El texto extraído incluye regiones para lectores de pantalla. Estas comprobaciones no garantizan accesibilidad integral, compatibilidad en Safari ni que el mensaje destaque visualmente. Los HTML de las sesiones y fotos permanecen locales. Los prompts públicos permiten nuevas ejecuciones, sin reproducir píxeles ni respuestas exactas.

## ¿Hace falta una tercera entrada?

Los dos primeros casos de investigación empataron. En un [lote adicional](../evals/research.json) de cuatro encargos, dos sesiones dieron 6 de 7 y 7 de 7 según un revisor que conocía las condiciones. Solo cambió la propuesta de verificar el cálculo de un directorio antes de explicar una discrepancia. [Respuestas](../evals/research-results.json). La investigación comparativa tiene usuarios y fuentes diferentes del diseño y el mantenimiento. Queda como opción separada por la escasa evidencia incremental.

Otra sesión recibió únicamente las tres carpetas públicas en una copia temporal y seis encargos explícitos. Eligió interfaz y dirección para un catálogo, guardó y recuperó una preferencia ficticia, consultó contratos y pruebas para un adaptador y distinguió registro de retención en investigación. También abrió el perfil para una corrección ortográfica que resolvió bien. Hay margen para ahorrar esa lectura. El agente contó qué abrió. Esto no prueba que las interfaces de Codex o Claude Code hayan descubierto o invocado cada comando.

## Coste

Conteo aproximado con o200k_base, archivos por separado. En la primera revisión, las entradas de diseño, repositorios e investigación ocupaban 162, 160 y 105 tokens. Una entrada con una referencia ocupa de 298 a 375 tokens. Una web abierta con dos referencias suma 573. El perfil es opcional, hasta seis criterios y 1.400 bytes de JSON compacto. Las llamadas a herramientas, el historial y la respuesta cuestan aparte. El radar y la CI no envían consultas a modelos.
