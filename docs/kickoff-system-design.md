# Reusable FRC kickoff system

Keep the workflow in GitHub and use Codex Desktop as the operator’s entry point. The reusable workflow defines how to analyze, review, render, and publish. A season profile supplies the year, the official manual, and the current team inputs. The engine should run with any supported season profile and manual revision.

The [2027 kickoff runbook](2027-kickoff-runbook.md) records the current operating decisions and acceptance criteria. Use it to derive the first live season profile while implementing the reusable system. When a decision applies every year, move it into the appropriate master document and link to it from the annual runbook.

## Master documents

| Document | What it controls | Starting point |
| --- | --- | --- |
| **Operator runbook** | The single start instruction, what to do at each checkpoint, how to resume, operator and publisher responsibilities, and what to hand off at minute 60. A student should be able to run it without a walkthrough from its author. | [2027 runbook](2027-kickoff-runbook.md) and [kickoff workflow](kickoff-workflow.md) |
| **Analysis and evidence standard** | Allowed sources per stage, coverage of the manual, exact citations, how to label facts and assumptions, required SWOTs and arithmetic, and what the independent Codex review checks. Specify what a reviewer may clear, correct, or hold. | [Analysis-to-dashboard workflow](analysis-to-dashboard.md) |
| **Data and output contract** | The fields, stable IDs, and relationships shared by the analysis, field paths, tactics, features, team priorities, review records, and published outputs. Define which record is authoritative for each field and the validation rules. | Extract the proposed records below into schemas as the generator is implemented. |
| **Valuation and prioritization guide** | How to turn evidence into numeric impacts, the meaning of Must / Should / Could / Won’t, what counts as a hard conflict, and how mentor approval and exceptions work. | [Valuation rubric and workbook](feature-valuation.md) and [feature prioritization process](robot-feature-prioritization.md) |
| **Release and rehearsal checklist** | Student account and device readiness, timing, review gates, format and consistency checks, publication, and exact version identification. Include how to hand off verified sections while affected decisions remain on hold. | Rehearsal and handoff checks in the [2027 runbook](2027-kickoff-runbook.md) |

The dashboard's [style guide](../dashboard/STYLE.md) remains the presentation standard. Master documents are the source for workflow policy. Prompts should point to them and implement their own stage without maintaining another copy of that policy.

## Proposed repository layout

```text
docs/                         Master documents and annual operator notes
kickoff/                      Reusable Codex entry point and prompt package
  prompts/                    Archive, analysis, independent review
  schemas/                    Input, evidence, review, and feature records
  templates/                  Briefs, slides, worksheets, offline pack
tools/                        Preflight, resume, validation, and rendering
dashboard/                    Reusable offline HTML template and style
resources/
  frc/<year>/                 Archived official manuals
  templates/                  Reusable valuation workbook
seasons/<year>/
  profile.json                Manual reference, teams, scope, and rubric version
  releases/<release-id>/      Frozen analysis, review, catalog, and outputs
rehearsals/                   Fixture manifests, timings, and expected checks
```

This is a target layout. Keep existing manual paths and references stable as the reusable tooling is added. Put generated public release files in the season release directory and deploy the exact reviewed dashboard HTML. Keep an in-progress run in a workspace until its review gates are met.

## Two kinds of input

- **Season profile.** Year, archived PDF path, revision, file hash, team profile IDs, selected rubric version, and intended outputs. The profile is lightweight enough to prepare before the PDF arrives. Team profiles cover roles, starting assets, and practical constraints such as the development team's kit and enhancement budget. They can change independently of the code.
- **Game evidence.** The selected season's PDF is the only input for game facts. The analysis and independent review stages get only that PDF, the appropriate prompts, and the records they need to check. After the manual-only baseline is frozen, optional matched historical measurements and team inputs enter as labeled appendices. They can inform design choices and reviewed estimates.

Keep the year, team names, field terms, scoring tasks, release destination, and reviewers out of reusable logic. Use a season profile and source manifest to supply them. Each rehearsal should get its own profile and allowed input set. A rehearsal using an old manual must be able to run the same workflow without any special-case game logic.

## Records that connect the stages

| Record | Responsibility |
| --- | --- |
| **Run manifest and checkpoint** | Identify the run, manual revision and hash, workflow revision, model used by each analysis pass, last completed stage, inputs, and output paths. A backup operator should be able to identify and reuse the last valid checkpoint. |
| **Deep analysis and evidence ledger** | Markdown for the rationale and worked arithmetic. Structured records for manual citations, facts, routes, tasks, tactics, and open issues. The core analysis remains frozen after independent review. Save later evidence and decisions with their own revision. |
| **Independent review record** | Coverage checked, corrections, unresolved items, and the feature or tactic IDs affected by each hold. Recheck affected claims when a cited source or key assumption changes. |
| **Feature catalog** | Stable IDs, type, origin, citations, team priorities, prerequisites, hard conflicts, conditional tradeoffs, proposed goal impacts, build effort, holds, valuation status, signed snapshots and approval references. Use the [valuation rubric](feature-valuation.md) for scoring and the [analysis-to-dashboard design](analysis-to-dashboard.md) for cross-feature checks. |
| **Release manifest** | Name the reviewed input revisions, files published, pending items excluded from decisions, and Git tag for exactly what was handed off. Record the deployed dashboard version and URL. |

The analysis Markdown and its evidence records are the reviewable foundation. All displayed feature data comes from the same structured catalog. PDF briefs, slides, worksheets, the browsable pack, Markdown strategy, and dashboard can have different layouts while using the same cited findings. Rendering the same reviewed inputs should preserve the same content, priorities, and values. A fresh Codex analysis is a new run that needs its own review.

## What to build first

1. Define the input, evidence, review, and feature contracts. Use REBUILT as a worked fixture and include one cross-feature constraint with an expected result.
2. Implement the operator entry point, archive preflight, saved checkpoints, and two explicit Codex stages for analysis and independent review. Confirm the mechanics of starting the fresh review context in the actual student environment. Keep packaging tasks in deterministic tools that can run again from a saved checkpoint.
3. Build the written outputs from the reviewed records, then seed the existing dashboard template. Apply [the dashboard release gate](../dashboard/AGENTS.md), including catalog parity, provisional comparisons, editable estimates and approval tests.
4. Prepare the current team profiles and calibrate the rubric with the reviewing mentor. Run the two agreed timed rehearsals with student accounts and different games. Both need a reviewed deep analysis within 60 minutes and consistent downstream outputs. Have a backup operator resume from a checkpoint in one run. Verify public document publication and dashboard deployment from the approved snapshot.

The [kickoff agent package](../kickoff/README.md) provides the operator skill, analyst and reviewer prompts, and initial intake and review checkpoint tools. Formal feature validation, renderers, and the timed rehearsals remain to be completed.
