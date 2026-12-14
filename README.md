# Caba’s Agent Skills

[Español](README.es.md) · [Source ledger](docs/sources.md) · [Evaluation](docs/evaluation.md) · [Weekly review](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml)

[![Checks](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/ci.yml/badge.svg)](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/ci.yml)
[![Source radar](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml/badge.svg)](https://github.com/caballeroisbej/cabas-agent-skillset/actions/workflows/radar.yml)

Two opt-in skills for Codex and Claude Code, written in Spanish. Pick a task, load one short field guide and check a concrete failure mode. Everything the agent reads ships locally.

| Skill | Task | Example of the decision it changes |
|---|---|---|
| `caba-diseno` | [Product UI](skills/caba-diseno/references/ui.md) · [Interaction](skills/caba-diseno/references/motion.md) · [Motion graphics](skills/caba-diseno/references/video.md) | Reopen a dialog during dismissal and check whether a stale callback steals focus. |
| `caba-repo` | [Maintenance](skills/caba-repo/references/repo.md) · [Access control](skills/caba-repo/references/access.md) · [Testing](skills/caba-repo/references/test.md) | Read back a saved value independently of the optimistic success message. |

## Try it in one minute

macOS or Linux, Git and Python 3.10+. No packages, API key or agent account required for the offline demo.

```sh
git clone https://github.com/caballeroisbej/cabas-agent-skillset.git
cd cabas-agent-skillset
python3 -m lab.demo
python3 -m unittest discover -s tests
```

The demo measures input bytes, recomputes the scores from stored judgments and simulates a license change. To install, inspect `sh install.sh --list` and run `sh install.sh`. Restart the client. Use `$caba-diseno` or `$caba-repo` in Codex, `/caba-diseno` or `/caba-repo` in Claude Code. Keep the checkout in place. [Options, updates and removal](README.es.md#instalar).

## What the experiment showed

On seven synthetic planning tasks repeated twice, two blinded model graders credited 19/26 criteria without guidance and 22/26 with the pilot. A shorter variant scored 13/13 once. Two motion checks were revised and tested on fresh cases. These small samples cannot establish an effect on shipped software or visual quality. [Read every answer](evals/trial.json) or [inspect the scores](docs/results.md).

## How it stays current

A weekly [read-only workflow](.github/workflows/radar.yml) compares 17 documents from 13 repositories, checks license bytes, searches GitHub and drafts experiments from a fixed vocabulary. Each patch has source links and a test. Human review separates discovery from installation.

[Research](docs/research.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [History](CHANGELOG.md) · [MIT](LICENSE)
