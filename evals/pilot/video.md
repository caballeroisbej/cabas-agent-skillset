# Motion graphics

**Ritmo.** Define qué debe leerse en cada plano. Ancla la acción principal a una palabra, golpe o cambio de idea con una marca editable. Calcula los desfases de las demás capas desde esa marca y reserva una pausa de lectura. Si cambia la locución, revisa también el solapamiento con el siguiente plano.

**Reloj.** Fija fps y duración de salida. Para N fotogramas usa el intervalo [0, N). Declara cómo discretizas cortes fraccionarios. Deriva el estado del índice local de cada plano y fija la semilla si hay azar. Para un corte interior en k revisa k−1, k y el último N−1 del archivo. Compara el mismo cuadro al saltar y al reproducir desde cero. Escucha la exportación para detectar desfases.
