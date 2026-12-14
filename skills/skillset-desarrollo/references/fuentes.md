# Fuentes disponibles bajo demanda

Consulta solo lo pertinente y adapta, no concatenes instrucciones. Las copias incluidas son referencias, no skills activadas automáticamente. Sus instrucciones de autoinvocación, gate o elección obligatoria de biblioteca no sustituyen el pedido ni esta skill.

- **Identidad y anti-slop:** [frontend-design de Anthropic](sources/frontend-design/GUIDE.md). Complementa con `impeccable` si está disponible. Compara la dirección con el producto concreto.
- **Variantes y refinamiento:** `prototype` si está disponible; las skills propias del pack `ui-convergence` y `honest-delivery` están en `../../ui-convergence/SKILL.md` y `../../honest-delivery/SKILL.md`. Leer solo lo útil, sin ejecutar su activación automática.
- **Movimiento como diseño:** [motion-design de LottieFiles](sources/motion-design/GUIDE.md); su carpeta contiene referencias sobre personalidad, coreografía y narrativa. Es distinta de la biblioteca Motion.
- **Motion / CSS:** `animate`, `motion` y `apple-design` si están disponibles. `motion` es una skill para la biblioteca Motion, antes Framer Motion, y CSS; no es la skill de LottieFiles.
- **GSAP:** [core](sources/gsap/gsap-core/GUIDE.md), [secuencias](sources/gsap/gsap-timeline/GUIDE.md), [scroll](sources/gsap/gsap-scrolltrigger/GUIDE.md), [React](sources/gsap/gsap-react/GUIDE.md), [rendimiento](sources/gsap/gsap-performance/GUIDE.md) y [otros plugins](sources/gsap/gsap-plugins/GUIDE.md). Usa la guía específica que requiera la escena y verifica la API y versión reales.
- **Pulido y UX:** `emil-design-eng`, `break-ui` o `review-animations` cuando estén disponibles y aporten. Sus reglas tajantes se evalúan en contexto.
- **Texto de marketing:** `copywriting` si está disponible. No inventes beneficios o métricas.

## Procedencia de las copias

- Anthropic `anthropics/skills`, frontend-design, commit `ca45fc496a3436251f191354091d557da31c15b5`: https://github.com/anthropics/skills/tree/ca45fc496a3436251f191354091d557da31c15b5/skills/frontend-design
- GreenSock `greensock/gsap-skills`, commit `aed9cfd3277740755f6bfc1155c7aa645403b760`: https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760/skills
- LottieFiles `LottieFiles/motion-design-skill`, commit `f9a8a041b85185ee4881b3471d3415e939aac772`: https://github.com/LottieFiles/motion-design-skill/tree/f9a8a041b85185ee4881b3471d3415e939aac772/skills/motion-design

Se renombraron los archivos de entrada `SKILL.md` a `GUIDE.md` para mantener estas fuentes como referencias y evitar descubrirlas como skills automáticas. Revisa la documentación oficial si necesitas información posterior a esos commits.
