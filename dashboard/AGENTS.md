# Dashboard instructions

Read [STYLE.md](STYLE.md) before editing the dashboard HTML or generating an updated season version. Use the approved Skyview colors, font stack, component styles, responsive layout, and accessibility patterns. Extend the existing inline styles for new controls and preserve the standalone, offline HTML delivery. Treat a visual redesign or change to the style baseline as a separate decision that requires an explicit user request.

When generating a revised dashboard HTML file for distribution, advance the footer version in `##.###` format, starting from `00.001`. At generation time, embed the Vancouver, Washington local date and 24-hour time (`America/Los_Angeles`, `mm/dd/yyyy hh:mm`) and the matching ISO timestamp with offset in the footer's `time` element. Keep both the version and timestamp fixed in the HTML. The visible label is “Last updated,” and its value identifies when the distributed file was generated.

When generating a season's shortlist, mark seeded features as added by Codex. In each feature's Rationale and conditions field, cite the specific page or pages of the official game manual and identify the revision. Explain which rule or game detail supports the recommendation. Distinguish design recommendations from rule requirements. Preserve student and mentor attribution when importing their work.

For each season, update the Game strategy explained guide alongside the Codex shortlist. Explain why each seeded feature matters, what could change its value, and which pages of the selected manual support the analysis. List the seeded prerequisites, conflicts, and goal impacts compactly above each citation. Use the same content for the dialog, print view, and Markdown export.

## Functional preservation

This contract applies to every season dashboard, including standalone copies outside `dashboard/`. Before generating one, inventory [index.html](index.html) as the functional and visual baseline. Preserve its user-facing capabilities unless the operator explicitly authorizes a change. Record intentional differences, the authority for each and test results with the release. A season change alone authorizes no feature removals.

Cover team and concept switching, build budget, goal creation, editing, removal, weights and minimums, feature creation and editing, attribution, relationships, inclusion and cut previews, search and filters, live contribution and effort meters, manual ballots and round history, recommendation eligibility, JSON transfer, strategy dialog, print and Markdown, themes, accessibility, offline operation and generation footer. Reconcile template behavior with the approval rules below, particularly when a template defaults empty inputs to zero.

## Estimates and approval

- Include every feature’s proposed impacts, effort, units, ranges, status, approval reference, assumptions and holds from the catalog. Keep the original proposal and any approved snapshot separate from local edits.
- For every Codex, student and mentor feature, show editable person-hours and one editable **Estimated impact on design goals** input per active goal, including custom goals. Prefill the planning case. Leave unknowns blank and serialize them as JSON null. Preserve signed values and explicit zero. Show status, hold reasons and the original ranges. Allow edits, save, reopen and offline JSON transfer in every state.
- Pending estimates may feed interactive concept comparisons, weighted contribution meters and effort previews labeled **Provisional — Pending Mentor Approval**. Identify missing inputs and partial results. Keep held estimates visible and editable but exclude them and dependent choices from calculated contributions until cleared. Keep feasibility warnings separate.
- Manual voting, independent team tallies and round management remain available at every approval state. Only values with recorded Jeff approval for the exact inputs and no holds are eligible for automated rankings and vote suggestions. Keep both disabled when approval is pending. Never use the provisional comparison to sort choices, select a winner or suggest votes.
- Editing approved numbers creates a pending proposal. Preserve the original approved values and reference, invalidate the active approval and require fresh signoff. An edit cannot clear a hold. A vote, import or local status flag cannot confer approval.

## Release gate

Before publishing, run `python3 tools/check-dashboard.py <run-folder>` from the repository root against the exact standalone HTML and its catalog. Supply the run's catalog and ballot tests. Adapt fixtures to the season while retaining all behavioral assertions. Record results and any remaining manual checks. A missing baseline capability, omitted check or failure blocks dashboard release until corrected or an explicit operator change is documented. Preserve the reviewed analysis checkpoint independently.

1. Compare seeded values and metadata with the complete catalog, then open the editors in a browser. Test all origins, both teams and phases, hours, every active goal and a newly added goal.
2. Enter positive, negative, zero and blank values. Save, reopen, export and import offline. Verify exact values, authors, statuses and holds. Verify an approved fixture loses active approval after edits and preserves its signed baseline.
3. Change weights, selections and estimates. Verify labeled provisional charts respond, unknowns stay distinct from zero, held inputs do not contribute, and unapproved numbers cannot produce rankings or recommendations. Exercise manual voting, caps, budgets, tallies, round reset and history throughout.
4. Check the remaining baseline inventory, including responsive layouts, accessible dialogs and offline strategy exports. Test migration for earlier snapshots of the same run.
