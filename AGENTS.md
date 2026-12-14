# Maintaining Skillset

Start with the [usage guide](README.es.md) and [contribution checks](CONTRIBUTING.md). Keep activation explicit. The canonical entry is `skills/skillset-desarrollo/SKILL.md`. Mirror its instructions in `skills/skillset-claude/SKILL.md` and keep the Claude opt-in flag. Both entries share references.

Use `python3 tests/test_install.py` to exercise installs in a temporary home. Running the installer directly modifies live agent settings. Preserve unrelated hooks, user instructions and existing skills. The older routing pack is historical.
