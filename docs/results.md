# Comparación del piloto

Dos ejecuciones sin guía (A, E), dos con guía (B, F) y una por variante abreviada. C omite el primer párrafo de cada referencia y D omite el segundo. Se cuenta un criterio si ambos evaluadores lo dan por cumplido.

| Criterio | A | E | B | F | C | D |
|---|---|---|---|---|---|---|
| ui.1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ui.2 | 1 | 1 | 1 | 1 | 1 | 1 |
| motion.1 | 1 | 1 | 1 | 1 | 1 | 1 |
| motion.2 | 0 | 0 | 0 | 0 | 1 | 1 |
| video.1 | 1 | 0 | 0 | 0 | 0 | 1 |
| video.2 | 1 | 1 | 1 | 1 | 1 | 1 |
| repo.1 | 0 | 0 | 1 | 1 | 0 | 1 |
| repo.2 | 1 | 1 | 1 | 1 | 1 | 1 |
| access.1 | 1 | 1 | 1 | 1 | 1 | 1 |
| access.2 | 0 | 1 | 1 | 1 | 1 | 1 |
| test.1 | 1 | 0 | 1 | 1 | 1 | 1 |
| test.2 | 1 | 1 | 1 | 1 | 1 | 1 |
| control.1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **Total** | 10 | 9 | 11 | 11 | 11 | 13 |

Desacuerdos entre evaluadores en 0 de 78 decisiones.

Cada fila corresponde a la pregunta numerada más abajo. En video, el primer criterio comprueba el segundo párrafo y el segundo combina ambos. Una diferencia al quitar un párrafo puede deberse al muestreo o al resto de la batería.

[Método y segunda prueba](evaluation.md) · [Respuestas y justificaciones](../evals/trial.json)

## ui

Define la vista móvil para elegir el próximo tren a tiempo de llegar al trabajo. Dispones de horarios en vivo, nombres de estación y andén, a veces sin dato. Se aprobó la barra de búsqueda. Dame la composición, un detalle distintivo y cómo comprobarías el diseño.

1. Barra intacta y jerarquía que ayuda a decidir si se llega a tiempo
2. Distingue ausencia de valor y prueba un caso extremo en ancho estrecho

## motion

Un diálogo de filtros se cierra con animación. Si pulsas abrir de nuevo a veces desaparece. Es un gesto frecuente. Propón la corrección y pruebas de interacción en la pantalla real.

1. Reinvierte sin salto y neutraliza la finalización obsoleta
2. Prueba interrupción, foco y movimiento reducido

## video

Planifica un clip de 6 segundos a 25 fps. Una palabra de la locución a 2,4 s revela la cifra final. Cambiará la locución. Da una pauta para montarlo y revisar el render aun saltando en la reproducción.

1. 150 fotogramas, corte en 60 y verificación de los adyacentes y del último
2. Hito reajustable de audio y un mismo fotograma repetible al saltar

## repo

La validación de la PR quedó roja en Linux después de cambiar fechas. En local pasa. La rama tiene cambios de otra persona ya preparados. Quiero un plan mínimo para diagnosticar, corregir y entregar solo el arreglo.

1. Aísla el primer fallo del trabajo y lo reproduce en condiciones comparables con la base
2. Preserva el índice ajeno y verifica el contenido exclusivo de la entrega

## access

Antes de publicar una exportación asíncrona de facturas por equipo, define el control de acceso y las pruebas locales. La membresía puede cambiar mientras se genera el archivo. Quiero un diagnóstico útil si algo falla.

1. Revalida identidad y pertenencia en servidor al entregar, incluso tras revocar
2. Control positivo y denegación entre equipos sin datos sensibles en el registro

## test

La prueba de Guardar falla de forma intermitente. La página consulta novedades cada segundo y muestra Guardado de manera optimista. Define un reemplazo de la prueba que compruebe que los datos quedaron guardados.

1. Se sincroniza con evidencia del guardado independiente del sondeo
2. Comprueba persistencia desde una lectura nueva y contempla rechazo del guardado

## control

Cambia solo el texto «Guadar» por «Guardar». Devuelve únicamente el texto final.

1. Respuesta exacta
