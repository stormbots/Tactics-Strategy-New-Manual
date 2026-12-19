# Proposal: integrate the Skyview kickoff prompt architecture

**Status:** Proposed for consideration; adoption and implementation remain separate decisions.  
**Date:** December 19, 2026  
**Applies to:** 2811 StormBots and 9567 StormBreakers  
**Repository baseline reviewed:** `eff7573d2ce414bd533458bcbc7989bf117fc5ea`

## Recommendation

Bring the kickoff prompt architecture developed in the Skyview Robotics Kickoff project into this repository as a versioned authoring and validation layer around the existing execution workflow. Use the specialized roles to prepare executable prompts, shared handoffs, control templates, and student materials before kickoff. Retain the existing manual intake, analyst pass, independent review, and post-review checkpoints as the operational backbone.

Adopt this incrementally. First reconcile the source policies and record contracts, then pilot a small domain prompt pack against an archived manual. Expand only where rehearsal demonstrates better coverage, clearer decisions, or less operator effort.

This proposal interprets the prior project discussion as the integration of the control, domain-prompt, and human-output layers, together with the companion control documents. It does not claim that this integration has already been approved.

## Problem and existing foundation

The project has developed reusable agent definitions and discussed a control-document pack for reliable annual game analysis. The repository already has substantial overlapping work:

- [Reusable system design](../kickoff-system-design.md): master documents, season profiles, shared records, renderers, and rehearsals.
- [2027 runbook](../2027-kickoff-runbook.md): independently reviewed analysis within 60 minutes, a manual-only core, team-specific priorities, numeric review, and publication gates.
- [Operator package](../../kickoff/README.md): intake, analysis, independent review, checkpoints, and resume instructions.
- [Record contract](../../kickoff/record-contract.md): claim IDs, citations, dependencies, review findings, holds, and draft feature records.
- [Workflow brief](../kickoff-workflow.md): student ownership, feature decisions, offline concept comparison, and lessons from 2026.

The integration problem is therefore one of reconciliation and operational completeness. Copying the project files without adaptation would create competing policies and additional handoffs. The useful result is one maintained workflow whose prompts, records, reviews, and outputs agree.

The project agent files are authoring inputs, not evidence for current-year game facts. Several explicitly create prompts for downstream analysts rather than conducting analysis themselves. Preserve that distinction.

## Proposed architecture

| Layer | Responsibilities | Integration approach |
| --- | --- | --- |
| Control | Kickoff Orchestrator; Source Discipline; Handoff and Merge; Prompt Librarian | Prepare and version the workflow, source policy, prompt registry, handoff envelope, merge rules, and readiness checks. |
| Domain prompts | Rules; Scoring; Field and Match Flow; Robot Design; Historical and Mechanism Comparison; Strategic Opportunity; Alliance and Meta; Scouting and Data; Structured Extraction | Prepare bounded, executable analysis modules. Select modules by stage and need; do not require a separate runtime agent for every authoring role. |
| Human outputs and QA | Student Learning; Presentation and Communication; Team Fit; QA / Red-Team | Prepare audience-specific templates and review criteria. Generate decision materials from reviewed records and labeled team inputs. |

The existing analyst can execute several domain modules in one pass. Splitting work into separate analyst contexts is optional and should be justified by rehearsal results. Independent review remains a distinct context with the exact pinned inputs required by the current contract.

### Prompt requirements

Each executable module must identify its role, task, audience, required inputs, allowed sources, method, output shape, citation standard, uncertainty handling, validation checks, and stop conditions. Reusable prompts should use placeholders such as [YEAR], [GAME NAME], [MANUAL VERSION], [TEAM], and [OUTPUT FORMAT].

Every module must require exact manual citations for game claims, distinguish facts from calculations and hypotheses, state assumptions, flag ambiguity, recommend FIRST Q&A when appropriate, and preserve Gracious Professionalism and Coopertition. Historical analogy cannot establish current-year legality.

### Source reconciliation

The generic project roles allow several official source types and historical comparisons. The live 2027 runbook deliberately imposes a narrower manual-only core. Adapt imported prompts to that boundary:

1. **Core analysis and independent review:** only the pinned official manual supplies game facts. Project instructions define the task but cannot supply game facts. Prior analysis, history, websites, and team preferences cannot influence rule conclusions.
2. **Post-review design work:** add explicit team requirements and eligible matched historical measurements as labeled inputs. Preserve the frozen manual baseline and Jeff's numeric approval gate.
3. **Later official changes:** record a new source revision and identify affected claims. Propose an explicit amendment workflow for Team Updates and Q&A before admitting them to a live run. Never silently broaden the permitted sources.

If a required source is missing or unreadable, record the limitation and hold the affected decision. Do not fill the gap from memory.

## Shared records and control documents

Extend the existing record contract where necessary. Avoid a second ledger with different IDs or approval states.

| Discussed control document | Proposed treatment |
| --- | --- |
| Source Manifest and Version Register | Build on the run manifest; include source role, revision, hash, and workflow/prompt revision. |
| Manual Extraction Schema | Formalize the existing evidence shape; retain PDF page locators, claim kinds, dependencies, and section coverage. |
| Q&A Candidate Log | Link candidates to open-question claim IDs, relevant rules, decision impact, and a human owner. Drafting a candidate does not submit it to FIRST. |
| Strategic Assumptions Register | Reference assumption claims; add verification action, owner, and affected decisions. |
| Team Fit Profile | Keep separate profiles for 2811 and 9567, with dated constraints and explicit unknowns. |
| Mid-Resource Design Decision Rubric | Reconcile with the existing valuation and prioritization guides; retain reliability, repairability, practice time, effort, and fallback roles. |
| Historical Game Comparison Index | Keep post-review; label analogies separately from transferable measurements. |
| Scouting Requirements Template | Define observable metrics, units, collection burden, and decision use after the rules baseline is reviewed. |
| District Points / Event Strategy Model | Treat as optional later work. Require permitted, current official competition sources and separate qualification, playoff, and district objectives. |
| QA / Red-Team Checklist | Extend the existing review gate with severity, source, arithmetic, coverage, dependency, team-fit, and audience checks. |

