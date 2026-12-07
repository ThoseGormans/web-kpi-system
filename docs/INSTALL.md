# Install or update Web KPI System

[Overview](../README.md) · [Owner’s guide](BEGINNERS-GUIDE.md) · [Help](HELP.md)

To install the skill, copy the complete [web-kpi-system folder](../skills/web-kpi-system/). If you already have a [dashboard file](DASHBOARD.md), open it in your browser. You can edit it without installing the skill.

Use the repository ZIP only to get the complete skill and the examples. In phase 5, the assistant creates your private `KPI-dashboard.html` and `IMPLEMENTATION.md` separately.

## Get the files

1. Open the [repository](https://github.com/ThoseGormans/web-kpi-system) with a GitHub account that has access.
2. Select **Code → Download ZIP** on `main`.
3. Extract the archive.
4. If you want to install the skill, open the `skills` folder in the extracted repository.

To try the [chart examples](CHART-EXAMPLES.md), open `examples/store.html` or `examples/service.html` in your browser. Both files work offline. The `examples`, `tests`, and `docs` folders are outside the skill.

For a household inventory, open `examples/inventory.html`. The [sample guide](../examples/inventory-guide.md) explains where the totals came from.

## Choose where to install the skill

Choose 1 destination. A personal installation makes the skill available across projects. A project installation adds files to that project.

| Assistant | Personal folder | Folder in the project |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` |

The symbol `~` means your home folder. On Windows, enter `%USERPROFILE%` in the File Explorer address bar to open that folder.

1. If the destination already contains this skill, use the [update procedure](#update-an-existing-installation).
2. If the destination folder does not exist, create it.
3. Copy `web-kpi-system` from the extracted `skills` folder into the destination.
4. Check that `web-kpi-system` contains `SKILL.md`, `agents`, `assets`, `references`, and `scripts`.
5. Open a new session in your assistant.

For example, a personal Codex installation contains `~/.agents/skills/web-kpi-system/SKILL.md`.

## Check the installation

In **Codex**, send this request.

> Explain $web-kpi-system with a fictional example. Do not open an application.

In **Claude Code**, enter this command.

```text
/web-kpi-system Explain the review with a fictional example. Do not open an application.
```

The assistant should explain how it checks an existing measure and when it asks for a decision. It should leave your application closed.

When you are ready to examine a project, try the [full review and build](BEGINNERS-GUIDE.md#start-the-guided-review).

If the assistant cannot find the skill, check for an extra `web-kpi-system` folder around `SKILL.md`. Restart the assistant after you correct the path.

## Use another assistant

Give the assistant access to the whole skill folder. Ask it to follow [SKILL.md](../skills/web-kpi-system/SKILL.md) for your task.

The [references folder](../skills/web-kpi-system/references/) contains 9 files. These 4 explain how to use project evidence in your dashboard.

- [Sources](../skills/web-kpi-system/references/sources.md) explains how to trace each measure to its records.
- [Phase 5](../skills/web-kpi-system/references/phase-5.md) explains how to use the findings and ask about your choices.
- [Dashboard](../skills/web-kpi-system/references/dashboard.md) explains how to prepare and check the file.
- [Hosting](../skills/web-kpi-system/references/hosting.md) explains how to prepare instructions for your environment.

Available checks depend on the assistant’s access to files, screens, and tools. You can start with the [fictional example](EXAMPLE.md).

## Update an existing installation

Use the location your assistant already reads. For example, an earlier Codex installation can be in `~/.codex/skills/`.

1. Save your current review status in a private location outside the skill folder.
2. Move the old skill folder to a backup location outside all skill directories.
3. Copy the new `web-kpi-system` folder into the original location.
4. Repeat the [installation check](#check-the-installation).

If the check fails, move the new copy out of the skill directory. Restore the old folder from your backup.

Keep only 1 active copy for each assistant. An update leaves your previous decisions in effect for their recorded scope.
