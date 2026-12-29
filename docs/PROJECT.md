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
| Help an owner connect their data | [Optional AI setup](LIVE-DASHBOARD.md) · [Connection guide](IMPLEMENTATION.md) · [Setup and browser checks](../tests/dashboard.md) |
| Review page, action or source changes | [Phase 7 procedure](../skills/web-kpi-system/references/phase-7.md) · [Compare reviews](../skills/web-kpi-system/scripts/maintenance.py) · [Save progress](../skills/web-kpi-system/scripts/progress.py) |
| Choose where to keep the numbers | [Storage and access decisions](../skills/web-kpi-system/references/data-plan.md) · [Update an offline dashboard from daily summaries](../skills/web-kpi-system/references/refresh.md) |

In conversation, guide the owner through **Discover**, **Choose** and **Put it to work**. The owner can keep the sample, [update or check a dashboard](MAINTENANCE.md) or [ask AI for a live plan](LIVE-DASHBOARD.md). A saved plan carries layout and source choices. It grants no access.

## Maintain an existing dashboard

**Phase 7 · Continual KPI monitoring** runs during page work with the skill when the owner opts in. Save that preference with the private review. Add a reminder to the project instructions only with approval. Keep private information out of shared instructions. Installing the skill starts no watcher.

1. Compare the current inventory with the last private review for this app, audience and environment. Report gaps if a previous review or part of the app is unavailable.
2. Match actions to the outcomes they save. Reuse an existing rule for the same outcome. Review a changed definition with the owner.
3. Preserve the owner’s layout and choices. Offer permitted suggestions under **Add KPI → New suggestions**. Only **Add** places a widget on the current page. Flag affected cards when a page disappears.
4. Recheck the connections affected by changed records. Report review progress separately from verified connections. Publication needs separate approval.

## Companion skills

Use these skills independently or together. Each has its own scope and approvals. Private repositories require GitHub access.

| Skill | What it helps you do |
| --- | --- |
| [Web Style System](https://github.com/ThoseGormans/web-style-system) | Approve a visual standard, audit pages and compare the implementation with the approved design. |
| [Web KPI System](https://github.com/ThoseGormans/web-kpi-system) | Build a dashboard, check its numbers and suggest new ones as the app changes. |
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
- [Repeat the maintenance check](../tests/review.md#check-phase-7) after an app change. [Try the new suggestions](../tests/dashboard.md#check-new-suggestions) in the offline store.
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
