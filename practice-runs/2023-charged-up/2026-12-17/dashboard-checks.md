# Dashboard release checks · CHARGED UP 00.016

The original [00.015 run](https://github.com/stormbots/Tactics-Strategy-New-Manual/tree/eff7573d2ce414bd533458bcbc7989bf117fc5ea/practice-runs/2023-charged-up/2026-12-17) excluded the numeric inputs from the HTML. That restriction has been corrected. The reviewed claims, catalog, proposed values and four engineering holds are unchanged.

## Inventory and differences

Baseline [Skyview 00.014](../../../dashboard/index.html) · [release contract](../../../dashboard/AGENTS.md). The operator authorized provisional comparisons, manual ballots and retained approval restrictions for this rehearsal.

| Capability | Release behavior and check |
| --- | --- |
| Team and concept selection | Switch 2811 and 9567 independently. Compare early and late phases with local selections, budget and feasibility flags. The season uses separate IDs for each phase. |
| Goals and budget | Add, edit, weight, set minimums and remove goals. Each feature follows active goals by ID. The optional build budget starts unset because team capacity is unknown. |
| Feature editor | Compare all 19 catalog records in the browser. The effort default sums the four planning components. Each impact uses the middle of its three estimates. Preserve ranges, explicit zero, unknown, author, holds and the original proposal. |
| Local decisions | Edit priority, hours, points, notes and tallies. Add local student and mentor options, assumptions and relationships. The reviewed seed, original rationale, author and required graph edges remain protected. Local additions cannot erase them. |
| Shortlist | Search and filter, include prerequisites, preview cuts, remove, defer and restore. Flag unmet dependencies, reciprocal conflicts, missing Musts and holds. |
| Comparison | Show provisional per-goal weighted contributions and hours. Asterisk means partial, dash means unavailable. Exclude holds, blocked dependents and conflicts. These independent scenarios can overlap, so do not sum the meters into a predicted match score. |
| Approval and voting | All seed values remain pending or held. No ranking or suggestion engine runs. Manual vote limits, team totals and archived rounds still work. A disposable fixture tests approval invalidation and retention of the original reference. No real signoff is simulated in the distributed file. |
| Offline transfer | Test JSON export and import, legacy migration, edited values and rejected malformed or falsely approved snapshots. Keep the strategy dialog, print and Markdown on the original catalog. |
| Presentation | Inspect desktop and narrow edit views, both themes, keyboard focus, offline operation and fixed Vancouver generation footer. |

## Verification

Run `python3 tools/check-dashboard.py practice-runs/2023-charged-up/2026-12-17` from the repository root with Python 3.11+, Playwright and Chromium. The command runs independent browser checks plus the dated catalog and ballot suites. Missing prerequisites or failed assertions stop the release.

The browser checks use the standalone file contents in a network-disabled Chromium page. Direct file navigation is restricted by the managed browser. Student hardware, screen readers and a complete accessibility audit remain outside this check.

### December 18, 2026 results

Passed in Chromium 156.0.8078.79. The independent editor check failed on the original 00.015 HTML and passed for all 19 seeded features in 00.016. Catalog equality, reviewed hashes, editable fields, signed and missing values, weighted meters, hours, holds, approval invalidation, voting, JSON, guide parity, themes, focus and responsive checks passed. The test recorded no HTTP requests or JavaScript errors. A separate export from the actual 00.015 file migrated successfully with a custom goal, student idea, votes, tallies, archived round, notes and selections. Editing and saving also passed at 320 px width.
