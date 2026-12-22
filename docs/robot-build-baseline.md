# Skyview robot build baseline — Jeff calibration worksheet

**Status:** draft; no values approved.  
**Purpose:** capture the recurring work that produces a functional, safe, competition-ready base robot before adding season-specific mechanisms. Use Jeff’s experience with the team to estimate the actual work, not a generic professional shop. This complements [feature valuation](feature-valuation.md) and the [2027 kickoff runbook](2027-kickoff-runbook.md); it does not change the scoring rubric or independently authorize numbers for the voting dashboard.

## 1. Establish the reference build

- Team: 2811 / 9567 (complete separate copies; the 9567 kit baseline may differ).
- Phase: early-season reference build / later upgrade; identify the hardware and degree of reuse.
- Chassis and drivetrain: existing swerve architecture or agreed kit configuration; record what is purchased, reused, or newly fabricated.
- Student staffing, experience, shop access and mentor coverage:
- Definition of ready: safe, controlled driving; battery and electrical system functional; software/configuration saved; required checks passed. Game-specific mechanisms and performance tests are separate.
- Reference season(s), source of estimates, reviewer and date:

## 2. Reusable work packages

Fill one row at a time. Student labor is **active person-hours** (two students each working three hours = six person-hours). Elapsed time is calendar/shop time, not the sum of person-hours. Include typical iteration within the labor range, or put rework in a separate explicit reserve, never both. Mentor hours are separate. Leave unknowns blank or mark TBD, not zero.

| ID | Work package | Completion criterion | Typical dependencies | Student hours low / likely / high | Elapsed shop time | Mentor hours | Evidence / assumptions |
|---|---|---|---|---|---|---|---|
| B01 | Requirements and base layout | Packaging envelope, mounting, service access and reference configuration agreed | Manual legality check; team profile | TBD | TBD | TBD | |
| B02 | Chassis design and fabrication | Frame assembled, squared, inspected and ready for drivetrain | B01; stock and tooling | TBD | TBD | TBD | |
| B03 | Swerve/drivetrain preparation | Modules, motors and related mechanical hardware ready for installation | B01; parts availability; reuse condition | TBD | TBD | TBD | |
| B04 | Mechanical drivetrain installation | Modules mounted, wheels aligned, free motion checked | B02, B03 | TBD | TBD | TBD | |
| B05 | Battery, retention and power distribution | Approved power architecture installed; battery secured and serviceable | B01, B02; components | TBD | TBD | TBD | |
| B06 | Electronics mounting and wiring | Controller, motor controllers, radio/network, sensors and wiring installed; labeled and checked | B04, B05; wiring materials | TBD | TBD | TBD | |
| B07 | Controls software and configuration | Firmware/configuration, device IDs, robot project, driver station and control mapping ready | B06; software can start earlier | TBD | TBD | TBD | |
| B08 | Drivetrain software and calibration | Basic driving, steering/encoder calibration and safe disable verified | B04, B06, B07 | TBD | TBD | TBD | |
| B09 | Base integration and troubleshooting | Electrical/mechanical/software integration faults resolved or documented | B04–B08 | TBD | TBD | TBD | |
| B10 | Baseline verification and inspection prep | Controlled drive test, safety checks, fasteners, wiring, weight/size measurements and applicable manual compliance reviewed | B09; applicable season rules | TBD | TBD | TBD | |
| B11 | Documentation and service readiness | Wiring/configuration reference, spares list, recovery procedure and operator notes available | B06–B10 | TBD | TBD | TBD | |
| B12 | Explicit rework reserve (optional) | Only unusual reserve not already included in individual ranges | Jeff-approved basis | TBD | TBD | TBD | |

Adjust, split, combine or mark not applicable where a reference configuration differs. Common support tasks (inventory, purchasing, CAD review, machine setup, shop cleanup and student training) should be accounted for once as separate rows or included in the relevant packages. Record lead times and waiting separately; don't count them as active labor. Season-specific changes to the baseline require re-estimation.

## 3. Optional reusable mechanism recipes

These are **estimating templates**, not universal baseline costs or guaranteed legal/appropriate features. Add only when applicable. Break each into design, fabrication, assembly, electrical, code, integration and validation where useful. Measure actual ranges from prior builds if comparable.

- Intake/pickup: acquire and control a game piece.
- Storage/indexer/feeder: retain and transfer pieces.
- Placement/launcher: deliver game pieces to the required target.
- Lift, arm or endgame mechanism: achieve position/motion under intended load.
- Vision/localization; autonomous route; driver aids.
- Mounts, guards, packaging, wiring, repairability and prototype/test fixtures.
- Integration with the specific chassis; reserve weight, power, geometry and schedule capacity.

Each recipe needs: feature ID, comparable prior task and year, reuse/new-build boundary, complexity assumptions, dependencies, design/build/integration/validation person-hour ranges, elapsed time, mentor hours and evidence. Never count the same work in both a baseline row and a feature row.

## 4. Capture Jeff’s estimates and validate

Use the January 5 meeting to fill the common baseline first. For each nontrivial row ask:

1. What did a comparable build actually take with Skyview students? Which team, season, staffing and hardware?
2. Which parts were reusable or preassembled? What normally causes delays or rework?
3. What's the low/likely/high student labor estimate, elapsed shop time, and mentor coverage?
4. What work can run in parallel and what is on the critical path?
5. What evidence supports the range (log, timesheet, project records, mentor recollection, or assumption)?

On January 7, cross-check against a prior season's actual build and the feature valuation worksheet. Record discrepancies and rationale; agree which rows Jeff is comfortable approving. Do not promote a working estimate to approved merely because a tool generated it.

| Checkpoint | Record |
|---|---|
| Baseline version / team / reference configuration | TBD |
| Jeff's reviewer/date and status (draft / approved / needs revision) | TBD |
| Approved range and scope exceptions | TBD |
| Changes since prior baseline / reason | TBD |

## 5. Apply to planning without double-counting

- Estimate available student person-hours by discipline and week, with attendance and supervision assumptions. Total baseline low/likely/high labor across applicable packages; subtract it from available capacity **only if the total budget includes this baseline**. If the budget is already incremental, do not subtract again.
- Assess elapsed milestones separately using dependencies, staffing, shared equipment, lead times, and shop schedule. Do not sum parallel elapsed durations or infer a schedule solely from labor totals.
- Estimate game-specific features incrementally against the exact reference build. An upgrade or alternative drivetrain is not charged the full base drivetrain again. A new reference concept requires explicitly re-baselining before comparisons.
- Preserve ranges and uncertainty. If capacity or prioritization decisions reverse in plausible low/high scenarios, flag sensitivity for Jeff rather than displaying an unsupported definitive ranking.
- Manual legality and rule verification are separate from engineering estimates. Keep the manual-only analysis and independent review unchanged; import this baseline as a labeled team input **after** the rule/evidence gate. A read-only informational dashboard should not depend on numeric approval. Numbers remain pending for voting recommendations until the applicable mentor approval is recorded.

Review annually and update with actual student labor and elapsed time after the build. Keep dated estimates and observed results distinguishable; do not silently rewrite signed baselines.
