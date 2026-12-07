# Contribute to Web KPI System

Describe the problem, the assistant you used, and what you expected. Give a small example with fictional data. For a private security issue, use the [security policy](SECURITY.md).

Make skill changes in `skills/web-kpi-system/`. Codex and Claude use that same folder. Keep the license and citation with each copy.

If you change a counting rule or a builder, run its [local checks](README.md#developer-checks). Include the results with your change. Use the [language guide](skills/web-kpi-system/references/language.md) for text that the user will read.

## Update the download

1. Stage the skill files you want to distribute.
2. Run `python tools/package_skill.py` from the repository root.
3. Run `python tools/package_skill.py --check`.
4. Include the updated ZIP in the same change.
