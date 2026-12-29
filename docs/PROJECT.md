# Developer guide

[Web KPI System](../README.md) · [All guides](README.md) · [Contribute](../CONTRIBUTING.md) · [Report a security issue](../SECURITY.md)

For everyday use, [install the skill](INSTALL.md) and [start a review](BEGINNERS-GUIDE.md). For development, work from the [full project](INSTALL.md#get-the-files). The small installable ZIP contains the skill, including its reference material and builders.

## Find the right file

| Work | Where to start |
| --- | --- |
| Change how the assistant guides an owner | [Shared instructions](../skills/web-kpi-system/SKILL.md) · [Language guide](../skills/web-kpi-system/references/language.md) |
| Check what a source can prove | [Access and evidence](../skills/web-kpi-system/references/investigation.md) · [Reliability](../skills/web-kpi-system/references/performance.md) |
| Deliver a report and its matching tracking list | [Delivery](../skills/web-kpi-system/references/delivery.md) · [Report builder](../skills/web-kpi-system/scripts/build_phase_one.py) |
| Build an offline dashboard and its guide | [Dashboard procedure](../skills/web-kpi-system/references/phase-6.md) · [Dashboard builder](../skills/web-kpi-system/scripts/build_dashboard.py) |
| Help an owner connect their data | [Connection guide](IMPLEMENTATION.md) · [Setup and browser checks](../tests/dashboard.md) |
| Choose where to keep the numbers | [Storage and access decisions](../skills/web-kpi-system/references/data-plan.md) · [Update an offline dashboard from daily summaries](../skills/web-kpi-system/references/refresh.md) |

Keep the technical phases in the skill. Owners see **Discover**, **Choose** and **Put it to work**. Keep the progress of a review separate from how many live connections have passed their checks.

The [earlier workflow illustration](assets/kpi-usage.svg) shows the technical steps for an app change. You can try a sample dashboard before changing or releasing an app. A live connection requires its own checks and publication needs separate approval.

## Companion skills

Use these skills independently or together. Each has its own scope and approvals. Private repositories require GitHub access.

| Skill | What it helps you do |
| --- | --- |
| [Web Style System](https://github.com/ThoseGormans/web-style-system) | Approve a visual standard, audit pages and compare the implementation with the approved design. |
| [Web KPI System](https://github.com/ThoseGormans/web-kpi-system) | Define measures, check their supporting evidence and build an optional dashboard. |
| [Web Test System](https://github.com/ThoseGormans/web-test-system) | Plan positive and negative tests for pages and APIs. Playwright execution and final QA reporting are planned. |

## Run local checks

From the repository root, use Python 3 with ReportLab for PDF generation and pypdf for report checks. Run the inventory suite separately.

```sh
python -B -m unittest discover -s tests -p "test_*.py"
python -B tests/inventory/test_inventory.py
```

The first suite includes the [Studio](STUDIO.md) and [Cedar Classes](CEDAR.md) checks. To test daily SQLite and JSON refreshes separately, run `python -B tests/test_refresh.py`.

Use Node.js, Playwright and a local Chromium browser for the dashboard checks. Set `DASHBOARD_BROWSER` to the browser executable if needed. Replace `python` in the second command with the path to your Python executable if necessary.

```sh
node tests/dashboard-browser.cjs
node tests/setup-browser.cjs python
```

Use fictional records for local checks. Confirm that saving a copy preserves edits, that the private plan contains only the intended settings and that the sample remains offline. See [expected results](../tests/dashboard.md#run-the-developer-checks).

## Review a change

- [Run a guided review](../tests/review.md) and check that the report and tracking list agree.
- [Test suggestions and access limits](../tests/discovery.md). Missing evidence should stay visible.
- [Check the repair example](../tests/repairs/review.md) and [repeat the inventory calculations](../tests/inventory/review.md#repeat-the-local-check).
- Check [installation](INSTALL.md), [the examples](EXAMPLES.md) and all changed links in a rendered copy. Check wide and narrow screens.
- Follow the [private reporting policy](../SECURITY.md) for security concerns. Use [the help guide](HELP.md#how-do-i-report-a-problem-safely) for other problems.

## Package the skill

The builder reads the Git staging area. [Review the files for the download](../CONTRIBUTING.md#update-the-download) before running these commands.

```sh
python tools/package_skill.py
python tools/package_skill.py --check
```

The result is [web-kpi-system.zip](../downloads/web-kpi-system.zip). Building it locally leaves publication as a separate decision.

[MIT License](../LICENSE) · [Citation file](../CITATION.cff) · [Licensing and citation](LICENSING.md)
