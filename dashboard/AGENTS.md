# Dashboard instructions

Read [STYLE.md](STYLE.md) before editing the dashboard HTML or generating an updated season version. Use the approved Skyview colors, font stack, component styles, responsive layout, and accessibility patterns. Extend the existing inline styles for new controls and preserve the standalone, offline HTML delivery. Treat a visual redesign or change to the style baseline as a separate decision that requires an explicit user request.

When generating a revised dashboard HTML file for distribution, advance the footer version in `##.###` format, starting from `00.001`. At generation time, embed the Vancouver, Washington local date and 24-hour time (`America/Los_Angeles`, `mm/dd/yyyy hh:mm`) and the matching ISO timestamp with offset in the footer's `time` element. Keep both the version and timestamp fixed in the HTML. The visible label is “Last updated,” and its value identifies when the distributed file was generated.

When generating a season's shortlist, mark seeded features as added by Codex. In each feature's Rationale and conditions field, cite the specific page or pages of the official game manual and identify the revision. Explain which rule or game detail supports the recommendation. Distinguish design recommendations from rule requirements. Preserve student and mentor attribution when importing their work.

For each season, update the Game strategy explained guide alongside the Codex shortlist. Explain why each seeded feature matters, what could change its value, and which pages of the selected manual support the analysis. List the seeded prerequisites, conflicts, and goal impacts compactly above each citation. Use the same content for the dialog, print view, and Markdown export.
