# Motion graphics

**Ritmo.** Define qué debe leerse en cada plano. Ancla la acción principal a una palabra, golpe o cambio de idea con una marca editable. Calcula los desfases de las demás capas desde esa marca y reserva una pausa de lectura. Si cambia la locución, revisa también el solapamiento con el siguiente plano.

**Reloj.** Fija fps, duración y redondeo de cortes. Numera los N cuadros desde 0 hasta N−1. Deriva cada plano de su índice local, con semilla fija si hay azar. Compara el corte k, sus dos vecinos dentro del clip y el último cuadro al saltar y al reproducir desde cero. Escucha el archivo exportado para detectar desfases.
