# Caba’s Agent Skills

[Inicio](README.md) · [Fuentes y licencias](docs/sources.md) · [Investigación](docs/research.md) · [Resultados](docs/results.md)

Dos comandos principales y uno opcional. Las guías se cargan bajo pedido. En una web nueva se define la dirección de arte antes de construir. La guía de compra se añade cuando hay una venta o cotización. Una corrección puntual conserva el diseño aprobado.

[Tres cotizaciones en dos motores](docs/direccion.md#ensayo-de-una-cotización-móvil) · [Qué detectamos al comparar siete páginas](docs/ensayos.md) · [Cómo revisamos las veinte fuentes](docs/criterio.md) · [Prueba con y sin guía](docs/transfer.md)

| En Codex | En Claude Code | Elige según la decisión |
|---|---|---|
| `$caba-diseno` | `/caba-diseno` | [Interfaz](skills/caba-diseno/references/ui.md), [dirección visual](skills/caba-diseno/references/arte.md), [diagramas](skills/caba-diseno/references/mapa.md), [interacción](skills/caba-diseno/references/motion.md) o [motion graphics](skills/caba-diseno/references/video.md) |
| `$caba-repo` | `/caba-repo` | [Cambios y CI](skills/caba-repo/references/repo.md), [contratos](skills/caba-repo/references/cambio.md), [permisos](skills/caba-repo/references/access.md) o [pruebas](skills/caba-repo/references/test.md) |
| `$caba-investiga` | `/caba-investiga` | [Comprobar tendencias, fuentes y cifras](skills/caba-investiga/references/evidencia.md). Opcional. |

## Antes de escribir la primera pantalla

Con `$caba-diseno`, el agente pregunta por los materiales de marca que aún no conoce. Pueden estar en Drive, una carpeta o adjuntos. Después estudia referentes y muestra **tres propuestas visuales antes de programar**. Usa los recursos reales cuando existen y recurre a ImageGen cuando confirmas que faltan imágenes. Puedes elegir o combinar propuestas para desarrollar una sola versión. Si le delegas la elección, decide y sigue. Conserva en el proyecto una guía editable. Una portada ya aprobada se respeta.

[Cómo se trabaja con material real, incompleto o ausente](docs/exploracion.md) · [Ocho pruebas de decisión](docs/design-flow.md)

La guía de [compra](skills/caba-diseno/references/compra.md) separa elegir, revisar, enviar y confirmar. La de [controles](skills/caba-diseno/references/controles.md) diferencia el aspecto de una opción del de la acción principal. [Referentes y pruebas de usabilidad](docs/direccion.md).

## Comparar y refinar

Conserva la opción aprobada al mostrar alternativas. Para decidir si sobra un recurso, compara qué cambia al retirarlo en la tarea, la orientación o la identidad de marca. [Ejemplos y límites](docs/criterio.md) · [Once pares de respuestas](docs/refinement.md).

## Cómo pedirlo

```text
$caba-diseno Diseña una web para solicitar un servicio desde el teléfono.
Define la marca antes del código. Quiero poder corregir el pedido antes de enviarlo.

$caba-diseno Ocupa la skill de diseño en esta pantalla. Conserva el buscador.
Quiero distinguir qué tren me permite llegar antes de las 9 aunque falte el andén.

$caba-diseno Revisa la pieza a 25 fps. La locución va a cambiar.
Define cómo mover el corte sin tener que retocar todas las capas.

$caba-repo Este test de guardado pasa incluso cuando falla la escritura.
Corrígelo con datos ficticios y comprueba que la prueba detecte el fallo.
```

En Claude Code empieza con la barra. Para garantizar la activación escribe el comando explícito en ambos clientes. Una petición en lenguaje natural por sí sola depende del agente. Cada guía conserva el alcance de la tarea, sin instalar herramientas ni añadir instrucciones a sesiones futuras.

## Preferencias de diseño

Puedes decir «$caba-diseno Recuerda que me estorban las fotos inclinadas, excepto cuando muestran el ángulo de una pieza». Pide olvidar un criterio por su nombre o corregir su alcance. La [guía de preferencias](skills/caba-diseno/references/gusto.md) separa el comentario sobre una pieza de un criterio reutilizable.

La copia nueva empieza sin perfil y con el aprendizaje desactivado. Si pides activarlo, la skill puede recordar tus críticas explícitas cuando la usas. El agente debe guardar el cambio y verificarlo. No hay observación en segundo plano. El perfil se comparte entre clientes que usan la misma copia. El encargo actual tiene prioridad. Está excluido de Git y el radar, pero un respaldo de la carpeta podría incluirlo. Evita datos sensibles.

Desde la raíz del repositorio puedes inspeccionarlo, activar o pausar el aprendizaje y retirar una clave. Pausar conserva los criterios ya guardados.

```sh
python3 -I skills/caba-diseno/scripts/gusto.py ver
python3 -I skills/caba-diseno/scripts/gusto.py aprender si
python3 -I skills/caba-diseno/scripts/gusto.py aprender no
```

Para retirar un criterio usa `python3 -I skills/caba-diseno/scripts/gusto.py quitar CLAVE`. Hay espacio para seis criterios breves. Si se alcanza el límite, consolida los que coincidan. No se borra ninguno por antigüedad.

## Instalar

Con Git y Python 3.10 o posterior en macOS o Linux, desde una ubicación estable.

```sh
git clone https://github.com/caballeroisbej/cabas-agent-skillset.git
cd cabas-agent-skillset
sh install.sh --list
sh install.sh
```

La instalación normal enlaza diseño y repositorios. Añade investigación con `sh install.sh --skill caba-investiga` o instala las tres con `sh install.sh --skill all`.

Para instalar solo diseño en Codex usa `sh install.sh --agent codex --skill caba-diseno`. Se admiten `--agent claude` y `--skill caba-repo`. Reinicia el cliente después de cambiar el catálogo.

El instalador enlaza las entradas en `~/.agents/skills` para Codex y `~/.claude/skills` para Claude Code, respetando `CLAUDE_CONFIG_DIR`. Conserva esta carpeta porque los enlaces apuntan a ella. Una colisión impide la instalación. Las instrucciones de uso explícito están en `agents/openai.yaml` y en la cabecera de cada entrada de Claude. No hay hooks ni cambios de preferencias.

Si vienes de la versión de un solo comando, usa su desinstalador desde la copia anterior antes de retirarla. Las entradas actuales tienen nombres nuevos. La instalación nunca borra versiones anteriores.

## Actualizar y retirar

Revisa los cambios antes de actualizar la copia que utilizan tus agentes.

```sh
git fetch origin
git diff HEAD..origin/main -- skills clients install.py
git merge --ff-only origin/main
python3 -m lab.build --check
sh install.sh --list
```

Al actualizar en el mismo directorio los enlaces siguen vigentes. Para desconectar las dos principales usa `sh uninstall.sh`. Para retirar también investigación usa `sh uninstall.sh --skill all`. Desinstalar conserva las preferencias en esta copia. Los mismos filtros de agente y skill sirven para quitar solo una. El desinstalador solo retira enlaces a esta copia.

## Qué se actualiza en la nube

Los martes a las 13:37 UTC el [radar de fuentes](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml) compara 40 documentos de 27 repositorios y sus licencias, busca candidatos en siete áreas, entre ellas Unslop y conversión, y publica una revisión en el resumen de ejecución. El artefacto `source-review` conserva los hashes y los parches durante 35 días. Los parches son alternativas individuales. Su aplicación requiere revisión y una nueva evaluación. El proceso funciona con el Mac apagado. GitHub puede [suspender el cron tras 60 días de inactividad](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). Para reactivarlo usa **Actions → source radar → Enable workflow** y luego **Run workflow**.

## Demostración reproducible

```sh
python3 -m lab.demo
python3 -m lab.trial current --followup
python3 -m unittest discover -s tests -v
```

La demo muestra el coste en bytes, vuelve a sumar las evaluaciones archivadas y simula qué pasa cuando cambia una licencia. No consulta modelos ni descarga repositorios. [Cómo repetir el estudio](docs/evaluation.md) · [Cómo generar y revisar propuestas](CONTRIBUTING.md).
