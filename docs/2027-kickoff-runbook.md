# Skyview Robotics 2027 kickoff workflow

This is the agreed sequence for the 2027 kickoff. Tactics & Strategy has about 60 minutes from the public release of the manual to prepare the handoff for 2811 and 9567. The larger Robot Design discussion follows kickoff and runs through the weekend. Students and mentors use the handoff to decide what to build and how to play.

## Source boundary

The **unlocked 2027 FRC Game Manual is the only game source for the live kickoff analysis**. The historical archive remains in the repository for rehearsals. Exclude prior manuals, prior analyses, websites, outside sources, and model recall of other games from the live run. Start with a source manifest containing the exact archived file, revision, and page numbering. Keep the broadcast password out of the repository and generated documents.

The deep analysis is the only substantive input to the briefs and strategy package. It must carry the manual’s exact page, section, rule, or table references forward. If a downstream task discovers something absent from the analysis, return to the manual-only analysis stage, revise the analysis, and regenerate affected outputs. Mark unresolved rule interpretations, engineering assumptions, and unreviewed values explicitly. Neither a strategic inference nor Jeff’s signoff makes an estimate an official rule.

## Kickoff sequence

| Step | Student action and deliverable |
| --- | --- |
| 1 | FIRST shares the game manual password during the kickoff broadcast. |
| 2 | Students use the broadcast password to unlock the official 2027 PDF and make sure it opens and shows the expected season and revision. |
| 3 | Run the Codex archive prompt to add the unlocked PDF under `resources/frc/2027/` in `stormbots/Tactics-Strategy-New-Manual` and update the historical resource index. Record the repository path and revision so all later runs use the same copy. |
| 4 | Run the deep analysis prompt package against **only the 2027 manual**. Save a cited `analysis.md` covering rules, design implications, field geometry and access, scoring opportunities, gameplay and robot roles, and the unresolved questions. Show the work behind estimates and strategic conclusions. |
| 5 | Generate the briefs from `analysis.md` alone. Cover robot features, field features and a **field path SWOT**, plus gameplay with distinct **scoring, defense, and autonomous program SWOTs**. Explain the conditions under which a route or approach has value. |
| 6 | Generate the detailed strategy package from `analysis.md` alone. Provide extensive cited gameplay strategy and a robot feature catalog grouped by type and **Must / Should / Could / Won’t**. Show the reasoning, prerequisites, conflicts, impacts, and conditions that would change each priority. Use the valuation rubric and record Jeff Ahner’s review before numeric estimates are used for decisions. |
| 7 | Generate the standalone dashboard from the same reviewed feature records used to populate the strategy package, with strategy prose drawn from `analysis.md`. Check that the dashboard, briefs, and strategy package agree before distribution. |
| 8 | Hand the reviewed documents and dashboard to students and mentors for the Robot Design weekend. Capture decisions, assumptions, and open prototype questions during the discussion. |

## Handoff checks

- **Traceability.** Keep stable IDs and one revision of the analysis and catalog for the handoff. Trace important claims back to the archived manual and distinguish citations, calculations, assumptions, and open questions. Keep low confidence values visible as such. Hold unreviewed values out of numeric voting recommendations.
- **Consistency.** Compare feature IDs, priorities, dependencies, conflicts, approved impacts, and team assignments across the strategy package and dashboard. Check whole concepts for incompatible combinations. A relationship changed during review must be reflected in every affected output.
- **Rehearsal.** Before January, time the complete sequence using an earlier game as the only allowed game source for that rehearsal. Have students exercise the archive step, generate the packages, open the offline dashboard, and verify that a constraint changes the visible concept review. Decide in advance how to hand off verified findings at minute 60 if any work remains open.
- **Still to define.** The kickoff prompts, analysis and catalog formats, generator, timed run responsibilities, and final release criteria need to be settled before the live event. The directed Q&A will inform those decisions.

See the [general kickoff workflow](kickoff-workflow.md), [analysis and generation design](analysis-to-dashboard.md), and [feature valuation rubric](feature-valuation.md).
