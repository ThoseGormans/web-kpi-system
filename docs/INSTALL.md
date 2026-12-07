# Install or update Web KPI System

[Overview](../README.md) · [Start your first review](BEGINNERS-GUIDE.md#start-the-guided-review) · [Help](HELP.md)

On GitHub, sign in with an account that has access to this project. Open the [skill ZIP](../downloads/web-kpi-system.zip) and select **Download raw file**.

For Codex or Claude Code, extract the ZIP. Copy the whole `web-kpi-system` folder to the [location for your assistant](#choose-where-to-install-the-skill).

For Claude in a web browser, use the [upload steps](#use-claude-in-a-web-browser). For examples, open the [findings report](../examples/booking-findings.pdf) or [get the full project](#get-the-files).

## What the assistant needs

In phase 1, you receive a private report in Portable Document Format (PDF). The supplied PDF tool requires Python 3 and ReportLab. The assistant can also use another trusted local PDF tool.

The assistant needs a tool to open and inspect each page. You receive the report (`KPI-FINDINGS.pdf`) and the list of measures (`KPI-REGISTER.md`). See [help with missing files](HELP.md#where-are-my-phase-1-findings).

In phase 6, the assistant uses Python 3 to build the optional dashboard. You can open the finished file in your browser.

## Get the files

Use the full project ZIP for the examples, tests, and guides.

1. Open the [project on GitHub](https://github.com/ThoseGormans/web-kpi-system).
2. Select **Code → Download ZIP** on `main`.
3. Extract the archive.
4. If you want to install the skill, open the `skills` folder in the extracted repository.

To try the [chart examples](CHART-EXAMPLES.md), open `examples/store.html` or `examples/service.html` in your browser. Both files work offline. The `examples`, `tests`, and `docs` folders are outside the skill.

For a household inventory, open `examples/inventory.html`. The [sample guide](../examples/inventory-guide.md) explains where the totals came from.

## Choose where to install the skill

Choose the personal folder if you use the skill in several projects on your computer. For 1 project, install it in that project's folder.

| Assistant | Personal folder | Folder in the project |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` |

The symbol `~` means your home folder. On Windows, enter `%USERPROFILE%` in the File Explorer address bar to open that folder.

1. If the destination already contains this skill, use the [update procedure](#update-an-existing-installation).
2. If the destination folder does not exist, create it.
3. Copy the complete `web-kpi-system` folder into the destination. Keep `LICENSE` and `CITATION.cff` with the skill.
4. Open the copied folder. Make sure that `SKILL.md`, `agents`, `assets`, `references`, and `scripts` are inside it.
5. Open your project in a new session.

For a project installation, the instruction file has one of these paths.

- Codex uses `.agents/skills/web-kpi-system/SKILL.md`.
- Claude Code uses `.claude/skills/web-kpi-system/SKILL.md`.

If you use both assistants, copy the same skill folder to each assistant’s destination.

<a id="check-the-installation"></a>

## Test the installation

In **Codex**, type `$` to find the skill. Select `web-kpi-system` or send this request.

> Use $web-kpi-system to suggest 1 KPI for a fictional booking app. Explain what to count. Use the example only.

In **Claude Code**, type this command in the chat.

> /web-kpi-system Suggest 1 KPI for a fictional booking app. Explain what to count. Use the example only.

A key performance indicator (KPI) measures progress toward a goal. In this test, the assistant should suggest a measure such as confirmed bookings and explain what to count. Your app should stay closed.

When you are ready to examine a project, start with the [app description and phase 1 review](BEGINNERS-GUIDE.md#start-the-guided-review).

If the assistant cannot find the skill, check whether `web-kpi-system` contains another folder with the same name. Correct the path to `SKILL.md` before restarting the assistant.

## Use Claude in a web browser

1. Download the [skill ZIP](../downloads/web-kpi-system.zip) as described above. Keep it as a ZIP file.
2. In Claude, open **Customize → Skills**.
3. Select **+ → Create skill → Upload a skill**.
4. Upload `web-kpi-system.zip`.
5. Turn on the skill.
6. In a new chat, ask **Use Web KPI System. Suggest 1 KPI for a fictional booking app. Explain what to count.**

For a project review in a web chat, share only the files or notes you may upload. To examine files on your computer, open the local project in Codex or Claude Code.

If the upload option is missing, review the settings for skills and file creation. [Claude Help Center](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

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
