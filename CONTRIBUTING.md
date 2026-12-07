# Contribute to Web KPI System

When you report a problem, name the assistant you used. Explain what you expected and what happened. Give a small example with fictional data.

To report a security issue privately, follow the [security policy](SECURITY.md).

Edit the skill in `skills/web-kpi-system/`. Codex and Claude both use this folder. Keep the license and citation with each copy.

If you change a counting rule or a builder, run its [local checks](README.md#developer-checks). Include the results with your change. Follow the [language guide](skills/web-kpi-system/references/language.md) when you write for users.

## Update the download

1. Stage the skill files you want to distribute.
2. Run `python tools/package_skill.py` from the repository root.
3. Run `python tools/package_skill.py --check`.
4. Include the updated ZIP in the same change.
