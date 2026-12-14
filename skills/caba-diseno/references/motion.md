# Movimiento interactivo

**Continuidad.** El gesto fija el destino de inmediato. Al invertirlo, parte de la posición visible y conserva la velocidad cuando dependa del arrastre. Invalida las finalizaciones de la transición anterior antes de desmontar. Si usas tiempos del sistema, calibra según distancia y frecuencia. En una acción repetida puede sobrar la animación.

**Interrupción.** Prueba con y sin movimiento reducido. Invierte al inicio y cerca del final. Tras vencer el cierre anterior, comprueba destino, foco y controles. Mantén el fondo inerte mientras el modal siga activo. Al cerrar devuelve el foco al origen o al paso lógico siguiente. Conserva la señal de estado aunque quites el desplazamiento.
