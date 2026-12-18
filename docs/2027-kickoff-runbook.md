# Skyview Robotics 2027 kickoff workflow

Tactics & Strategy has about 60 minutes from the public release of the 2027 manual. The primary deadline is the **completed, independently reviewed deep analysis**. The briefs and strategy package are the first downstream deliverables. Publish the dashboard shortly afterward, once its feature relationships and numeric inputs are checked. The larger Robot Design discussion follows kickoff and runs through the weekend.

## Source boundary

The **unlocked 2027 FRC Game Manual is the only source for game facts, legality, and rule interpretation**. Run the core analysis and independent review with the archived PDF as the only game input. Exclude prior games, prior rulebooks, websites, and historical examples from both passes. Record the exact file, revision, and PDF page numbering. Keep the broadcast password out of the repository and generated files.

After independent review, freeze the 2027 rule and calculation baseline. Then add a separately labeled benchmark appendix to the deep analysis package. Only use documented historical measurements under closely matched task, mechanism, and field conditions. Record the source, units, sample or trial conditions, matched conditions, and range. Leave out a benchmark if the conditions do not transfer. Historical measurements can inform engineering estimates that Jeff approves. They cannot establish a 2027 game fact, interpret a 2027 rule, or silently replace the frozen break-even calculations. If the comparison exposes a rule question, send it back through the manual-only review.

Use team requirements prepared before kickoff as labeled design inputs after the core rules review. Apply them to priorities and concepts. The downstream stages read the reviewed deep analysis package, including its labeled appendices and the full feature catalog with valuation status and holds. When new evidence changes a decision, revise the relevant upstream record and regenerate affected outputs.

## Kickoff sequence

| Step | Student action and deliverable |
| --- | --- |
| 1 | FIRST shares the manual password during the kickoff broadcast. |
| 2 | Students use that password to unlock the official PDF and confirm that it opens and shows the expected season and revision. |
| 3 | Run the archive prompt to add the PDF under `resources/frc/2027/` in `stormbots/Tactics-Strategy-New-Manual` and update the resource index. Record the file path and revision. |
| 4 | Start the analysis command. Save the deep analysis and an independent review record. Resolve supported corrections, then checkpoint the reviewed manual-only analysis. Preserve open issues and their downstream dependencies. Add the separately labeled benchmark appendix where applicable and prepare Jeff’s consolidated review packet. |
| 5 | Generate the briefs from the reviewed deep analysis. Cover robot features, field features and path SWOT, and separate scoring, defense, and autonomous program SWOTs. |
| 6 | Generate the detailed strategy package from the same analysis. Show extensive cited gameplay reasoning and two team-specific feature priority lists. Use Jeff’s reviewed values and identify any estimates still on hold. |
| 7 | Generate the standalone dashboard from the same reviewed feature catalog used by the strategy package. Check it against the written handoff before release. |
| 8 | Publish the reviewed analysis, briefs, strategy package, and dashboard publicly. Use GitHub for the archived manual and document package, and the production site for the dashboard. Students and mentors use these outputs to define the robot and gameplay for the season. |

## Analysis and independent review

Use one kickoff command with saved checkpoints and individually rerunnable stages. The [operator guide](../kickoff/README.md) starts from the GitHub repository, including when a student opens an empty workspace. The operator can inspect the completed analysis before triggering downstream generation. Use a separate Codex review context that checks the saved analysis directly against the manual. Save what was checked, what changed, and what remains open. Mentors address flagged issues before those findings guide design. The independent review gates the analysis. Jeff’s later numeric review gates automated rankings and vote suggestions. Keep estimates editable and pending comparisons provisional under [the dashboard contract](../dashboard/AGENTS.md).

Cover **everything that could change a robot or gameplay decision**, including field geometry and access, match flow, scoring and ranking thresholds, legal actions, robot limits, penalties, and relevant inspection rules. Keep a manual section index with coverage and reasons for exclusions. Cite exact pages and section, rule, or table identifiers. Distinguish verified rules, derived conclusions, assumptions, and unknowns.

