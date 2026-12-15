# Caba’s Agent Skills

[Español](README.es.md) · [Source ledger](docs/sources.md) · [Evaluation](docs/evaluation.md) · [Weekly review](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml)

[![Checks](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/ci.yml/badge.svg)](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/ci.yml)
[![Source radar](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml/badge.svg)](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml)

Two core skills for Codex and Claude Code, plus an optional research skill. The instructions are in Spanish. Each command opens short local guides for a specific decision. The agents only load them on request.

For new designs the agent asks for existing brand assets, studies comparable public flows and presents three visually distinct proposals before coding. It uses approved material when available and ImageGen when the user confirms there are no images. Choose a direction or delegate the choice. An approved composition stays in place during edits. [Process and evidence](docs/exploracion.md). A design review starts with a practical question. If you cover the logo, what still connects the page to this product? [See the examples and counterexamples](docs/criterio.md).

| Skill | Task | Example of the decision it changes |
|---|---|---|
| `caba-diseno` | [Art direction](skills/caba-diseno/references/direccion.md) · [Commerce](skills/caba-diseno/references/compra.md) · [Controls](skills/caba-diseno/references/controles.md) · [Product UI](skills/caba-diseno/references/ui.md) · [Interaction](skills/caba-diseno/references/motion.md) · [Motion graphics](skills/caba-diseno/references/video.md) | Test whether an eye-catching headline still says anything when its styling is removed. |
| `caba-repo` | [Maintenance](skills/caba-repo/references/repo.md) · [Access control](skills/caba-repo/references/access.md) · [Testing](skills/caba-repo/references/test.md) | Test a calculation against a value obtained independently of the production code. |
| `caba-investiga` (optional) | [Evidence and comparisons](skills/caba-investiga/references/evidencia.md) | Trace two newsletters back to a single announcement before claiming independent confirmation. |

## Try it in one minute

macOS or Linux, Git and Python 3.10+. No packages, API key or agent account required for the offline demo.

```sh
git clone https://github.com/caballeroisbej/cabas-agent-skillset.git
cd cabas-agent-skillset
python3 -m lab.demo
python3 -m unittest discover -s tests
```

The demo measures input bytes, recomputes the scores from stored judgments and simulates a license change. To install, inspect `sh install.sh --list` and run `sh install.sh`. Restart the client. Use `$caba-diseno` or `$caba-repo` in Codex, `/caba-diseno` or `/caba-repo` in Claude Code. Keep the checkout in place. Add research with `sh install.sh --skill caba-investiga`. [Options, updates and removal](README.es.md#instalar).

## What the experiment showed

In [eleven paired planning cases](docs/refinement.md), v1.2 earned 19/21 and v1.3 earned 20/21. Only the record of a design choice improved. Both kept useful conventions. Human visual preference remains unmeasured.

In [eight planning cases](docs/design-flow.md) the prior version met 10 of 15 criteria and the new version met 14. These scores measure decisions described in text. [Limits and examples](docs/exploracion.md).

In the [mobile quote experiment](docs/direccion.md#ensayo-de-una-cotización-móvil), all three versions completed the flow in Chromium and WebKit, including a blocked clipboard. All three placed a photo above the form on mobile. Only one kept the full action in view at 320 × 740. The experiment did not measure preference or sales.

Before the art direction update, the [matched study](docs/transfer.md) scored 15 of 21 checks without guidance, 18 with v1 and 21 with the revision. One model generated and graded the responses in separate sessions. A [second experiment](docs/ensayos.md) built seven local HTML pages. Similar layouts persisted even when typography and color changed. The repository includes prompts and a record of the observations. Personal feedback and renders stay local.

On seven synthetic planning tasks repeated twice, two blinded model graders credited 19/26 criteria without guidance and 22/26 with the pilot. A shorter variant scored 13/13 once. Two motion checks were revised and tested on fresh cases. These small samples cannot establish an effect on shipped software or visual quality. [Read every answer](evals/trial.json) or [inspect the scores](docs/results.md).

## How it stays current

A weekly [read-only workflow](.github/workflows/radar.yml) compares 40 documents from 27 repositories, checks license bytes, searches GitHub and drafts experiments from a fixed vocabulary. Each patch has source links and a test. Human review separates discovery from installation.

[Research](docs/research.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [History](CHANGELOG.md) · [MIT](LICENSE)
