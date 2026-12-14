# Permisos y datos

**Frontera.** Sigue un recurso desde la solicitud hasta su entrega. Anota quién decide, qué operación autoriza y en qué ámbito. Exige autorización del servidor sobre el recurso concreto, con denegación por defecto. Si hay colas, enlaces o caché, identifica dónde un permiso anterior puede quedar obsoleto y revalida al entregar.

**Evidencia.** En un entorno aislado usa identidades ficticias. Contrasta acceso permitido, otro ámbito y permiso retirado durante la operación. Verifica la ausencia de datos y efectos no autorizados además de la respuesta. Registra identificador de correlación, etapa y motivo sin contenido privado, enlaces de descarga ni credenciales.
