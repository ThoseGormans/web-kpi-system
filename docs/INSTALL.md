# Install or update Web KPI System

[Overview](../README.md) · [Start your first review](BEGINNERS-GUIDE.md#start-the-guided-review) · [Help](HELP.md)

Install the skill to choose your first key performance indicators (KPIs) and build a dashboard. You can start with the code for your site or app.

Copy the complete [web-kpi-system folder](../skills/web-kpi-system/) from the repository ZIP.

You can read the [illustrated findings](../examples/booking-findings.pdf) and edit a [dashboard file](DASHBOARD.md) in your browser. You do not need to install anything to open these files.

## What the assistant needs

For phase 1, the assistant prepares a private report in Portable Document Format (PDF). The included builder uses Python 3 and ReportLab. The assistant can also use another trusted local PDF tool.

The assistant needs a tool to render each page for inspection. It delivers `KPI-FINDINGS.pdf` and the matching `KPI-REGISTER.md`. Both cover current tracking and recommendations.

See [what happens if export or inspection is unavailable](HELP.md#where-are-my-phase-1-findings).

For phase 6, the assistant uses Python 3 to build the optional dashboard file.

## Get the files

1. Open the [repository](https://github.com/ThoseGormans/web-kpi-system) with a GitHub account that has access.
2. Select **Code → Download ZIP** on `main`.
3. Extract the archive.
4. If you want to install the skill, open the `skills` folder in the extracted repository.

To try the [chart examples](CHART-EXAMPLES.md), open `examples/store.html` or `examples/service.html` in your browser. Both files work offline. The `examples`, `tests`, and `docs` folders are outside the skill.

For a household inventory, open `examples/inventory.html`. The [sample guide](../examples/inventory-guide.md) explains where the totals came from.

## Choose where to install the skill

If you work alone, consider a personal installation. You can use the skill across projects without adding its files to each project. Choose only 1 destination.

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

> I built a booking app with no dashboard. Use $web-kpi-system to explain how to choose my first KPI with a fictional example. Do not open an app.

In **Claude Code**, enter this command.

```text
/web-kpi-system I built a booking app with no dashboard. Explain how to choose my first KPI with a fictional example. Do not open an app.
```

The assistant should suggest a measure, such as confirmed bookings. It should explain what to count and leave your app closed.

When you are ready to examine a project, start with the [app description and phase 1 review](BEGINNERS-GUIDE.md#start-the-guided-review).

If the assistant cannot find the skill, check for an extra `web-kpi-system` folder around `SKILL.md`. Restart the assistant after you correct the path.

## Use another assistant

Give the assistant access to the whole skill folder. Ask it to follow [SKILL.md](../skills/web-kpi-system/SKILL.md) for your task.

The [references folder](../skills/web-kpi-system/references/) contains instructions for each part of the review. Start with the relevant procedure below.

- [Phase 1](../skills/web-kpi-system/references/phase-1.md) explains how to prepare and inspect the private findings report.
- [Sources](../skills/web-kpi-system/references/sources.md) explains how to trace each measure to its records.
- [Delivery](../skills/web-kpi-system/references/delivery.md) covers local implementation, validation, and release for user testing.
- [Phase 6](../skills/web-kpi-system/references/phase-6.md) explains how to use the findings to build an optional sample dashboard.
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
