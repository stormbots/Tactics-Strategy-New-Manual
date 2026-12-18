# Analysis and independent review records

The coordinator creates a run folder in `.kickoff-runs/<season>/<run-id>/`. Paths below are relative to that folder. The same contracts apply to rehearsals and live runs.

| File | Owner | Purpose |
| --- | --- | --- |
| `manifest.json`, `manual.pdf` | Intake tool | Pin the supplied PDF by SHA-256, revision, and page count. The coordinator may record the archived path. |
| `analysis.md`, `evidence.json` | Analyst | Human-readable reasoning and machine-readable claims with citations. |
| `review-target.json` | Checkpoint tool | Hashes of the exact PDF and analysis files given to the independent reviewer. |
| `review.json`, `review.md` | Independent reviewer | Record what was checked, supported corrections, and unresolved holds. |
| `benchmark-appendix.md`, `numeric-review.md`, `features.json` | Post-review coordinator | Matched measurements, the mentor packet, and feature records for the future renderers. Create these only after the core review gate. |

## Evidence shape

Use the following keys in `evidence.json`. The placeholder IDs and statements below illustrate shape only.

```json
{
  "sections": [
    {
      "title": "Match scoring",
      "first_pdf_page": 1,
      "last_pdf_page": 1,
      "status": "analyzed",
      "reason": "Defines the scoring calculation and its eligibility conditions."
    }
  ],
  "claims": [
    {
      "id": "RULE-SCORE-01",
      "kind": "rule",
      "statement": "Write one verified claim with its conditions and units.",
      "citations": [{"pdf_page": 1, "locator": "Section, rule, table, or figure ID"}],
      "depends_on": []
    }
  ]
}
```

Index every PDF page from 1 through the recorded page count. Boundary pages may appear in more than one section. Use section status `analyzed`, `excluded`, or `held` and explain the disposition. If a section is held, add an `open_question` claim for it and list that ID in the section's `hold_claim_ids`. Cite physical PDF page numbers with `pdf_page`. Mention printed page numbers in the locator if they differ. Reviewers should be able to open the page and find the exact text or figure.

Use one of `rule`, `calculation`, `inference`, `assumption`, or `open_question` for each claim. Rules, calculations, and inferences need manual citations. A design assumption should have a clear verification action in the analysis. Link each derived claim to the claims it relies on using `depends_on`. If a decision depends on an ambiguity, link it to the open-question ID so the hold can propagate through the graph. Use stable uppercase IDs with letters, digits, underscores or dashes. Mention the same IDs in the Markdown.

## Independent review shape

Write a readable review in `review.md` and the matching findings in `review.json`. Each value in `checks` is a short account of what was examined and what was found. Copy the complete `files` object from `review-target.json` into `reviewed_files`.

```json
{
  "schema_version": 1,
  "review_context": "Identify the separate Codex run in practical terms",
  "reviewed_files": {},
  "summary": "Summarize the outcome and any limits of the review.",
  "checks": {
    "coverage": "State which design-relevant sections were checked.",
    "citations": "State how the consequential citations were checked.",
    "arithmetic": "State which calculations were independently recomputed.",
    "strategic_claims": "State which tactic and feasibility conclusions were challenged.",
    "relationships": "State which dependencies and conflicts were checked."
  },
  "findings": [
    {
      "status": "hold",
      "detail": "Describe the unresolved question, relevant evidence, and its effect.",
      "affected_claim_ids": ["RULE-SCORE-01"]
    }
  ]
}
```

Use `correction_required` when the manual supports a correction or analysis coverage is incomplete. Apply the correction, pin the revised inputs, and get an independent review of the new snapshot. Use `hold` when the manual leaves an issue unresolved. Name affected claims so unaffected work can proceed. Use `clear` for an explicitly verified item. Every open question is held, as are its transitive dependents. A valid record and matching hashes show which snapshot was reviewed. They do not prove the reviewer's substantive conclusions.

## Post-review feature record draft

Use one stable record per candidate with these keys. The schema is a starting contract for the renderers, which are a separate implementation step.

- Identity and prose: `id`, `name`, `type`, `origin`, `rationale`, `claim_ids`.
- Relationships: `requires`, `conflicts`, `tradeoffs`, and `verification_checks`. Store links by ID and identify the condition behind each conflict or tradeoff.
- Team decision: `team_id`, `concept` (`early` or `late`), `priority` (`Must`, `Should`, `Could`, or `Won’t`), `priority_rationale`, and `held_by`. Keep team or phase decisions in distinct records when they differ.
- Valuation: `goal_impacts`, `effort_person_hours`, `valuation_status` (`pending`, `approved`, or `held`), `approval_ref`, and ranges and units where applicable. Use JSON `null` for unknown values. Treat zero as a supported absence of independent impact. Retain these fields in the offline catalog and editable proposals. Preserve signed values and references separately when edits invalidate approval. Follow [the dashboard contract](../dashboard/AGENTS.md) for provisional comparisons, hold propagation and mandatory regression tests. Exclude pending and held values from automated rankings and vote recommendations.

When a feature or tactic uses a held claim, retain the reasoning and mark the recommendation as on hold. Graph checks must resolve references, detect dependency cycles and contradictory hard conflicts, and compare complete concepts before release.
