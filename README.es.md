# Caba’s Agent Skills

[Inicio](README.md) · [Fuentes y licencias](docs/sources.md) · [Investigación](docs/research.md) · [Resultados](docs/results.md)

Dos comandos para pedir criterio adicional cuando lo necesitas. Cada uno abre una guía breve según el problema. Puedes leer las seis sin instalar nada.

| En Codex | En Claude Code | Elige según la decisión |
|---|---|---|
| `$caba-diseno` | `/caba-diseno` | [Interfaz](skills/caba-diseno/references/ui.md), [interacción](skills/caba-diseno/references/motion.md) o [motion graphics](skills/caba-diseno/references/video.md) |
| `$caba-repo` | `/caba-repo` | [Cambios y CI](skills/caba-repo/references/repo.md), [permisos](skills/caba-repo/references/access.md) o [pruebas](skills/caba-repo/references/test.md) |

## Cómo pedirlo

```text
$caba-diseno Ocupa la skill de diseño en esta pantalla. Conserva el buscador.
Quiero distinguir qué tren me permite llegar antes de las 9 aunque falte el andén.

$caba-diseno Revisa la pieza a 25 fps. La locución va a cambiar.
Define cómo mover el corte sin tener que retocar todas las capas.

$caba-repo Este test de guardado pasa incluso cuando falla la escritura.
Corrígelo con datos ficticios y comprueba que la prueba detecte el fallo.
```

En Claude Code empieza con la barra. Para garantizar la activación escribe el comando explícito en ambos clientes. Una petición en lenguaje natural por sí sola depende del agente. Cada guía conserva el alcance de la tarea, sin instalar herramientas ni añadir instrucciones a sesiones futuras.

## Instalar

Con Git y Python 3.10 o posterior en macOS o Linux, desde una ubicación estable.

```sh
git clone https://github.com/caballeroisbej/cabas-agent-skillset.git
cd cabas-agent-skillset
sh install.sh --list
sh install.sh
```

Para instalar solo diseño en Codex usa `sh install.sh --agent codex --skill caba-diseno`. Se admiten `--agent claude` y `--skill caba-repo`. Reinicia el cliente después de cambiar el catálogo.

El instalador enlaza las entradas en `~/.agents/skills` para Codex y `~/.claude/skills` para Claude Code, respetando `CLAUDE_CONFIG_DIR`. Conserva esta carpeta porque los enlaces apuntan a ella. Una colisión impide la instalación. Las instrucciones de uso explícito están en `agents/openai.yaml` y en la cabecera de cada entrada de Claude. No hay hooks ni cambios de preferencias.

Si vienes de la versión de un solo comando, usa su desinstalador desde la copia anterior antes de retirarla. Las dos entradas actuales tienen nombres nuevos. La instalación nunca borra versiones anteriores.

## Actualizar y retirar

Revisa los cambios antes de actualizar la copia que utilizan tus agentes.

```sh
git fetch origin
git diff HEAD..origin/main -- skills clients install.py
git merge --ff-only origin/main
python3 -m lab.build --check
sh install.sh --list
```

Al actualizar en el mismo directorio los enlaces siguen vigentes. Para desconectar ambas skills usa `sh uninstall.sh`. Los mismos filtros de agente y skill sirven para quitar solo una. El desinstalador solo retira enlaces a esta copia.

## Qué se actualiza en la nube

Los martes a las 13:37 UTC el [radar de fuentes](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml) compara texto y licencia, descubre candidatos y publica una revisión en el resumen de ejecución. El artefacto `source-review` conserva los hashes y los parches durante 35 días. Los parches son alternativas individuales. Su aplicación requiere revisión y una nueva evaluación. El proceso funciona con el Mac apagado. GitHub puede [suspender el cron tras 60 días de inactividad](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). Para reactivarlo usa **Actions → source radar → Enable workflow** y luego **Run workflow**.

## Demostración reproducible

```sh
python3 -m lab.demo
python3 -m lab.trial current --followup
python3 -m unittest discover -s tests -v
```

La demo muestra el coste en bytes, vuelve a sumar las evaluaciones archivadas y simula qué pasa cuando cambia una licencia. No consulta modelos ni descarga repositorios. [Cómo repetir el estudio](docs/evaluation.md) · [Cómo generar y revisar propuestas](CONTRIBUTING.md).
