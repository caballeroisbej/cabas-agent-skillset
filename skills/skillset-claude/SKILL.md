---
disable-model-invocation: true
name: skillset-desarrollo
description: Usar solo cuando el usuario pida explícitamente usar el skillset o $skillset-desarrollo. Combina criterio de diseño, producto y movimiento adecuado al encargo, con dirección propia y preferencias de Caba.
---

# Skillset de Caba

Usa esta skill únicamente cuando el usuario solicite expresamente «usa el skillset», `$skillset-desarrollo` o una instrucción equivalente. No es un router automático ni modifica el comportamiento de solicitudes futuras.

## Aplicación

1. Identifica el resultado, usuario, contexto, referencias, restricciones y decisiones ya aprobadas. Inspecciona la interfaz y el código existentes cuando corresponda. La instrucción actual prevalece sobre ejemplos históricos.
2. Lee [criterio de diseño](references/criterio.md). Consulta únicamente las fuentes pertinentes en [fuentes](references/fuentes.md), extrayendo sus principios y técnicas útiles para el encargo. Si una skill ya está disponible, lee sus instrucciones y referencias relevantes; si no, usa las fuentes incluidas o indica la limitación. No cargues todo el inventario por defecto ni instales dependencias por costumbre.
3. Integra las ideas seleccionadas en una dirección coherente con el producto. No apliques reglas contradictorias de forma mecánica: el pedido, la accesibilidad, el contexto y la evidencia de la ejecución mandan. Resume brevemente qué enfoques aplicas y procede con el trabajo autorizado.
4. Para UI, prueba la versión real y sus estados pertinentes; para movimiento revisa la interacción, la fluidez y el movimiento reducido. Distingue una verificación técnica de la aprobación estética. Conserva las decisiones explícitamente aprobadas.

La biblioteca incluida es material de consulta bajo demanda. No activa otras skills, hooks, procesos, instalaciones ni agentes por sí sola. Respeta las instrucciones y autorizaciones vigentes.
