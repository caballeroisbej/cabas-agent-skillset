# Cambios de contrato

**Alcance.** Sigue una entrada desde el consumidor hasta el resultado y localiza dónde se decide su significado. Comprueba los usos vecinos. Antes de crear otra capa, prueba si la interfaz disponible ya resuelve el caso. Antes de quitarla, mira si obligaría a cada consumidor a repetir validaciones, orden o manejo de errores. Elige el cambio más pequeño que preserve esas obligaciones.

**Paridad.** Reproduce en ambos lados un caso habitual, uno límite y uno inválido con datos sintéticos. Compara valores, errores y efectos visibles. Si cambia una salida, decide con el contrato qué diferencia es intencional. Una conducta anterior puede ser el fallo que venías a corregir. Si prometes velocidad, mide también el coste de integrar la pieza. Tras la prueba mínima vuelve al recorrido original y confirma un consumidor no modificado.
