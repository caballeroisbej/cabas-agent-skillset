# Decisiones iniciales de diseño del sistema

Esta página conserva el alcance del piloto. La [revisión de veinte proyectos](criterio.md) documenta los cambios posteriores.

## Punto de partida

Investigación inicial del 14 de diciembre de 2026, **16:11:44 a 16:21:51 UTC** (10 min 07 s hasta disponer del checkout nuevo). Tres líneas de investigación en paralelo cubrieron diseño y movimiento, evidencia e ingeniería, e inventario de instalaciones. Se contrastaron fuentes en GitHub, licencias de archivo o raíz y revisiones de las ramas principales. Después se hicieron pruebas de texto y validación de la implementación.

La pregunta es qué conocimiento adicional cambia una decisión difícil sin arrastrar un procedimiento completo. Se separaron producto y movimiento de mantenimiento y verificación. Cada entrada remite a tres lecturas independientes. La arquitectura sigue la [especificación Agent Skills](https://agentskills.io/specification), la política de [Codex](https://learn.chatgpt.com/docs/build-skills) y el control de invocación de [Claude Code](https://code.claude.com/docs/en/skills).

Las búsquedas de “Cavas Agent Skills”, “Cabas Agent Skills”, “Caba’s Agent Skillset” y variantes con guiones identificaron el repositorio de este proyecto y [un fork](https://github.com/DanielHermosilla/cabas-agent-skillset). No se contó el fork como evidencia independiente. El resultado [Cavas Skill](https://www.skillsdirectory.com/skills/modbender-cavas-skill) se orientaba a piezas estáticas.

## Qué justifica la selección

- [SkillsBench v4](https://arxiv.org/abs/2602.12670v4) compara 87 tareas y 18 configuraciones. Reporta +16,6 puntos porcentuales en promedio con guías seleccionadas y mejores resultados para conjuntos acotados. [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401v1) muestra resultados más modestos e incompatibilidades. Ni las cifras ni el número de módulos garantizan mejoras aquí.
- [Agent Skills Can Be Harmful](https://arxiv.org/abs/2608.11888) separa fallos funcionales y coste adicional de procedimientos. [What Makes an Agent Skill Effective?](https://arxiv.org/abs/2612.12725) estudia omisiones por sección. Estas observaciones motivaron los controles, la ablación y la publicación de retrocesos.
- [Vercel](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) obtuvo mejores resultados con un índice persistente para una versión concreta de Next.js. [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) advierte de trabajo extra en otros entornos. Las instrucciones propias de un repositorio siguen siendo una buena ubicación para comandos específicos de ese proyecto.
- [WiserUI-Bench](https://aclanthology.org/2026.acl-long.2049/) distingue preferencia visual y comportamiento. [Agent Skills](https://agentskills.io/skill-creation/evaluating-skills) y [OpenAI](https://developers.openai.com/blog/eval-skills) motivan el uso de pares, criterios observables y validación de artefactos. [From Registry to Repository](https://arxiv.org/abs/2607.00911) estudia la escasa revisión posterior a la adopción.

## Normas y comprobaciones adicionales

Las [17 fuentes con versión](sources.md) sustentan el contenido práctico. Las siguientes referencias vivas se verificaron el 14 de diciembre y se revisan aparte del radar.

| Decisión | Referencia |
|---|---|
| Reflujo de contenido a 320 píxeles CSS y excepción bidimensional | [WCAG 2.2 · 1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) |
| Mantener el fondo inerte y restablecer el foco | [WAI · Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) |
| Hacer prescindible el movimiento no esencial y conservar continuidad | [WCAG 2.2 · 2.3.3, nivel AAA](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) y [MDN · reverse](https://developer.mozilla.org/en-US/docs/Web/API/Animation/reverse) |
| Relacionar índice local, primer cuadro y final | [Remotion · useCurrentFrame](https://www.remotion.dev/docs/use-current-frame) |
| Comprobar índices y árboles por separado | [Git · diff](https://git-scm.com/docs/git-diff) |
| Revalidar acceso y medirlo con datos ficticios (access.1 y access.2) | [OWASP · Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) y [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) |
| Esperar resultados observables | [Playwright · Best Practices](https://playwright.dev/docs/best-practices) y [Page](https://playwright.dev/docs/api/class-page) |
| Mantener el workflow de lectura y las acciones fijadas | [GitHub · Secure use](https://docs.github.com/en/actions/reference/security/secure-use) |

## Conflictos que cambiaron la implementación

**Tooltips.** [Animate](https://github.com/emilkowalski/skills/blob/8660acef2380863cd8a6f40febd208e4f396d0d2/skills/animate/SKILL.md#L127) propone 125–200 ms. [LottieFiles](https://github.com/LottieFiles/motion-design-skill/blob/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb/skills/motion-design/SKILL.md#L131) sugiere 80–120 ms. Se eligió partir de la frecuencia, el recorrido y los tiempos del producto.

**Persistencia.** [Webapp Testing](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md#L60) aconseja esperar inactividad de red. Playwright desaconseja usarla como indicador de preparación. La guía pide observar la operación y releer el registro.

**Motion graphics.** Se optó por una marca temporal y un reloj explícito. [GSAP Timeline](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-timeline/SKILL.md) es útil para una implementación con GSAP. [HyperFrames](https://github.com/heygen-com/hyperframes/blob/e7dd4e6c11a1b2fbc02d2946840625f55c036794/skills/hyperframes/SKILL.md) incorpora un flujo de herramientas y telemetría que no se necesita para ese criterio. Las licencias de las guías no autorizan por sí mismas motores ni recursos.

**Dependencias y estilo.** Se dejaron fuera los hooks y preferencias generales de [Taste](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md), el buscador de [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/dc798091282c826f85948d65968ac75492e62b9d/.claude/skills/ui-ux-pro-max/SKILL.md) y la carga remota de [Motion AI Kit](https://github.com/motiondivision/ai-kit/blob/293de53a125d2f1626a5a315fe33d99b0b5349a6/plugins/motion/skills/motion/SKILL.md). Nada se instala desde los repositorios evaluados.
