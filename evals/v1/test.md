# Pruebas de comportamiento

**Señal.** Elige el resultado observable que se rompería aunque la pantalla siguiera pareciendo correcta. Localiza el control por rol y nombre. Espera la respuesta de la operación concreta o un estado confirmado, con reintento acotado. El tráfico periódico vuelve poco fiable esperar silencio de red.

**Contraprueba.** Si la UI se adelanta al servidor, comprueba la persistencia con una lectura nueva sin reutilizar la caché optimista. En una prueba aislada simula el rechazo de esa escritura. Verifica el mensaje, la recuperación y que se conserve el valor anterior. Si el caso de éxito también pasa con la escritura deshabilitada, la prueba mide otra cosa.
