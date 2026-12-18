# Skyview Robotics kickoff workflow brief

For the live 2027 event, follow the [2027 kickoff workflow](2027-kickoff-runbook.md) and its manual-only core analysis and review boundary. This brief collects broader design notes and rehearsal context.

## Purpose and timing

Skyview Robotics students on FRC teams 2811 StormBots and 9567 StormBreakers need a repeatable workflow they can understand, run, and improve each January. Tactics & Strategy has about 60 minutes from publication of the new manual to deliver materials for the larger Robot Design discussion. Robot Design begins after kickoff and continues throughout the weekend. The handoff supplies a shared starting point for gameplay, robot concepts, priorities, and experiments. Robot Design owns the design decisions.

## First-hour handoff

| Deliverable | What students need from it |
| --- | --- |
| Game brief | A cited match timeline, scoring and ranking point tables, field layout and access, and rules that materially affect gameplay, inspection, or design. Include exact values and conditions where verified. |
| Gameplay recommendations | Plausible qualification and playoff strategies, alliance roles, and tradeoffs. Describe an early-event baseline and later scenarios. Mark forecasts, assumptions about partners and opponents, and unanswered rule questions. |
| Robot design recommendations | An extensive feature and attribute catalog with a rationale and priority for each entry. Include a baseline for each team, upgrade paths, fallback roles, and the first experiments that could change a decision. |
| Source and decision record | Official source links and revisions, claim citations, open questions, assumptions, and a change log. Record the exact kickoff baseline so the weekend discussion can track what changed and why. |
| Standalone HTML dashboard | One generated season file seeded from the same catalog and game facts as the pack. Every student can open a local copy and compare concepts independently. One student's copy can be projected for discussion. |

Keep kickoff recommendations and rule claims distinct. FIRST's current manual, applicable Team Updates, and official Q&A govern rule claims. Record the revision and any official materials unavailable at the handoff. Mark unresolved interpretations and identify the decisions they affect. Historical manuals, team testimony, published results, and model estimates can inform recommendations with their evidence class and limits visible.

## Feature catalog and priorities

Use the [feature valuation rubric and workbook](feature-valuation.md) to calculate numeric impact and effort estimates from cited inputs. Follow [the dashboard contract](../dashboard/AGENTS.md). Keep proposed values editable in the dashboard and visible in the written handoff. Show labeled provisional comparisons for pending values. Require Jeff Ahner’s signoff before automated rankings and vote suggestions.

Use the [Robot Design whiteboard process](robot-feature-prioritization.md) to carry kickoff recommendations into the weekend discussion and capture the results of limited-budget student voting and the resulting decisions.

Give each entry a stable ID and identify whether it is a capability, measurable attribute, or implementation option. For example, reliable scoring in traffic is a capability, usable storage is an attribute, and a fixed angle shooter is an implementation option. Cover mobility and field access, game piece acquisition and handling, scoring, autonomous, endgame, controls, packaging, durability, serviceability, and driver usability. Include plausible alternatives and explain exclusions.

For each entry, record the team, proposed role and season scenario, priority and rationale, relevant manual citations or assumptions, measurable acceptance criterion when applicable, dependencies and conflicts, rough effort and packaging costs, and what evidence would change its priority. Keep FIRST compliance requirements visible as hard constraints. Give 2811 and 9567 separate priorities wherever their goals or resources differ.

| Priority | Decision rule |
| --- | --- |
| Must | Required for viability in the proposed role. State what fails without it and how to verify it. |
| Should | Plan to include it based on expected value. Identify the tradeoff that would justify dropping it. |
| Could | Include only if a prototype, spare capacity, or upgrade window supports it. State the promotion condition. |
| Won't | Exclude from this scope. State why and what would justify reopening the decision. |

## Offline design dashboard

Students can select the 2811 or 9567 starting profile, add or edit features, adjust priorities and scoring weights, and compare named concepts side by side. Show immediate changes in estimated match contribution, ranking point contribution, reliability, and build effort. Report feasibility separately, including dependencies, incompatible choices, and limits on packaging or available build time. Keep manual citations and editable estimates visible. Compare an early-event baseline and a later upgrade path. Give each concept a primary role, a credible fallback, and a condition for switching.

### Goal-driven voting and feature cuts

