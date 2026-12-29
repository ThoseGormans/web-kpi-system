# Install or update Web KPI System

[Web KPI System](../README.md) · [All guides](README.md) · [First review](BEGINNERS-GUIDE.md#start-the-guided-review) · [Help](HELP.md)

**Want to see a dashboard first?** [Try a sample](#get-the-files) in your browser. You can explore it before installing anything.

## Get the skill

Open the [Web KPI System ZIP](../downloads/web-kpi-system.zip). On GitHub, select **Download raw file**. Sign in if GitHub asks you to.

| Where you work | What to do with the ZIP |
| --- | --- |
| Codex or Claude Code | Extract it. [Copy the skill folder](#choose-where-to-install-the-skill) to your computer or project. |
| Claude in a browser | Keep it zipped. [Upload it in Claude](#use-claude-in-a-web-browser). |
| Another assistant | [Give it the complete skill folder](#use-another-assistant). |
| You already have the skill | [Update the copy you use](#update-an-existing-installation). |

## What the assistant needs

Start with a question, a few notes or a report you have permission to share. You decide which records and project files the assistant can read. Keep customer details and passwords private.

<details>
<summary>Tools for optional files</summary>

The standard review needs no PDF tool. For an illustrated PDF, the assistant uses [Python 3 and ReportLab](../skills/web-kpi-system/references/illustrated-pdf.md).

The assistant uses Python 3 to make an editable offline dashboard and compare saved reviews. You can open the finished dashboard in your browser.

</details>

## Choose where to install the skill

**Codex and Claude Code** use a folder called `web-kpi-system`. Choose the personal location to use it in several projects. Choose the project location to use it in just one.

| Assistant | Personal folder | Folder in the project |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` |

The symbol `~` means your home folder. On Windows, type `%USERPROFILE%` in the File Explorer address bar and press **Enter**.

1. Extract the skill ZIP. Open the folder that contains `SKILL.md`.
2. Open the location from the table. Create any missing folders. If the skill is already there, follow the [update steps](#update-an-existing-installation).
3. Copy the entire `web-kpi-system` folder there. Keep `LICENSE` and `CITATION.cff` with it.
4. Check that the copied folder contains `SKILL.md`, `agents`, `assets`, `references` and `scripts`.
5. Open your project in a new session and [test the skill](#test-the-installation).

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

**What success looks like** · The assistant suggests a useful number, such as confirmed bookings, and explains what counts. Your app stays closed. You’re ready for your [first guided review](BEGINNERS-GUIDE.md#start-the-guided-review).

If the assistant cannot find the skill, check whether `web-kpi-system` contains another folder with the same name. Correct the path to `SKILL.md` before restarting the assistant.

## Use Claude in a web browser

1. Download the [skill ZIP](../downloads/web-kpi-system.zip) as described above. Keep it as a ZIP file.
2. In Claude, open **Customize → Skills**.
3. Select **+ → Create skill → Upload a skill**.
4. Upload `web-kpi-system.zip`.
5. Turn on the skill.
6. In a new chat, ask **“Use Web KPI System. Suggest one number to track for a fictional booking app. Explain what to count.”**

For a project review in a web chat, share only the files or notes you may upload. To examine files on your computer, open the local project in Codex or Claude Code.

If the upload option is missing, review the settings for skills and file creation. [Claude Help Center](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Use another assistant

Give the assistant access to the whole skill folder. Ask it to follow [SKILL.md](../skills/web-kpi-system/SKILL.md) for your task.

The assistant uses the [reference guides](../skills/web-kpi-system/references/) for the steps you request. Its checks depend on the files, screens, and tools it can use. You can start with a [fictional example](EXAMPLE.md).

## Update an existing installation

Use the location your assistant already reads. For example, an earlier Codex installation can be in `~/.codex/skills/`.

1. Keep your private review folder and latest saved dashboard outside the skill folder.
2. Move the old skill folder to a backup location outside all skill directories.
3. Copy the new `web-kpi-system` folder into the original location.
4. Repeat the [installation test](#test-the-installation).

If the check fails, move the new copy out of the skill directory. Restore the old folder from your backup.

Keep only 1 active copy for each assistant. An update leaves your previous decisions in effect for their recorded scope.

## Choose what happens next

- **Try a sample.** [Open the store](EXAMPLES.md#try-the-store) without connecting your records.
- **Check new pages.** Say **“Check for new KPIs whenever we change a page.”** The assistant can [save your choice](MAINTENANCE.md#check-every-page-change) for future work. Installing the skill starts no background checks.
- **Use your own numbers.** [Ask AI to guide live setup](LIVE-DASHBOARD.md). It can suggest a plan before you give it access to any business records.

## Get the files

The full project includes the examples, tests and guides. These are separate from the small skill ZIP.

1. Open the [project on GitHub](https://github.com/ThoseGormans/web-kpi-system). Choose the same branch as this guide, then select **Code → Download ZIP**.
2. Extract the ZIP. Open the extracted project folder.
3. Open a sample in your browser. If you see code, right-click the file and choose **Open with** followed by your browser.

| Try this | File inside the project |
| --- | --- |
| [Add a number to a store dashboard](BEGINNERS-GUIDE.md#try-the-sample) or [try the Returns suggestions](MAINTENANCE.md#try-a-suggestion) | `examples/store.html` |
| [Compare six months of subscription payments](CHART-EXAMPLES.md) | `examples/service.html` |
| [Check an inventory total](../examples/inventory-guide.md) | `examples/inventory.html` |
| [Find out why two reports disagree](EXAMPLE.md) | `skills/web-kpi-system/assets/dashboard.html` |

The examples use fictional records and work offline. To install from this download, open the `skills` folder and [copy the skill](#choose-where-to-install-the-skill).

[Start a review](BEGINNERS-GUIDE.md#start-the-guided-review) · [See all examples](EXAMPLES.md)
