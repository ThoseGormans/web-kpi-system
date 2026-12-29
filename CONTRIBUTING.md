# Contribute to Web KPI System

[Web KPI System](README.md) · [All guides](docs/README.md) · [Developer guide](docs/PROJECT.md)

## Report a problem

Name the assistant and the version or download date. Give the shortest steps that show the problem. Explain what you expected and what happened. For a wrong total, include a small example with fictional records and your calculation.

**If the issue could expose data or change who has access, use the [private reporting process](SECURITY.md).** Keep real records, downloaded dashboards and private setup plans out of public reports.

## Check a change

Edit the [shared skill](skills/web-kpi-system/) used by Codex and Claude. Follow the [language guide](skills/web-kpi-system/references/language.md) when you write for owners. Keep the license and citation with each copy.

| What changed | What to check |
| --- | --- |
| Prompts or workflow | [Run a guided review](tests/review.md#check-the-phase-1-report). Proposals stay open until the owner decides. Work on the app stays within the authorized scope. |
| Counting rules or examples | [Try a selection case](tests/discovery.md). Compare each result with the original records, including missing data and duplicate events. |
| Dashboard, setup or data access | [Run the local checks](tests/dashboard.md#run-the-developer-checks). Test the offline file and the protected view separately. |
| [Continual KPI monitoring](docs/MAINTENANCE.md) | [Compare two reviews](tests/review.md#check-phase-7). Check a one-time review, repeated page checks and turning checks off. Confirm that adding one widget leaves the other cards in place. |
| [AI-guided live setup](docs/LIVE-DASHBOARD.md) | Save a fictional plan. Verify that the suggested request works in chat without sending data from the sample. Check that the assistant reuses known settings and confirms missing choices. |
| Guides or visuals | Open the rendered pages at phone and desktop widths. Check the links, alternate text, sample values and names of controls. |

Include what you changed, the checks you ran and any checks still open. Use fictional records. A local test does not authorize publishing or access to business data.

## Update the download

The package builder reads the Git staging area. Changes left outside it will be missing from the ZIP.

1. Review the skill files you intend to distribute. When authorized, stage them with any corresponding license and citation updates.
2. Run `python tools/package_skill.py` from the repository root.
3. Run `python tools/package_skill.py --check`.
4. Include the updated [skill ZIP](downloads/web-kpi-system.zip) in the same change.