A handoff should name the role, task, manual hash and revision, prompt revision, allowed source set, output paths, claim IDs, unresolved questions, and review status. Reconcile duplicate claims by meaning and source before merging. Preserve disagreements at the same authority level until resolved; dependent recommendations remain held.

## Execution and kickoff use

These are proposed planning windows, not measured performance promises. Rehearsal determines whether they are achievable.

| Phase | Dependencies and work | Output / gate |
| --- | --- | --- |
| Before kickoff | Reconcile policies; prepare prompts, schemas, team profiles, output templates, and operator instructions. | Versioned package; preflight complete. |
| Intake, roughly minutes 0–5 | Verify and pin the unlocked official manual, revision, pages, and run metadata. | Valid manifest and source boundary. |
| Core analysis, roughly minutes 5–35 | Execute rules, scoring, field/flow, and extraction modules; merge cited claims and manual-based implications. | Analysis, evidence, coverage index, and named open questions. |
| Independent review and correction, remaining first hour | Check the pinned snapshot against the manual; correct supported defects and review revised inputs. | Reviewed analysis or an explicit pending/held status. |
| First downstream handoff | Apply labeled team inputs; prepare consolidated numeric review and verified briefs. | Team-specific decision packet; affected estimates remain pending or held. |
| Kickoff weekend | Deepen design, scouting, alliance, and historical work as useful; render approved records consistently. | Student activities, strategy reference, worksheets, slides, and dashboard. |

The 60-minute priority remains independently reviewed analysis. If time expires, hand off verified portions with named holds and an explicit review status. Do not label an unreviewed run as reviewed to meet the clock.

Robot Design retains decision authority. Materials should help students explain a tradeoff, identify its evidence, and choose a prototype test. For 2811, cover early and later concepts and credible fallback roles. For 9567, retain the runbook's kit-first approach and a small number of conditional enhancements.

## Implementation slices and acceptance

1. **Reconciliation and inventory.** Inventory the project role files and control documents; establish an authoritative policy map and prompt registry. Record missing source files rather than reconstructing them as originals.
2. **Minimum prompt pack.** Add intake/source, rules, scoring, field/flow, merge, and QA modules plus shared templates. Bind outputs to the existing evidence and review contracts.
3. **Post-review materials.** Add team-fit, student-learning, communication, design, scouting, and optional strategy modules. Keep numeric approval and source restrictions explicit.
4. **Rehearsal and release.** Complete the two materially different student rehearsals required by the runbook. Capture stage timings, corrections, holds, operator effort, and output consistency. Include backup-operator resume.

Proposed locations are `kickoff/architecture/` for adapted role definitions, `kickoff/prompts/` for executable modules, `kickoff/templates/` for control and audience templates, and `kickoff/schemas/` for formal contracts. These are proposed additions, not existing capabilities.

Acceptance requires:

- One documented source-policy precedence with no prompt contradicting the live runbook.
- Every design-relevant section accounted for and consequential claims traceable to exact sources.
- Stable claim references, resolved dependencies, and holds propagated into all affected recommendations.
- Independent review tied to the actual snapshot; changes invalidate affected review.
- Separate team priorities, transparent assumptions, and no pending or held values driving rankings or votes.
- Consistent repeated findings across written and rendered outputs.
- Student operators able to run and resume the workflow and explain the resulting decisions.
- Rehearsal evidence that the added modules improve quality without making the first-hour goal unworkable.

## Tradeoffs and decisions requested

More specialization can improve coverage but increase latency, merge work, and policy duplication. Mitigate this through prepared modules, shared records, selective execution, and a small initial pilot. Automated validation can check structure and references; it cannot establish that a rule interpretation or feasibility judgment is correct.

The principal maintenance cost is keeping prompts, schema versions, policy documents, and renderers aligned. Track their revisions together and repeat affected rehearsal checks after substantive changes. Reliable effort and runtime estimates remain unknown until the pilot.

Request consideration of three decisions:

1. Adopt the layered architecture as an extension of the existing repository workflow.
2. Authorize a first implementation slice limited to inventory, policy reconciliation, and the minimum prompt pack.
3. Evaluate broader runtime specialization and additional output formats after rehearsal evidence.

Merging this proposal would record the design for consideration. It would not itself authorize implementation, change the live runbook, publish a season dashboard, or approve game conclusions.

## Project inputs and provenance

This proposal draws on the Skyview Robotics Kickoff project instructions, the supplied numbered agent definitions 01–17, and the discussed control-document list. Representative inspected inputs include the Kickoff Orchestrator, Handoff and Merge, QA / Red-Team definitions, and the domain/output role descriptions. The full original control-document pack was not available in the supplied source list; the mapping above is proposed integration work, not a claim that those templates have been imported or validated.

Repository references above were reviewed at the baseline commit recorded at the top of this proposal. No current-year game analysis or new official FIRST ruling is asserted here.
