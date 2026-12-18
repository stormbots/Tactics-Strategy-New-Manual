# Feature valuation for kickoff

Use the [feature valuation workbook](../resources/templates/feature-valuation.xlsx) to prepare the numbers that go into the dashboard. It runs in a spreadsheet without Codex, macros, or internet access. Make one copy per team, season phase, and reference concept. Start with the features that could change the weekend decision. Unscored ideas can stay in the written catalog.

## 1. Agree on the measuring stick

On **Setup**, write down the team (2811 or 9567), early or late season, robot role, reference concept, test conditions, and official manual revision. Set one performance metric and one material benchmark per goal. A benchmark is the change in that metric that the team agrees should be worth **10 dashboard points**. For example, a team might choose 10 expected match points per robot as a scoring benchmark. That's a team judgment, so record why it matters. Jeff checks the benchmark and the source before students apply it to a feature.

Use the same units, direction, benchmarks, and comparison conditions for features students will compare. If comparing early and late season in the same dashboard, use a common approved scale and record differences in phase assumptions. The current dashboard shares one value per feature across its two concepts. If a feature's effect changes by phase, report the sensitivity separately or use mutually exclusive scenario-specific feature entries with clear labels. Never add their scores together.

| Dashboard goal | Suggested metric and recipe | What to hold constant |
| --- | --- | --- |
| Scoring output | Expected direct match points per robot. For each legal action, multiply expected successful actions by manual points per success. Use either observed makes or attempts × success rate. Divide the match into legal opportunities and cap attempts by time, inventory, and access. For mutually exclusive actions, pick a feasible schedule. | Match phase, partners, and offense assignment. Keep ranking-point thresholds and estimated alliance bonus effects in a separate note unless the team defines a separate goal. |
| Speed | Seconds to complete a fixed, representative task. Lower is better. Use a loaded route or fixed cycle. | Same route, task, load, and start/end conditions. Count a cycle time gain only where it adds value beyond throughput already credited to scoring. |
| Maneuverability | Percentage of required routes or poses completed within the time and tolerance, in percentage points. | Same route mix, robot load, and access rules. Record route coverage and any compulsory legal or clearance gate separately. |
| Defense resilience | Percentage of assigned tasks completed under representative legal pressure, in percentage points. | Same opposing pressure and assignment. If the scoring estimate already includes the same under-pressure improvement, avoid crediting it twice. For an active defense role, use a defined net-margin metric instead of assuming defensive effects from an alliance’s total score. |
| Reliability | Percentage of normal attempts completed without a jam, fault, or operator intervention, in percentage points. | Same repetitions, objects, traffic, and success criteria. If a reliability gain is already captured in higher scoring success, use a distinct reliability outcome or give that gain one owner. |

Input percentages as numbers from 0 to 100, so an increase from 65 to 80 is 15 percentage points. Use plain decimals for time and point measurements. If one of these metrics is inappropriate for a new game, set a better one for that goal before scoring.

## 2. Score a feature

1. Add a feature on **Features**. Record the capability, prerequisites, conflicts, what it displaces, and a manual page or team assumption. Estimate design, build, integration, and validation labor in person-hours. Enter a genuine zero explicitly. Use the same unit for the dashboard budget.
2. On **Values**, filter by the feature ID and fill the preassigned goal rows. Keep the template row order so the dashboard handoff references stay intact. Hold the reference concept and situation fixed, and enter the expected outcome without the feature and with it. Enter the plausible low and high *with-feature outcomes* in the same units. Start with a prototype, prior measurement, or a transparent assumption. Record the evidence, test conditions, and sample size where available. If the reference outcome is itself uncertain, run coherent low and high scenarios separately and record the paired outcomes in the rationale.
3. For a known lack of separate effect, choose **No independent effect** and explain why. A blank evidence or measurement field leaves the score unready. An unresolved input is not a zero.
4. Keep changes marginal. An intake, hopper, feeder, and shooter might enable the same six additional points. Measure and score the combination as a bundle, or assign those six points to one owner and give the enabling features zero *additional scoring effect*. Record prerequisites and hours on the individual components. When scoring a bundle entry, count its score and labor only once. If using separate increments, specify one fixed order and recalculate when changing the baseline. Avoid adding the full scoring value to each link in the chain.
5. Separate feasibility and preference. Illegal, incompatible, or unsized options need a hard gate or an open question, even if the model finds a large upside. Use Must / Should / Could / Won’t to explain the design decision. A high score can justify testing a feature, but priority also depends on the role, risk, and opportunity cost.

### Calculation

For each goal, let direction be `+1` for higher-is-better and `−1` for lower-is-better. Then:

