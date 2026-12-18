# Jeff’s numeric review · CHARGED UP

**Pending · no approval recorded.** Do not use these proposals for numeric ranking, automatic ballots or a claim of measured robot performance. All cases have zero observed trials. No comparable historical data were supplied.

## Exceptions first

- Block E6, L8 and K2 on Q-AUTO and AUTODEC. Block L6 on Q-JOINT and JOINTDEC, L7 on Q-FIT and FITDEC, E7 and L9 on Q-CYCLE and CYCLEDEC. FULLDEC bars combining all four. No held option is in the proposed starting configurations.
- Recheck the shelf assignment, actual drive, staff hours, practice space, usable mass, current and kit opening before accepting the references. Reject any infeasible comparator. Neither a higher estimate nor a vote clears a hold.
- All labor, probabilities, trial counts, estimated outcomes and acceptance targets are rehearsal assumptions. Confirm or replace each, including unknown secondary effects. A missing goal is null. No unmeasured effect is silently set to zero. The reference cases below are local comparisons and must not be added into a robot score.

## Rule inputs

[CHARGED UP English archive](https://github.com/stormbots/Tactics-Strategy-New-Manual/blob/34a25086dc449499b9416cfb2526b3f4da671e6c/resources/frc/2023/2023FRCGameManual.pdf) · April 11, 2023 metadata · [reviewed analysis](analysis.md). Use printed section versions in [manifest](manifest.json). Claim IDs below resolve to exact rule and figure references in [evidence](evidence.json).

| Input | Manual and consequence |
|---|---|
| Opportunities | §§6.1–6.4, pp. 43–45, H309 p. 71, G302–303 p. 60. Legal preload, 15 s AUTO, 3 s delay and 135 s Teleop including final 30 s. Respect the boundary through transition. Reserve 105 s before Endgame in the placement cases. |
| Points | Tables 6-1 and 6-2, pp. 45–48. Retained low/middle/top in AUTO pay 3/4/6, Teleop 2/3/5. Mobility 3. Horizontal triple 5 once, no reused piece. Park 2 excludes Dock. Single AUTO station award 8 or 12, final 6 or 10 per Docked robot. Do not add Dock and Engage. |
| Alliance effects | Table 6-2 pp. 47–48. Activation at 26 station points. Sustainability at six Links or five with both Co-op Grids at three or more pieces. Track qualification RP separately. G405 p. 62 is a special award. Table 6-3 p. 48 gives opponents 5 or 12 for fouls or tech fouls. |
| Legal access | G106–109 pp. 52–55, G202–209 pp. 56–59, G403–405 pp. 61–62, H503–506 p. 73. Gauge extension and zones, keep one piece, clear the human handoff and avoid opponent protection. R101–105 pp. 76–78, R407 p. 86 and I103–104 pp. 113–114 constrain the build and swaps. |

## Proposed calibration

Use the [repository workbook](../../../resources/templates/feature-valuation.xlsx) Setup rows 13–17, Features columns E–K and Q, and Values columns D–P. This packet applies its formulas to the proposals in [features.json](features.json). The workbook’s sample robot is excluded. Retain separate team and phase baselines. Compare the same partner tasks, payload, approach, traffic and terminal state unless an explicit substitution is shown.

- **Scoring output** uses 10 expected match points for +10, the scale of a single Engaged finish. L6 uses alliance points and replaces the solo comparison. Direct points exclude bonuses and include displaced work when present.
- **Speed** uses 2 s saved for +10, about one tenth of the 21 s budget. Lower is better.
- **Maneuverability, defense resilience and reliability** each use 20 percentage points for +10. That is four more successful poses, pressured tasks or fault-free runs per twenty attempts respectively. Match the task and time tolerance. Do not reward a fault prevented twice.
- Apply 10 × direction × (with − without) ÷ benchmark, clamp to ±20, round halves away from zero. Sort both endpoint scores. No proposal clips. Use no preference weights. Low and high are hypothetical bounds, not statistical intervals. Keep the baseline fixed, rerunning the comparison when it changes.
- Labor is combined person-hours across design, build, integration and validation. Lower bound assumes reuse and a clean fit, plan assumes one adjustment, upper bound allows refabrication or retuning. No schedule capacity is assumed. Count shared drive, wrist and practice effort once. Late totals are additional work on a surviving base. Do not add rejected alternatives.

## Worked decisions

1. **E2.** At three attempts over 105 s the nominal budget is 35 s per attempt. Two retained low makes × 2 = 4 points versus zero. Impact +4 with +2 to +6 bounds. Plan 7 + 13 + 9 + 7 = 36 person-hours. A rough direct return is 4/36 = 0.11 expected points per match per person-hour assuming E1 already exists. No separate roller, transport or Link credits.
2. **L2.** Two retained middle makes × 3 less two low makes × 2 = +2. One middle make reverses it to −1. Three yield +5. If the drive and operators cannot repeat the same window, abandon the point estimate. The middle mechanism must deliver more than 4/3 expected isolated makes to beat the four-point baseline.
3. **E7.** A 16 s reference and 15 s case give 10 × (−1) × (15−16)/2 = +5. Bounds of 12 and 20 s map to +20 and −20. The sign can reverse under queues. Keep the route flexible.
4. **L6.** One Engaged plus one Park earns 12. An 80% chance of both Engaged with zero otherwise gives 16, a +4 impact relative to 12. If an isolated top is displaced, 16−12−5 = −1. With an 8-point AUTO Dock the successful pair reaches 28 station points. Record that bonus separately.
5. **K2.** 0.7 × 3 = 2.1 expected points, or +2 after rounding. A single illegal incursion invalidates the proposed test. Stop and recalibrate before reconsideration.

## Approval record

Jeff Ahner · decision pending · date, evidence link and approved revision unset. For each team and phase, transfer the named case into a clean worksheet copy. Verify every benchmark, range, displaced action and hour split. Mark no independent effect only with a recorded reason. Resolve feasibility and obtain dated approval on Setup, Values and Features. Only rows marked Ready for dashboard are eligible for automated ranking or vote allocation. Pending estimates remain editable for provisional comparison. Reopen approval after changing inputs. This offline file has no approval switch.

## 2811 early · Hybrid scorer and midfield reserve

Selected work spans **92–172 person-hours** with 122 in the planning case. Alternatives are excluded.

| ID | Hours low–high | Design + build + integration + validation | Goal | Without → with [low, high] | Impact [low, high] |
|---|---|---|---|---|---|
| E1 | 54–90 | 12 + 26 + 16 + 12 = 66 | Maneuverability | 60 → 80 [65, 90] | +10 [+3, +15] |
| E2 | 26–52 | 7 + 13 + 9 + 7 = 36 | Scoring output | 0 → 4 [2, 6] | +4 [+2, +6] |
| E3 | 6–16 | 2 + 1 + 4 + 3 = 10 | Scoring output | 0 → 2.4 [1.5, 3] | +2 [+2, +3] |
| E4 | 6–14 | 1 + 1 + 3 + 5 = 10 | Defense resilience | 55 → 70 [50, 80] | +8 [-3, +13] |
| E5 | 5–13 | 2 + 3 + 1 + 2 = 8 | Scoring output | 0 → 2 [0, 4] | +2 [+0, +4] |
| E6 | 9–24 | 3 + 1 + 5 + 6 = 15 | Scoring output | 0 → 2.1 [0.9, 2.7] | +2 [+1, +3] |
| E7 | 4–11 | 1 + 0 + 2 + 4 = 7 | Speed | 16 → 15 [12, 20] | +5 [-20, +20] |

- **E1** Route coverage on twenty approach poses versus an untuned chassis. A pose counts only if the loaded robot stops square within one bumper width of the mark inside 10 s. CHARGED UP · 2023-04-11 archive · PDF pp. 19, 20, 54, 55, 76, 77, 78, 83, 84, 85, 86, 113, 114. BASELINE, SIGNOFF, SIZE, ARMOR, MASS, POWER, SIGNAL, CHANGE, STOW, RAIL, CABLE.

- **E2** Three fresh isolated hybrid attempts in 105 s at 2 points per make. Assume one, two or three retained deliveries versus none. No Link, AUTO or cone premium. CHARGED UP · 2023-04-11 archive · PDF pp. 25, 26, 27, 36, 37, 45, 46, 48, 51, 61, 62, 66, 67, 73, 78, 79. HAND, LOW, COUNT, ONE, OBJECT, SAFETY, GRID, FEED, THROW.

- **E3** One bottom AUTO piece retained with 50%, 80% or 100% probability versus no release and no later use of that cell. Compare against delayed scoring separately. CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 45, 46, 47, 67, 68, 71, 72. READY, INPUT, COUNT, ROW, CLOCK, SETTLE, ABORT.

- **E4** Fraction of assigned exits completed under matched legal pressure versus no cues. No credit for denial or Park points. CHARGED UP · 2023-04-11 archive · PDF pp. 45, 47, 54, 55, 56, 57, 58, 59. RELEASE, DEFEND, DENY, PIN, RIGHT, SHIELD, STOW, BASE, SETTLE, PARKWAY.

- **E5** Two isolated bottom attempts yield zero, one or two makes versus an empty bay. Substitute for E2 and remove E3. CHARGED UP · 2023-04-11 archive · PDF pp. 25, 26, 27, 45, 46, 60, 61, 62, 83, 84, 85, 86. LOW, GRID, COUNT, ARMOR, ONE, CARE.

- **E6** Increment over E3 at equal preload retention. A full exit pays 3 at assumed 30%, 70% or 90% success. Invalid if scores or partner routes change. CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 47, 60, 67, 68, 71, 119. AUTODEC, Q-AUTO, ABORT, BASE, HALF, READY, CLOCK, SURVEY.

- **E7** Loaded route seconds including waiting under identical demand. Compare a flexible 16 s reference with a fixed path. Do not convert speed to extra scores. CHARGED UP · 2023-04-11 archive · PDF pp. 28, 29, 30, 31, 66, 73. CYCLEDEC, Q-CYCLE, QUEUE, RAIL, WALL, SINGLE, DOUBLE, FEED.

## 2811 late · Middle-row and shelf generalist

Selected work spans **78–185 person-hours** with 122 in the planning case. Alternatives are excluded.

| ID | Hours low–high | Design + build + integration + validation | Goal | Without → with [low, high] | Impact [low, high] |
|---|---|---|---|---|---|
| L1 | 12–30 | 4 + 4 + 5 + 5 = 18 | Reliability | 75 → 85 [70, 95] | +5 [-3, +10] |
| L2 | 40–85 | 13 + 21 + 14 + 12 = 60 | Scoring output | 4 → 6 [3, 9] | +2 [-1, +5] |
| L3 | 12–32 | 4 + 3 + 7 + 6 = 20 | Maneuverability | 65 → 80 [60, 90] | +8 [-3, +13] |
| L4 | 8–22 | 2 + 2 + 4 + 6 = 14 | Scoring output | 2 → 6 [2, 9] | +4 [+0, +7] |
| L5 | 6–16 | 2 + 1 + 3 + 4 = 10 | Scoring output | 2.4 → 3.2 [1.6, 4] | +1 [-1, +2] |
| L6 | 7–20 | 2 + 1 + 3 + 6 = 12 | Scoring output | 12 → 16 [6, 20] | +4 [-6, +8] |
| L7 | 65–145 | 22 + 35 + 24 + 19 = 100 | Scoring output | 6 → 5 [0, 10] | -1 [-6, +4] |
| L8 | 15–38 | 5 + 1 + 10 + 9 = 25 | Scoring output | 0 → 6 [1.2, 9.6] | +6 [+1, +10] |
| L9 | 6–18 | 1 + 0 + 3 + 6 = 10 | Speed | 19 → 18 [14, 26] | +5 [-20, +20] |

- **L1** Fault-free chassis runs after a mock payload change, versus the same drive with a temporary fixture. Exclude scoring accuracy. CHARGED UP · 2023-04-11 archive · PDF pp. 54, 55, 76, 77, 78, 79, 83, 84, 85, 86, 113, 114. SIGNOFF, BASELINE, CHANGE, MASS, SIZE, SAFETY, POWER, ARMOR, STOW.

- **L2** Three isolated opportunities in the same 105 s. Compare two bottom makes with one, two or three middle makes. Fixed partner allocation and no Link change. CHARGED UP · 2023-04-11 archive · PDF pp. 26, 27, 30, 31, 45, 46, 47, 52, 53, 54, 55, 61, 62, 66, 73. MID, ANCHOR, TARGET, DOUBLE, FEED, COUNT, ROW, STOW, LIMIT, ONE.

- **L3** Percentage of a fixed set of approach poses reached within 8 s versus marks alone. No conversion to extra makes. CHARGED UP · 2023-04-11 archive · PDF pp. 26, 27, 38, 39, 40, 41, 103, 104, 106, 107, 110, 111, 119. SENSORS, SENSE, SIGNAL, TARGET, SURVEY, FACE-K.

- **L4** Compare certain Park with solo Engage or zero at 20%, 60%, 90% chance, no displaced cycle or partner change. Dock-only outcomes need a new calculation. CHARGED UP · 2023-04-11 archive · PDF pp. 22, 23, 24, 45, 47. SENSORS, PIVOT, LEVEL, DOCK, SETTLE, BASE, LAST.

- **L5** At 4 per middle make assume 40%, 80%, 100% retention versus a 3-point low release at 80%. No extra mobility credit. CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 45, 46, 47, 67, 68, 71, 72. ABORT, CLOCK, READY, COUNT, ROW, SETTLE, INPUT.

- **L6** Alliance scenario replacing one Engaged plus Park. Low is one Docked with partner off Community, center is 80% both Engaged and 20% both zero, high is both Engaged. Exclude RP from points. CHARGED UP · 2023-04-11 archive · PDF pp. 22, 23, 45, 47, 48. JOINTDEC, Q-JOINT, THIRD, FINISH, BANK, SIDE, PIVOT, DOCK, SETTLE, RP.

- **L7** Two isolated top chances give zero, one or two makes against two middle makes at 3 each. Replacement comparison only, with no earlier L2 credit. CHARGED UP · 2023-04-11 archive · PDF pp. 26, 27, 36, 37, 45, 46, 51, 52, 53, 54, 76, 77, 78. FITDEC, Q-FIT, HIGH, CONEREACH, POSE, SIZE, LIMIT, TARGET, OBJECT, COUNT.

- **L8** Increment over L5 at unchanged retention, no alternate partner station score. Assume only Engage or zero at 10%, 50%, 80%. CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 45, 47, 60, 67, 68, 71, 119. AUTODEC, Q-AUTO, AUTOCHOICE, HALF, READY, CLOCK, DOCK, SETTLE, SURVEY.

- **L9** Seconds per matched low-delivery task including recovery. Compare a 19 s floor run with shelf service. Do not infer a second scoring gain. CHARGED UP · 2023-04-11 archive · PDF pp. 28, 29, 30, 31, 66, 73. CYCLEDEC, Q-CYCLE, QUEUE, SHUTTLE, ANCHOR, SINGLE, DOUBLE, FEED.

## 9567 early · Kit with a passive cube guide

Selected work spans **6–16 person-hours** with 11 in the planning case. Alternatives are excluded.

| ID | Hours low–high | Design + build + integration + validation | Goal | Without → with [low, high] | Impact [low, high] |
|---|---|---|---|---|---|
| K1 | 6–16 | 2 + 4 + 2 + 3 = 11 | Scoring output | 0 → 2 [0, 4] | +2 [+0, +4] |

- **K1** Two isolated bottom attempts versus no scoring duty. Assume zero, one or two makes. Recalculate against bumper-only results before accepting the effort. CHARGED UP · 2023-04-11 archive · PDF pp. 25, 26, 27, 36, 37, 45, 46, 51, 61, 62, 76, 77, 78, 83, 84, 85, 86, 113, 114. LOW, GRID, OBJECT, ARMOR, SIZE, MASS, CARE, COUNT, ONE, CHANGE.

## 9567 late · Retain the guide and test an exit

Selected work spans **2–8 person-hours** with 5 in the planning case. Alternatives are excluded.

| ID | Hours low–high | Design + build + integration + validation | Goal | Without → with [low, high] | Impact [low, high] |
|---|---|---|---|---|---|
| K1R | 2–8 | 1 + 1 + 1 + 2 = 5 | Reliability | 70 → 85 [65, 95] | +8 [-3, +13] |
| K2 | 5–15 | 1 + 1 + 3 + 4 = 9 | Scoring output | 0 → 2.1 [0.9, 3] | +2 [+1, +3] |

- **K1R** Fault-free guide runs after service versus worn hardware, holding task and cube constant. No second scoring allocation for K1. CHARGED UP · 2023-04-11 archive · PDF pp. 36, 37, 45, 46, 51, 61, 62, 77, 83, 84, 85, 86, 113, 114. LOW, ARMOR, COUNT, OBJECT, ONE, CHANGE.

- **K2** One 3-point mobility award at 30%, 70% or 100% probability versus stationary. No preload or station points. CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 47, 60, 67, 68, 71, 72, 119. Q-AUTO, AUTODEC, HALF, BASE, READY, CLOCK, INPUT, SURVEY, ABORT.
