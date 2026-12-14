# Contributing

Describe the task that improves and give a before-and-after example. Keep the [entry point](skills/skillset-desarrollo/SKILL.md) short and put detailed examples in its references. Update the Claude entry too.

## Local checks

```sh
bash -n install.sh && bash -n uninstall.sh
python3 tests/test_install.py
```

The suite checks opt-in activation, the two entries, migration of old configuration, repeat installation and removal in a temporary home. When changing migration logic, include a case where unrelated settings must survive.

## External material

Check redistribution rights and record the source and revision in [fuentes.md](skills/skillset-desarrollo/references/fuentes.md). Review the diff for unexpected instructions and network access. The legacy manifest and routing tests do not drive the current installer.
