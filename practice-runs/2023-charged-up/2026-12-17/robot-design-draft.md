# CHARGED UP · Robot design draft

**2811 should prototype the low roller first and keep the mount reversible.** Reserve the late slot for a short lift only if shelf service and middle-row cone handling work under traffic. A hybrid that creates a new Link adds 7 in Teleop compared with 5 for an isolated top. But even filling all nine hybrids leaves at least six upper cones and three upper cubes to reach six Links. The partner mix determines which gap matters. See [match analysis](analysis.md), GAP, MINIMUM and ROW, PDF pp. 45–48.

**9567 should try a passive cube guide first.** Use spare time for one straight, independently stopped mobility routine only after measuring the kit. The late guide recheck is maintenance of the first enhancement.

[Archived English manual](https://github.com/stormbots/Tactics-Strategy-New-Manual/blob/34a25086dc449499b9416cfb2526b3f4da671e6c/resources/frc/2023/2023FRCGameManual.pdf) · metadata dated April 11, 2023. All references use physical pages. [Evidence](evidence.json) supplies exact locators. [Independent review](review.md) cleared the reasoning with [nine held claims](status.json). [Jeff’s packet](numeric-review.md) contains unapproved estimates. Priorities here reflect role and feasibility. Students decide what to pursue.

## What this assumes

The [team brief](../../../docs/kickoff-workflow.md) identifies StormBots and StormBreakers. The [handoff](../../../kickoff/prompts/post-review.md) calls for two 2811 concepts and focused kit changes for 9567. No 2023 team profile, kit drawings, hours available, drivetrain inventory or approved historical measurements were supplied. Assume 2811 can instrument a reusable base, make one removable cassette and practice on a representative rig. Without that capacity retain the low design and drop L2–L9. Assume 9567 has a functioning, inspectable kit drive, little fabrication time and access to ordinary hand tools. K1 depends on an existing opening, K2 on working drive feedback. No prior kit fit is inferred.

Must means required for the stated prototype, Should means the intended next addition, Could means trial only and Won’t means omit this iteration. The selected lists are test configurations. They do not authorize event deployment. Every threshold below beyond the cited manual is a proposed design test. Stop a trial immediately on a safety or rule breach. A hold overrides priority and votes.

## Weekend decisions

1. **Fit and stop.** Mock the fully bumped chassis, single front bay and service envelope before metalwork. The illustrative 30 × 30 in frame consumes all 120 in of perimeter. At 36.5 in over bumpers it leaves just 1.5 in straight gate slack. Measure a smaller alternative if turns bind. Gauge starting height ≤54 in, in-play height ≤78 in and reach ≤48 in from the frame through the full sweep. Keep a single face and travel retracted. Check 6 in corner protection, side exceptions and bumper support before assuming an opening. See SIZE, LIMIT, STOW, ARMOR, PADDING, PACK, SWEEP, PDF pp. 19, 52–55, 76–78, 83–90.
2. **Inspect together.** Check 125 lb match configuration, 15 lb per bumper set and 150 lb inspection union with proper exclusions. Put permanent robot-side mount parts on the robot scale. Audit construction origin, individual cost rule, motors, protected wiring, load under simultaneous drive and lift, breaker access, legal control paths and unpowered extraction. Present all configurations and the console. Seek reinspection after changes unless exempt. See MASS, BUILD, POWER, SIGNAL, SAFETY, PASS, CHANGE, SAFEIN, PDF pp. 77–83, 86, 90–115.
3. **Run whole roles.** Assign the preload, starting lane, Double slots, endgame caller and fallback before queuing. Only one AUTO station award is available. On returns call the free flank and avoid opposing protected volumes. Stow on loss of confidence. Charge one person with recording retained nodes, failed pickups, waiting, fouls, partner displacement and state three seconds after zero. Rehearse moving sequences only in permitted practice. See READY, ABORT, RAIL, WALL, FEED, RIGHT, SETTLE, SURVEY, PDF pp. 19–24, 43–47, 58–60, 71–73, 119.
4. **Keep an exit option.** With three retained AUTO nodes and Endgame reserved, the six-Link schedule allows 21 s per additional success for three scorers or 14 s for two. Abandon a screen if the partners cannot carry that workload. Use observed return plus queue, alignment, settling and margin as the stop-scoring trigger. With either AUTO station award and two final Engaged, keep the third robot clear unless the extra attempt justifies the shared risk. See BUDGET, DENY, THIRD, LAST and BANK, PDF pp. 44–48, 56–61.

## Commitments still blocked

- Q-FIT → FITDEC blocks the top cassette. Gauge both outer targets under load.
- Q-JOINT → JOINTDEC blocks promising a shared deck. Test the intended pair.
- Q-CYCLE → CYCLEDEC blocks fixing the winning acquisition package and route. Alternate complete early and late runs with the same demand and partner assignments.
- Q-AUTO → AUTODEC blocks moving sequences until offsets, stop distances and retained scores are known.
- FULLDEC requires all four releases plus a combined trial. No concept assumes that package. Prototype work on individual components can proceed.

## Catalog

All records originated with Codex. Each ID links to its reviewed claims. Within a phase, alternatives that share a mount cannot be selected together. Phases are separate builds, with late costs incremental to the assumed surviving base.

## 2811 early · Hybrid scorer and midfield reserve

Open with a stationary hybrid release if proven. Use the free flank for floor cubes and Single drops, reserve center gaps and call the return before entering the apron. Park clear of the ramps. If hybrids fill, screen in open midfield only when the team can spare a scorer. If handling fails, stay stowed and protect partner lanes. Leave upper triples and the platform to partners.

**Selected** E1, E2, E3, E4

### E1 · Protected drive and inspection package

**Must · Chassis · Proposed · 54–90 person-hours pending**
Every role needs inspected mobility. Start with a compact differential drive if parts are available. A low-mounted battery, protected harness and accessible breaker keep a one-face drive serviceable after crossing the cable. Gauge the actual bumper envelope.

One chassis supports all trials. Preserve practice time by keeping the controller layout and wheel service simple. Turning to align needs more apron space than strafing. Leave a clear front bay for exactly one cartridge. Use an existing legal lateral drive if a matched approach test saves time without reducing repair access.

**Check** Verify mass, access, wiring, bumpers and stow per the inspection plan and complete ten loaded out-and-back runs over the cable with no grounding, loose connectors or unstowed travel.

- Requires None
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 19, 20, 54, 55, 76, 77, 78, 83, 84, 85, 86, 113, 114 · [BASELINE](evidence.json#L7443), [SIGNOFF](evidence.json#L8225), [SIZE](evidence.json#L1051), [ARMOR](evidence.json#L1087), [MASS](evidence.json#L1071), [POWER](evidence.json#L1183), [SIGNAL](evidence.json#L1231), [CHANGE](evidence.json#L1303), [STOW](evidence.json#L871), [RAIL](evidence.json#L1448), [CABLE](evidence.json#L549)

### E2 · Low roller cartridge

**Must · Handling · Proposed · 26–52 person-hours pending**
This is the minimum useful scoring prototype for the assigned role. Keep the interface removable. A reversible compliant roller pivots over the bumper to collect a floor cube, retains one piece and releases gently into a hybrid. Try upright cones after cubes.

One device covers pickup, carrying and low release. A separate transfer adds another jam point. The front pivot sweeps through the bay used by E5. Cone mass and cube fragility demand adjustable grip. Switch to the simpler E5 if rollers damage cubes or lose repeated cable crossings. Leave cone work to partners if retention fails.

**Check** In ten trials per intended pose, retain and score at least eight, with zero tears, uncontrolled launches or second pieces. Demonstrate disabled removal.

- Requires E1
- Conflicts E5
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 25, 26, 27, 36, 37, 45, 46, 48, 51, 61, 62, 66, 67, 73, 78, 79 · [HAND](evidence.json#L7725), [LOW](evidence.json#L8464), [COUNT](evidence.json#L281), [ONE](evidence.json#L1015), [OBJECT](evidence.json#L677), [SAFETY](evidence.json#L1139), [GRID](evidence.json#L609), [FEED](evidence.json#L819), [THROW](evidence.json#L1031)

### E3 · Stationary preload release

**Should · Autonomous · Proposed · 6–16 person-hours pending**
A quiet start leaves both departure lanes available. Cancel the release if placement cannot be guaranteed. Use a guarded release preset at a legal, pre-aligned start. End the routine stowed without commanding the drivetrain.

The same roller can earn a retained AUTO score with little new hardware. This consumes one hybrid node. Do not count its Teleop replacement again. Hold position without a preload when the intended cell is occupied or the release path is uncertain.

**Check** From ten legal starts per side retain at least eight scores through assessment, never move the chassis into a partner path and stop the roller on timeout.

- Requires E2
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 45, 46, 47, 67, 68, 71, 72 · [READY](evidence.json#L749), [INPUT](evidence.json#L807), [COUNT](evidence.json#L281), [ROW](evidence.json#L297), [CLOCK](evidence.json#L253), [SETTLE](evidence.json#L269), [ABORT](evidence.json#L5634)

### E4 · Stow, screen and park controls

**Should · Driver practice · Proposed · 6–14 person-hours pending**
Give the driver an alternate assignment when the available hybrids run out. A stow indicator and practiced retreat let the driver disengage early, leave a partner lane and Park with all bumpers inside Community.

Reusing driver feedback costs less practice than adding a dedicated defensive mechanism. No denied points assumed. Pressuring a carrier displaces scoring. Avoid protected volumes. For a pin break well before five seconds, establish six feet of separation and wait at least three seconds. Stay on offense if alliance cycle demand is high. Withdraw immediately on protected-zone or tipping risk.

**Check** Run ten pressured returns with legal separation, no contact at protected tape and no penalties. Park cleanly on at least eight after settling.

- Requires E1
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 45, 47, 54, 55, 56, 57, 58, 59 · [RELEASE](evidence.json#L5070), [DEFEND](evidence.json#L4849), [DENY](evidence.json#L4722), [PIN](evidence.json#L911), [RIGHT](evidence.json#L943), [SHIELD](evidence.json#L959), [STOW](evidence.json#L871), [BASE](evidence.json#L333), [SETTLE](evidence.json#L269), [PARKWAY](evidence.json#L1918)

### E5 · Fixed passive cube guide

**Could · Handling · Proposed · 5–13 person-hours pending**
Fallback only. It cannot provide E3’s captive release. A fixed shallow guide corrals one floor cube into a hybrid. Keep it inside the perimeter with legal corner protection.

Few parts can recover low scoring if the roller prototype slips schedule. In this layout the fixed guide occupies E2’s pivot path. Pushing is vulnerable to traffic and still requires control discipline. Prefer E2 once it can carry a cube over the cable reliably.

**Check** Check corner gauges and complete eight of ten guided pushes without trapping a cube, crossing a divider or displacing a second piece.

- Requires E1
- Conflicts E2
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 25, 26, 27, 45, 46, 60, 61, 62, 83, 84, 85, 86 · [LOW](evidence.json#L8464), [GRID](evidence.json#L609), [COUNT](evidence.json#L281), [ARMOR](evidence.json#L1087), [ONE](evidence.json#L1015), [CARE](evidence.json#L999)

### E6 · Moving AUTO exit after release

**Could · Autonomous · On hold · 9–24 person-hours pending**
Hold deployment until mirrored runs prove the braking margin. Add an outer departure only after confirming the rear bumper clears Community and the whole mechanism stops before the restricted half.

Mobility is available without a second pickup. Preserve the existing release first. Wheel slip may cost the preload or block another start. An opposite-side incursion risks more than the mobility award. Keep E3 when offsets or partner assignments change.

**Check** Use twenty offset starts per side in legal practice. Require zero incursions or partner overlaps through transition, at least eighteen full exits and no decline in retained releases.

- Requires E3
- Conflicts None
- Holds AUTODEC, Q-AUTO

CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 47, 60, 67, 68, 71, 119 · [AUTODEC](evidence.json#L13503), [Q-AUTO](evidence.json#L11811), [ABORT](evidence.json#L5634), [BASE](evidence.json#L333), [HALF](evidence.json#L987), [READY](evidence.json#L749), [CLOCK](evidence.json#L253), [SURVEY](evidence.json#L737)

### E7 · Freeze the Single route

**Won’t · Strategy · On hold · 4–11 person-hours pending**
Do not lock the route before traffic and drops are measured. Test a fixed Single queue against opportunistic collection of available floor cubes with the same destination.

An unchanging approach may reduce search time without new hardware. Long queues can erase the entire advantage. A shelf-only fallback needs different hardware. Keep both flank choices and use unclaimed floor pieces when faster.

**Check** Alternate twenty full runs per policy at equal traffic, log misses and late returns, and require better retained points per second with no station loss before reconsidering.

- Requires E2
- Conflicts None
- Holds CYCLEDEC, Q-CYCLE

CHARGED UP · 2023-04-11 archive · PDF pp. 28, 29, 30, 31, 66, 73 · [CYCLEDEC](evidence.json#L12864), [Q-CYCLE](evidence.json#L11171), [QUEUE](evidence.json#L6751), [RAIL](evidence.json#L1448), [WALL](evidence.json#L1516), [SINGLE](evidence.json#L645), [DOUBLE](evidence.json#L661), [FEED](evidence.json#L819)

## 2811 late · Middle-row and shelf generalist

Refit the proven drive for a short lift and wrist. Start stationary with a tested middle release or hold. In Teleop cross to the Double after coordinating slots, retract with one piece and fill assigned middle triples. Approach the station solo only when allocated and proven. If the shelf is busy, wait clear or switch to a safe screen. Use low discharge on carried pieces when alignment is poor. Park when partners need the deck. Refit the early cartridge between matches if shelf service fails and inspection permits.

**Selected** L1, L2, L3, L4, L5

### L1 · Refit and requalify the base

**Must · Chassis · Proposed · 12–30 person-hours pending**
All late layouts assume this drive survives. Verify reserve mass and power before cutting uprights. Keep E1’s inspected drive, remove the low cartridge and add a low central lift interface, strain relief and stow limit.

Retaining the drive preserves operator practice and spares. Only refit labor belongs here. The mast can block visibility, breaker access and battery removal. The union of all inspected hardware still matters. Continue the early robot if the lift cannot leave access or weight margin.

**Check** Weigh the actual configurations and union. Run ten loaded cable crossings and demonstrate a battery change and safe unpowered extraction without disturbing the mast.

- Requires None
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 54, 55, 76, 77, 78, 79, 83, 84, 85, 86, 113, 114 · [SIGNOFF](evidence.json#L8225), [BASELINE](evidence.json#L7443), [CHANGE](evidence.json#L1303), [MASS](evidence.json#L1071), [SIZE](evidence.json#L1051), [SAFETY](evidence.json#L1139), [POWER](evidence.json#L1183), [ARMOR](evidence.json#L1087), [STOW](evidence.json#L871)

### L2 · Short lift and shared shelf wrist

**Must · Handling · Proposed · 40–85 person-hours pending**
The middle row adds cone access for upper Links without the full top reach. Use one controlled wrist for the 37⅜ in Double shelf and the middle row. Receive an upright cone or cube, retract, align, place and back straight out. Keep a low preset.

Sharing the wrist eliminates a handoff. It owns the entire placement gain, including alignment help. The short mast occupies the only mount for L7. No direct floor pickup. Avoid portal entry until hands are clear. Keep E2 if shelf waits or release failures outweigh the additional row value.

**Check** With full bumpers complete eight of ten shelf-to-middle runs per piece, no fin strikes or unsupported drops, and retract safely to low stow on timeout.

- Requires L1
- Conflicts L7
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 26, 27, 30, 31, 45, 46, 47, 52, 53, 54, 55, 61, 62, 66, 73 · [MID](evidence.json#L9071), [ANCHOR](evidence.json#L6293), [TARGET](evidence.json#L629), [DOUBLE](evidence.json#L661), [FEED](evidence.json#L819), [COUNT](evidence.json#L281), [ROW](evidence.json#L297), [STOW](evidence.json#L871), [LIMIT](evidence.json#L851), [ONE](evidence.json#L1015)

### L3 · Alignment presets and manual override

**Should · Controls · Proposed · 12–32 person-hours pending**
Tight clearance makes a recoverable alignment error cheaper than a blind extension. Use local presets and approach marks. Show a tag correction only with plausible pose, age and ID. Leave release to the driver.

A cue can improve positioning without adding another axis. Score gains stay with L2. Cable routing and view can fail at full extension. Avoid waiting indefinitely for a tag. Use visual marks alone if acquisition delay outweighs the correction.

**Check** Cover the tag on alternate approaches. In twenty positions require no automatic releases and at least sixteen centered approaches within 8 s. Check radio traffic under load.

- Requires L2
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 26, 27, 38, 39, 40, 41, 103, 104, 106, 107, 110, 111, 119 · [SENSORS](evidence.json#L8059), [SENSE](evidence.json#L697), [SIGNAL](evidence.json#L1231), [TARGET](evidence.json#L629), [SURVEY](evidence.json#L737), [FACE-K](evidence.json#L3830)

### L4 · Solo pitch cue and park fallback

**Should · Endgame · Proposed · 8–22 person-hours pending**
Provide a solo finish without assuming partner support. Carry the mechanism low, approach a free long ramp, slow through the pivot and cross-check pitch against the lamps. Park before time runs out if entry is blocked.

Reuse attitude sensing. The payoff depends on the final contact state and last score forgone. Late corrective motion can cost the deck. Keep lift stowed, test both directions and confirm no partner requires the approach. Choose Park if safe arrival plus settling exceeds time left or another robot is committed.

**Check** On ten solo loaded entries secure at least eight Docks with six Engaged, no tipping and clean aborts. Check contacts three seconds after zero.

- Requires L1
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 22, 23, 24, 45, 47 · [SENSORS](evidence.json#L8059), [PIVOT](evidence.json#L577), [LEVEL](evidence.json#L593), [DOCK](evidence.json#L345), [SETTLE](evidence.json#L269), [BASE](evidence.json#L333), [LAST](evidence.json#L4452)

### L5 · Stationary middle preload preset

**Should · Autonomous · Proposed · 6–16 person-hours pending**
The new wrist needs its own validation. Disable the preset on a bad start. Index a legal start to the assigned middle node, execute only the stationary place and retract sequence and hold the drive.

Reuse L2 stops and compare against the earlier bottom release at equal partner access. A stalled lift can delay the first trip. Retain a tested low preset with a legal start position. Choose the low preset if retained middle success falls below three quarters of low success at equal risk.

**Check** Retain at least eight of ten middle preloads on each side with no start violation or residual motion at transition. Force a sensor failure and verify safe stop.

- Requires L2
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 45, 46, 47, 67, 68, 71, 72 · [ABORT](evidence.json#L5634), [CLOCK](evidence.json#L253), [READY](evidence.json#L749), [COUNT](evidence.json#L281), [ROW](evidence.json#L297), [SETTLE](evidence.json#L269), [INPUT](evidence.json#L807)

### L6 · Two-robot platform procedure

**Could · Endgame · On hold · 7–20 person-hours pending**
Hold the formation until both robots remain supported and the abort is repeatable. Name the caller, park a third robot away from the ramps and test staggered loading with the actual partner.

One shared procedure can secure Activation after either AUTO station award without risking a third entrant. An undocked contact can remove both engagement bonuses. Do not add this joint delta to a solo projection. Use one solo finish and separate Park if the partner pair is unstable.

**Check** Measure both loaded widths, wheel support and pitch. Record twenty joint outcomes through assessment, including failed second entries. Require positive net value versus solo plus Park and a tested abort call.

- Requires L4
- Conflicts None
- Holds JOINTDEC, Q-JOINT

CHARGED UP · 2023-04-11 archive · PDF pp. 22, 23, 45, 47, 48 · [JOINTDEC](evidence.json#L12701), [Q-JOINT](evidence.json#L11116), [THIRD](evidence.json#L4412), [FINISH](evidence.json#L4562), [BANK](evidence.json#L4370), [SIDE](evidence.json#L1425), [PIVOT](evidence.json#L577), [DOCK](evidence.json#L345), [SETTLE](evidence.json#L269), [RP](evidence.json#L357)

### L7 · Long mast and telescoping wrist

**Won’t · Handling · On hold · 65–145 person-hours pending**
Hold deep reach. The simple two-point Teleop premium is insufficient without a proven loaded sweep. Replace the entire short cassette to reach over the middle pole. A straight top-cone placement leaves only 8.25 in for frame gap plus hardware beyond the pole.

Extra open nodes help when lower rows fill. Test before funding the longer structure and replacement presets. It uses L2’s mount and stroke volume. Remove L2, L3, L5 and their dependents. A heavier top changes pitch response. Stay at middle unless retained throughput and Link coverage beat the short lift with time to retrain.

**Check** Gauge the sweep at both outer targets with adjacent scores, flex and full bumpers. Stay within 48 in reach and 78 in height with measured positive margin. Complete ten clean releases per side and repeat the balance tests.

- Requires L1
- Conflicts L2
- Holds FITDEC, Q-FIT

CHARGED UP · 2023-04-11 archive · PDF pp. 26, 27, 36, 37, 45, 46, 51, 52, 53, 54, 76, 77, 78 · [FITDEC](evidence.json#L12058), [Q-FIT](evidence.json#L10957), [HIGH](evidence.json#L9677), [CONEREACH](evidence.json#L7212), [POSE](evidence.json#L7196), [SIZE](evidence.json#L1051), [LIMIT](evidence.json#L851), [TARGET](evidence.json#L629), [OBJECT](evidence.json#L677), [COUNT](evidence.json#L281)

### L8 · Center station AUTO branch

**Could · Autonomous · On hold · 15–38 person-hours pending**
Hold the branch until braking and settling are proven within the window. After the middle release, run a separate center approach only when the alliance has given this robot the sole AUTO station slot.

It reuses the solo cue and can reduce the endgame burden. Credit only the incremental station outcome. A slipped approach may erase a better partner assignment and leave the robot pointed away from supply. Retain L5 when a partner owns the deck or the pose check fails.

**Check** Test twenty mirrored starts per side with partners. Require zero collisions or boundary incursions through transition and a higher retained alliance total than the simple start. Exercise timeout on a late release.

- Requires L5, L4
- Conflicts None
- Holds AUTODEC, Q-AUTO

CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 45, 47, 60, 67, 68, 71, 119 · [AUTODEC](evidence.json#L13503), [Q-AUTO](evidence.json#L11811), [AUTOCHOICE](evidence.json#L5390), [HALF](evidence.json#L987), [READY](evidence.json#L749), [CLOCK](evidence.json#L253), [DOCK](evidence.json#L345), [SETTLE](evidence.json#L269), [SURVEY](evidence.json#L737)

### L9 · Lock in the Double shuttle

**Could · Strategy · On hold · 6–18 person-hours pending**
The preferred route stays open pending matched runs. L2 funds the prototype alone. Compare the entire shelf-only role against the early floor role on the same traffic script. Time queue entry through low discharge for a common task.

An agreed slot can cut driver search time. Evaluate all missed turns before adopting the policy. Shelf congestion leaves no floor source on this configuration. Changing to E2 requires a pit change. If waits erase gains, return to the early role or coordinate different partners between matches.

**Check** Alternate twenty matched runs per layout. Log wait, misses, retained alliance points, partner time and station displacement. Adopt only on improved complete-role value.

- Requires L2
- Conflicts None
- Holds CYCLEDEC, Q-CYCLE

CHARGED UP · 2023-04-11 archive · PDF pp. 28, 29, 30, 31, 66, 73 · [CYCLEDEC](evidence.json#L12864), [Q-CYCLE](evidence.json#L11171), [QUEUE](evidence.json#L6751), [SHUTTLE](evidence.json#L5880), [ANCHOR](evidence.json#L6293), [SINGLE](evidence.json#L645), [DOUBLE](evidence.json#L661), [FEED](evidence.json#L819)

## 9567 early · Kit with a passive cube guide

Keep the inspected kit drive. Hold through AUTO without a loose preload. In Teleop guide one available floor cube into a free hybrid. Return early to Park. If the insert fails fit checks, remove it before inspection or seek reinspection as required. Run the drive alone and leave the loading queue open.

**Selected** K1

### K1 · Removable cube guide

**Should · Kit · first choice · Proposed · 6–16 person-hours pending**
First kit experiment if a clear opening already exists. No cutting structural members or weakening bumper support. Try a shallow two-cheek insert between protected corners. Guide a single cube along the carpet without trapping, lifting or firing it.

A passive guide uses no new motor or control channel and gives the drive a scoring job. An exposed guide can snag or steer the robot. No shelf service, upper scoring or reliable cone control is assumed. Keep the kit intact if the opening or ground clearance is inadequate. Practice alignment with existing bumpers.

**Check** Measure as-built frame perimeter, clear span, bumper support and height, hole spacing, carpet clearance, full-turn sweep, cable clearance and weight. Test the largest available cube. Require eight of ten guided single-cube scores, no tears and no contact with wheels.

- Requires None
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 25, 26, 27, 36, 37, 45, 46, 51, 61, 62, 76, 77, 78, 83, 84, 85, 86, 113, 114 · [LOW](evidence.json#L8464), [GRID](evidence.json#L609), [OBJECT](evidence.json#L677), [ARMOR](evidence.json#L1087), [SIZE](evidence.json#L1051), [MASS](evidence.json#L1071), [CARE](evidence.json#L999), [COUNT](evidence.json#L281), [ONE](evidence.json#L1015), [CHANGE](evidence.json#L1303)

## 9567 late · Retain the guide and test an exit

Recheck guide fit after wear. Keep the early Teleop and Park role. Test a single straight AUTO exit on an assigned flank with no preload. Stay stationary if braking or partner clearance is uncertain. Skip station entry and leave upper nodes to partners.

**Selected** K1R

### K1R · Retain and recheck the guide

**Must · Kit · first choice · Proposed · 2–8 person-hours pending**
Mandatory condition for retaining enhancement one. Assume K1 was previously fitted and tested. Check wear, fastener marks and guide spacing before carrying K1 forward. Use the same insert and spares.

A short recheck protects practice time and avoids building a second intake. Removing the guide changes the front geometry and may affect any calibrated start. Remove the insert if it drifts under contact. Repeat the driving checks with bare bumpers.

**Check** Compare the current aperture and mount witness marks to the original record. Repeat the ten-run K1 trial including a cable crossing with zero wheel interference.

- Requires None
- Conflicts None
- Holds None

CHARGED UP · 2023-04-11 archive · PDF pp. 36, 37, 45, 46, 51, 61, 62, 77, 83, 84, 85, 86, 113, 114 · [LOW](evidence.json#L8464), [ARMOR](evidence.json#L1087), [COUNT](evidence.json#L281), [OBJECT](evidence.json#L677), [ONE](evidence.json#L1015), [CHANGE](evidence.json#L1303)

### K2 · One straight mobility routine

**Could · Kit · second choice · On hold · 5–15 person-hours pending**
Hold for repeatable stops and a reserved lane. K1R fixes the tested geometry for this variant. Use a distance stop, independent timeout and no preload. Clear the rear bumper from Community and stay on the legal side through transition.

With working drive feedback, the kit may add mobility without a new mechanism. Wheel slip, battery state and guide overhang can change the stop envelope. A partner path takes precedence. If feedback is missing or an added sensor exceeds the time available, retain stationary AUTO. A bare-drive variant needs separate calibration.

**Check** Measure wheel travel per count, front and rear offsets, heading drift and worst coast on charged and depleted batteries. Require positive clearance to center and partners through transition on every run and at least eighteen full exits in twenty per side.

- Requires K1R
- Conflicts None
- Holds AUTODEC, Q-AUTO

CHARGED UP · 2023-04-11 archive · PDF pp. 42, 43, 44, 47, 60, 67, 68, 71, 72, 119 · [Q-AUTO](evidence.json#L11811), [AUTODEC](evidence.json#L13503), [HALF](evidence.json#L987), [BASE](evidence.json#L333), [READY](evidence.json#L749), [CLOCK](evidence.json#L253), [INPUT](evidence.json#L807), [SURVEY](evidence.json#L737), [ABORT](evidence.json#L5634)
