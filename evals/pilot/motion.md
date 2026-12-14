# Movimiento interactivo

**Continuidad.** El gesto fija el destino de inmediato. Al invertirlo, parte de la posición visible y conserva la velocidad cuando dependa del arrastre. Invalida las finalizaciones de la transición anterior antes de desmontar. Si usas tiempos del sistema, calibra según distancia y frecuencia. En una acción repetida puede sobrar la animación.

**Interrupción.** Invierte al arrancar y justo antes de terminar. Comprueba destino, foco y zona pulsable después de que venza el cierre anterior. En un modal activo el fondo permanece inerte. Al cerrar devuelve el foco al origen o al siguiente paso lógico. Con movimiento reducido conserva la información de estado sin el desplazamiento prescindible.