```text
impact = round(clamp(10 × direction × (with − without) ÷ benchmark, −20, +20))
```

Round halves away from zero. Evaluate both range endpoints with the same formula and sort them, so lower-is-better cases still display the correct low and high impact. Zero means no independent contribution to this goal. A negative value captures a tradeoff. The ±20 cap is a proposed starting calibration, intended to prevent one speculative estimate from dominating. Log any clipped value and revisit the benchmark if clipping is common. The dashboard applies the user’s goal weights afterward. Do not apply those weights in the worksheet.

## Common feature recipes

| Candidate | First calculation or observation | Common tradeoff to check |
| --- | --- | --- |
| Intake, feeder, usable storage, launcher | Compare delivered makes in the same legal scoring windows. Limit each burst by usable inventory, feed rate, target accuracy, and the time left to deliver. Use successful output after jams and recoveries. | More storage can reduce route access or increase refill time. Capacity by itself produces no points. |
| Alternate scoring level or location | Compare expected legal makes × point value per opportunity, including the positioning time needed. Use competing locations as alternatives if only one can be used. | Accuracy, partner congestion, and the value of the time displaced. |
| Autonomous routine | Compare successful starts × expected points per start, including failed runs as zero where warranted. Record any later-game benefit separately. | Starting pose, partner path conflicts, and safe fallback. |
| Endgame feature | Compare achievable outcomes × their probabilities, then subtract expected production forgone during setup and execution. | Late-match scoring, field access, and alliance bonus thresholds. |
| Drivetrain, clearance, alternate route | Check legality and fit first. Compare loaded transit time or route coverage over a fixed path set. | Packaging, traction, robustness, and whether the gain is already reflected in scoring. |
| Assistance or defensive behavior | Compare legal assignment success under pressure or net alliance margin in a matched scenario. Include foul cost, own scoring forgone, and effects on partners once each. | Opponent strength and context. Treat uncertain denial as a broad range. |
| Repairability or driver aids | Compare fault-free task completion, or choose a team-approved recovery-time metric and measure it under the same conditions. | Integration and training effort. Avoid counting the same uptime gain again in throughput. |

## Worked REBUILT example

For a scoring robot, compare a baseline fuel loop with a revised intake, storage, and feed bundle over the same **two 25-second single-HUB active shifts**. Ignore the other scoring windows for this comparison and assume the two concepts perform equally there. The TU22 manual defines shift timing and HUB status on pp. 44–45, and one point per FUEL in an active HUB on p. 47. Use the revision appropriate to whichever season or event you are analyzing. [Archived 2026 manual](../resources/frc/2026/2026GameManual.pdf)

Illustration only: suppose the baseline delivers 24 made FUEL across those two windows. The bundle is estimated to deliver 30, with plausible outcomes of 26 to 34. With a proposed scoring benchmark of 10 match points, the scoring impact is **+6**, range **+2 to +10**. These FUEL counts and the benchmark are invented for the example. The game manual supplies the rules and point value. It does not supply those robot estimates. If the bundle takes 10 design, 8 build, 4 integration, and 2 validation person-hours, the dashboard effort is **24 person-hours**. These numbers are prefilled in the workbook as unapproved sample data. Clear the sample when starting a new case.

## Jeff’s signoff and kickoff handoff

- **Before kickoff:** Prepare profiles, common candidate names, and reusable measurement recipes. Leave season-rule inputs and unverified measurements blank. Students can practice the worksheet using the 2026 manual.
- **After manual release:** Register the official revision and fill verified rules. Students enter estimates, provenance, and reasonable ranges for the initial shortlist. Jeff checks the benchmarks, arithmetic inputs, units, feasibility, overlap, and whether the ranges would reverse the recommendation. Record his signoff in Setup, Values, and Features. The workbook uses a manual signoff field. Clear signoff when editing reviewed inputs or the source revision.
- **For the handoff:** Transfer every proposal to the editable dashboard with its status, ranges and holds. **Ready for dashboard** controls eligibility for automated rankings and vote recommendations only. Follow [the dashboard contract](../dashboard/AGENTS.md) for provisional comparison charts, edit invalidation and release checks. The five point columns map directly to the five editable goal impacts; transfer labor hours, prerequisites, conflicts, rationale, and manual citation too. Carry unresolved items and quantitative ranges in the pack. Show a best and worst case separately when a choice is sensitive to the range. Retain the signed workbook and a dated snapshot with the dashboard so the weekend team can trace a value back to its inputs.

The worksheet prepares values for entry into the dashboard. The 2026 dashboard does not read workbook files directly. The source for rebuilding the workbook is [build-feature-valuation.py](../tools/build-feature-valuation.py).