- **Field path SWOT.** Analyze by distinct route, by gameplay task, and by robot capability in separate passes. Use the same route IDs. Synthesize the passes to show tradeoffs and synergies across routes, tasks, and robot configurations.
- **Gameplay SWOTs.** Analyze scoring, defense, and autonomous programming separately. Describe the conditions in which a tactic works, which role it serves, how it interacts with partners, and what limits its value.
- **Quantitative scope.** Show manual-based scoring arithmetic and break-even calculations. State what throughput, reliability, or opportunity cost would make one tactic preferable to another. Leave unsupported performance forecasts open.
- **Unresolved design-critical issues.** Release the verified portions. Flag unresolved claims and hold the recommendations that depend on them. Use stable IDs to identify every affected feature, tactic, and output.

## Jeff’s numeric review

Before kickoff, calibrate the [valuation workbook and rubric](feature-valuation.md) with Jeff and agree on the reusable benchmarks. After the deep analysis, give Jeff **one consolidated packet**, with exceptions first. Include the manual values and citations, assumptions and matched historical measurements where applicable, formulas and worked arithmetic, ranges, and proposed feature impacts. Plan for a small number of game-day adjustments.

For a new mechanic outside the rubric, propose a tightly scoped adjustment and a worked example that Jeff can critique. For instance, if one robot unlocks an alliance scoring window, show additional partner points minus the activating robot’s forgone points, and identify where the gain could be counted twice. Keep the affected score out of rankings and vote suggestions until Jeff approves the rule and inputs.

## Team-specific priorities and formats

- **2811 StormBots.** Give a full ranked feature catalog for its own Early season and Late season concepts. Group features by type and Must / Should / Could / Won’t. Explain rationale, prerequisites, conflicts, goal impacts, prototype checks, and the evidence that would change the priority.
- **9567 StormBreakers.** Start from the FRC kit build. Rank the one or two enhancements most worth its limited time. If the 2027 manual does not confirm kit fit, give a conditional ranking and list the measurements or checks students need before committing. Do not infer hardware compatibility from prior kits.
- **Publication formats.** Generate printable PDF briefs and worksheets, a short projected slide deck, an editable Markdown strategy reference, and a browsable offline HTML document pack. Use the same reviewed content in each format. Ship the design dashboard as standalone offline HTML and publish that same file to production after review.

## Release checks and rehearsal

Verify that the analysis revision and source manifest are recorded, consequential claims trace back to the manual, feature IDs and relationships resolve, and the dashboard, strategy package, briefs, slides, and worksheets agree wherever they repeat a finding. Check both team concepts for incompatible combinations and ensure pending numbers cannot drive vote recommendations. Require the dashboard contract’s baseline inventory and passing release tests before HTML publication. Tag the public handoff so it can be retrieved exactly.

Before kickoff, complete **two timed student rehearsals with materially different scoring and field mechanics**. Each rehearsal must finish the independently reviewed analysis within 60 minutes and demonstrate agreement across downstream outputs. Use only the selected manual for each core rehearsal. If any downstream package needs more review at minute 60, preserve the completed analysis and publish the verified written material first.

### Pre-kickoff implementation work

1. Build the archive prompt and the one-command analysis and review flow with resumable checkpoints.
2. Define and validate the analysis, evidence, feature catalog, and review records. Build the downstream renderers and dashboard generator against these shared records.
3. Prepare team requirements and calibrate the rubric with Jeff. Schedule the historical measurement follow-up before the dress rehearsals. Build a small evidence table of observed pickup, placement, shooting, and climbing performance with sources, units, mechanism, and conditions. Include only close matches in a kickoff benchmark appendix.
4. Prepare the two timed rehearsals and record the student operator, source revision, elapsed time by stage, review exceptions, and cross-output consistency findings.

See the [analysis and generation design](analysis-to-dashboard.md) for the data flow and the [general kickoff workflow](kickoff-workflow.md) for the earlier prototype and lessons.
