# ¿Cuándo aportó algo la guía?

Archivo del piloto y v1. Consulta la [evaluación de la revisión](ensayos.md) para las guías actuales.

Se evaluaron **planes escritos**, con datos inventados y sin realizar operaciones reales. En total se generaron 48 respuestas en nueve sesiones de subagentes independientes de Codex (GPT-6). Se trabajó con sesiones nuevas sin historial de la tarea y sin herramientas externas de inferencia. Cada sesión resolvió varios casos. El modelo, el estilo compartido entre jueces y el contexto entre preguntas pueden correlacionar los resultados.

## Piloto

Se fijaron [siete encargos](../evals/cases.json) y [trece criterios](../evals/rubric.json) antes de leer las respuestas. Se pidieron hasta 85 palabras por caso, acciones concretas y honestidad sobre lo ejecutado. En los grupos guiados se proporcionó directamente la entrada y la referencia por caso. En el control literal solo se proporcionó la entrada. Esto aísla el texto de la guía. No se midió si el cliente elegía el archivo correcto por sí mismo.

| Condición | Aciertos | Lectura |
|---|---:|---|
| Sin guía, dos sesiones | 10/13 y 9/13 | La base ya resuelve muchas comprobaciones. |
| Piloto completo, dos sesiones | 11/13 y 11/13 | Mejora aparente de diagnóstico de CI y dos señales más débiles. |
| Sin el primer párrafo, una sesión | 11/13 | Pierde la comparación con la base y recupera una prueba de interacción. |
| Sin el segundo párrafo, una sesión | 13/13 | La variante más corta ganó una vez. Hace falta repetir antes de borrar reglas. |

Se barajaron las seis respuestas de cada caso. Dos evaluadores del mismo modelo, sin etiquetas de condición, puntuaron por separado. Un criterio compuesto exige todos sus elementos. Ambos coincidieron en las 78 decisiones. Las razones y textos completos se conservan en [trial.json](../evals/trial.json). El acuerdo entre modelos no sustituye un juicio humano.

### Utilidad observada de los doce párrafos

| Módulo | Primer párrafo | Segundo párrafo |
|---|---|---|
| Interfaz | Sin diferencia en la jerarquía de la vista. | El control ya resolvía la ausencia de datos. |
| Interacción | La inversión continua ya se proponía sin ayuda. | Las dos respuestas completas mencionaron la preferencia sin probar ambas variantes. |
| Video | Todos ubicaron la marca de audio y el reloj local. | Retroceso en revisión de cortes. Ambas respuestas completas omitieron el cuadro posterior al corte. |
| Repositorio | Mayor señal positiva. La comparación contra la base pasó de 0/2 a 2/2 y se perdió al omitir el párrafo. | Todos protegieron el índice. |
| Permisos | Todos revalidaron el permiso. | Un control omitió parte de la evidencia. La mejora también aparece al quitar este párrafo. |
| Pruebas | La sincronización específica pasó de 1/2 a 2/2. También funciona al retirar el párrafo. | Todos comprobaron la persistencia y el rechazo. |

[Resultados por criterio](results.md). La ablación quita el mismo párrafo en los seis módulos dentro de una sesión. Las preguntas se presentan juntas. No es un efecto causal aislado de cada párrafo. En particular, el primer criterio de video evalúa el segundo párrafo y el segundo combina los dos. Los criterios son deliberadamente próximos a las decisiones estudiadas.

## Dos casos nuevos

Se conservaron las versiones iniciales de [interacción](../evals/pilot/motion.md) y [video](../evals/pilot/video.md). La revisión pide probar ambas preferencias y los dos vecinos de un corte. Un segundo lote cambió el panel, el audio, la duración y los fps. Un evaluador ciego puntuó una sesión por condición.

| Condición | Panel | Spot | Total |
|---|---:|---:|---:|
| Sin guía | 1/2 | 1/2 | 2/4 |
| Piloto | 2/2 | 1/2 | 3/4 |
| Revisión | 2/2 | 2/2 | 4/4 |

[Textos, criterios y puntuaciones](../evals/followup.json). Un caso por área es una comprobación inicial. La versión actual no se volvió a comparar en los siete casos originales. No se midieron acabado visual, tiempos de tarea, ejecución de código, consumo facturado ni preferencia humana.

## Presupuesto de lectura

Conteo local del texto UTF-8 de la entrada de Codex completa más una referencia. Se usó el vocabulario [o200k_base](https://github.com/openai/tiktoken) y se sumó cada archivo por separado. Las cabeceras de Claude añaden una línea. La herramienta, la conversación y la respuesta tienen costes aparte.

| Interfaz | Interacción | Video | Repositorio | Permisos | Pruebas |
|---:|---:|---:|---:|---:|---:|
| 326 | 300 | 306 | 311 | 284 | 287 |

Las 17 lecturas técnicas juntas sumarían 36.830 tokens en el mismo vocabulario. Es un escenario hipotético de concatenación. La CI comprueba bytes sin dependencias y limita cada entrada a 750 y cada referencia a 1.100.

## Repetir

1. Ejecuta `python3 -m lab.demo` para recalcular la puntuación archivada. La CI también verifica las huellas del material para evitar atribuir resultados antiguos a un texto nuevo.
2. Genera materiales con `python3 -m lab.trial none`, `pilot`, `omit-1`, `omit-2` o `v1`. Agrega `--followup` para las dos preguntas nuevas. Mantén cada condición en una sesión separada sin acceso a las otras respuestas ni a la rúbrica.
3. Pide una respuesta concreta por caso, máximo 85 palabras, sin implementar ni alegar ejecución. Para cada caso mezcla las respuestas antes de calificarlas. Conserva también fallos y empates.
4. Antes de generalizar, añade casos inéditos, repite con otro modelo, mide uso efectivo y contrasta el resultado con una tarea funcional o un juicio humano ciego. El workflow semanal no consume cuota de modelos.
