# Movimiento interactivo

**Continuidad.** El gesto fija el destino de inmediato. Al invertirlo parte de la posición visible y conserva la velocidad si depende del arrastre. Invalida las finalizaciones anteriores antes de desmontar. Para una operación frecuente prueba quitar la animación. Si hay arrastre, ofrece una vía con toques sin arrastrar cuando el recorrido exacto sea prescindible.

**Interrupción.** Prueba con y sin movimiento reducido, incluso si no hay evento de fin. Invierte al inicio y cerca del final. Al vencer el cierre anterior comprueba destino, foco y controles. Mantén el fondo inerte mientras el modal siga activo. Al cerrar devuelve el foco al origen o al paso lógico siguiente. Conserva la señal de estado sin desplazamiento.