1. **Set the goals.** Start from a team and event profile. Let students add, remove, rename, and weight objectives such as scoring output, speed, maneuverability, and performance under defense. Allow minimum acceptable performance where useful. Keep official rules as hard constraints. Keep the kickoff recommendation available as a reference.
2. **Customize the candidates.** Let students add and edit features, behaviors, and attributes, including their estimated contribution to each goal, build and packaging costs, prerequisites, conflicts, and substitutes. Show the assumptions and confidence behind estimates. Let students change the active concept and re-evaluate it immediately.
3. **Recommend how to spend the votes.** Let each member enter their available vote budget and applicable voting rules, including any per-item cap. Suggest an allocation within those limits and explain why each vote is recommended. Evaluate the added value to the current concept and goals, including dependencies, overlap, and what the feature displaces. Surface ties and estimates that could change the recommendation. Students can override individual choices and ask for a recommendation for the remaining votes. Keep personal allocations and manually entered team tallies visible on the projected copy. Votes communicate support. Performance estimates come from the concept and its assumptions.
4. **Preview cuts as the list narrows.** Before removing an item from the active shortlist, show changes in goal coverage, performance floors, feasibility, and resources freed. Flag direct and indirect dependencies, newly infeasible concepts, and any stated goal that loses its only viable contributor. Offer substitutes or changes that could recover the lost capability. Recalculate after each cut, keep deferred or cut candidates restorable, and record the round and rationale so the team can revisit a decision as assumptions change.

Rehearsal should include changing a goal weight and vote budget, then cutting a low-vote prerequisite that supports a high-priority outcome. A student should be able to explain the revised allocation, see the specific warning, and restore or replace the dependency.

The season file works offline in a browser without accounts, a server, or shared state. Provide import and export so students can retain work, move it between devices, or share a proposal with the student presenting. Keep the generation workflow, source data, and output structure understandable and editable by students.

## Proposed kickoff execution and rehearsal

Follow the [analysis-to-dashboard workflow](analysis-to-dashboard.md) to produce a reviewed season analysis and a structured feature catalog before generating the HTML.

Prepare the prompts, output formats, team profiles, and dashboard generator before kickoff. At release, register the manual and extract the game facts that drive decisions. Draft the recommendations and catalog from those facts, then verify high consequence claims such as point values, thresholds, eligibility, timing, legal field access, and robot limits. Flag unresolved items and generate both outputs from the same reviewed records. Deliver the pack and dashboard by minute 60. Deeper historical comparisons, scouting design, and event modeling can follow where useful.

Rehearse against the [archived 2026 REBUILT manual](../resources/frc/2026/2026GameManual.pdf). Use only sources appropriate to the simulated release date for design recommendations. Freeze the timed output before reviewing postseason results. Check whether a student can explain the game, compare two plausible concepts in their own offline copy, and point to the rule or assumption behind the tradeoff. Check whether Robot Design can use the catalog to identify baseline capabilities, competing features, and the first tests for the weekend. Record what was available at minute 60 and which checks or outputs needed more time.

## What the 2026 materials taught us

| Source reviewed | What to carry forward |
| --- | --- |
| Kickoff Control Document Pack | Preserve source and version tracking, cited extraction, an assumptions register, rule questions, team fit, and a final review. Prepare these structures before the clock starts. |
| 2026 kickoff agents | Preserve distinct jobs such as extraction, synthesis, and claim review. Several roles primarily generate prompts for downstream analysis. Prepare those prompts in advance so students can run the workflow with fewer handoffs. |
| Kickoff slideshow and initial analysis | Keep questions about game objectives, field constraints, offense and defense, and early versus later event priorities. Use the manual to verify the answers. For example, the initial writeup misstated match timing and suggested a possible AUTO multiplier. The archived manual gives 2:20 of TELEOP including endgame, and one point per FUEL in an active HUB in both AUTO and TELEOP (§6.4.2 and Table 6-4). |
| Full and condensed analyses and REBUILT planning notes | Give students a concise handoff with detailed support available. The planning notes' early and later event feature lists show why the dashboard needs editable priorities and upgrade paths. |
| 2811 postseason analysis | Specify end-to-end role performance and test it under representative conditions. Team testimony links the weak scoring role to insufficient usable storage and persistent shooting problems. The report does not isolate either cause or establish an ideal hopper size. It credits defense as a useful role on the district championship alliance without assigning a measured points-denied figure. |

REBUILT provides a concrete tradeoff for the rehearsal. Compare usable storage, collection and feed reliability, delivery rate, mobility routes, and climb opportunity cost as a system. Use qualification bonuses and playoff contribution as separate decision criteria. Scoring benchmarks shifted across the season, but event populations also changed. Use those results to stress assumptions about a concept, without treating them as a forecast for a new game. Record when a scoring or other role falls below its stated floor and when the fallback is feasible for the actual alliance.

The retrospective also found that the reviewed baseline file was generated April 30 and could not establish when underlying priorities or forecasts were first decided. Save dated kickoff and weekend snapshots, their manual revisions, and the assumptions used for each forecast. Preserve failed trials and distinguish missing observations from measured zeroes.
