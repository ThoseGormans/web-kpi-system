# Install or update Web KPI System

[Overview](../README.md) · [Start your first review](BEGINNERS-GUIDE.md#start-the-guided-review) · [Help](HELP.md)

To use the skill in your own project, download the ZIP file. Copy the `web-kpi-system` folder to the location for your assistant.

To see a sample first, open the [findings report](../examples/booking-findings.pdf). To try an example dashboard, download the ZIP and follow [Get the files](#get-the-files).

## What the assistant needs

In phase 1, the assistant creates a private report in Portable Document Format (PDF). The supplied tool requires Python 3 and ReportLab. The assistant can use another trusted local PDF tool.

The assistant needs a tool to open and inspect each page. You receive the report (`KPI-FINDINGS.pdf`) and the list of measures (`KPI-REGISTER.md`). See [help with missing files](HELP.md#where-are-my-phase-1-findings).

In phase 6, the assistant uses Python 3 to build the optional dashboard. You can open the finished file in your browser.

## Get the files

1. Open the [project on GitHub](https://github.com/ThoseGormans/web-kpi-system).
2. Select **Code → Download ZIP** on `main`.
3. Extract the archive.
4. If you want to install the skill, open the `skills` folder in the extracted repository.

To try the [chart examples](CHART-EXAMPLES.md), open `examples/store.html` or `examples/service.html` in your browser. Both files work offline. The `examples`, `tests`, and `docs` folders are outside the skill.

For a household inventory, open `examples/inventory.html`. The [sample guide](../examples/inventory-guide.md) explains where the totals came from.

## Choose where to install the skill

To use the skill in several projects, choose the personal folder. To use it in 1 project, choose the folder in that project.

| Assistant | Personal folder | Folder in the project |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` |

The symbol `~` means your home folder. On Windows, enter `%USERPROFILE%` in the File Explorer address bar to open that folder.

1. If the destination already contains this skill, use the [update procedure](#update-an-existing-installation).
2. If the destination folder does not exist, create it.
3. Copy `web-kpi-system` from the extracted `skills` folder into the destination.
4. Look in `web-kpi-system` for `SKILL.md`, `agents`, `assets`, `references`, and `scripts`.
5. Open a new session in your assistant.

For example, a personal Codex installation contains `~/.agents/skills/web-kpi-system/SKILL.md`.

<a id="check-the-installation"></a>

## Test the installation

In **Codex**, send this request.

> Use $web-kpi-system to suggest 1 KPI for a fictional booking app. Explain what to count. Use the example only.

In **Claude Code**, enter this command.

```text
/web-kpi-system Suggest 1 KPI for a fictional booking app. Explain what to count. Use the example only.
```

A key performance indicator (KPI) measures progress toward a goal. The assistant should suggest a measure, such as confirmed bookings. It should explain what to count and leave your app closed.

When you are ready to examine a project, start with the [app description and phase 1 review](BEGINNERS-GUIDE.md#start-the-guided-review).

If the assistant cannot find the skill, look for an extra `web-kpi-system` folder around `SKILL.md`. Restart the assistant after you correct the path.

## Use another assistant

Give the assistant access to the whole skill folder. Ask it to follow [SKILL.md](../skills/web-kpi-system/SKILL.md) for your task.

The assistant uses the [reference guides](../skills/web-kpi-system/references/) for the steps you request. Its checks depend on the files, screens, and tools it can use. You can start with a [fictional example](EXAMPLE.md).

## Update an existing installation

Use the location your assistant already reads. For example, an earlier Codex installation can be in `~/.codex/skills/`.

1. Save your current review status in a private location outside the skill folder.
2. Move the old skill folder to a backup location outside all skill directories.
3. Copy the new `web-kpi-system` folder into the original location.
4. Repeat the [installation test](#test-the-installation).

If the check fails, move the new copy out of the skill directory. Restore the old folder from your backup.

Keep only 1 active copy for each assistant. An update leaves your previous decisions in effect for their recorded scope.
