# CHARGED UP 2023 • Design and match decisions

**Prototype the protected drive, one-face handling and low release first.** Compare the middle-row and shelf package with that floor specialist before committing to a deep lift. A straight top-cone insertion leaves only **8.25 in** for frame setback and hardware beyond the pole center combined. Give up deep reach if it compromises reliable middle scoring, legal stow or station stability. See BASELINE, CONEREACH, LOW, MID, HIGH and FITDEC.

1. **Assign specific nodes to each robot.** Reserve a center hybrid triple, assign compatible upper triples and recalculate after misses. A fresh Teleop hybrid closing a Link beats an isolated top 7–5. Even perfect hybrid play leaves a need for at least six upper cones for the regular six-Link target. See GAP, MINIMUM and SCORE.
2. **Reserve the station for one AUTO path.** A retained top plus Engage is 18 points. Other robots can leave by separate flanks. With either AUTO station award, two Engaged secure Activation. Without one, plan around three or forgo that bonus. Reject a late third arrival that can undo the first two without enough expected upside. See OPENING, BANK, THIRD and FINISH.
3. **Use defense selectively.** In the six-Link example, taking one robot off Teleop scoring compresses the pre-Endgame budget from 21 to 14 robot-seconds per success. Count only scores prevented after catch-up. A single Foul alone offsets denying an isolated Teleop top. See BUDGET, DENY and RELEASE.
4. **Hold implementation commitments.** Q-FIT, Q-JOINT, Q-CYCLE and Q-AUTO block the linked release decisions, including FULLDEC. Route screens and comparison equations remain usable for testing. No team capability, observed cycle rate or partner fit assumed.

**Scope.** Rehearsal snapshot charged-up-2026-12-17. Only the pinned English manual was used. Use physical PDF pages. The cover is unnumbered, pp. 2–5 use Roman numerals, and pp. 6–142 match printed numbering. Stable IDs connect the calculations, routes and SWOT analyses to the rule ledger below and to evidence.json. The section inventory there covers all 142 pages. No decision figure remains unreadable. Exact production tolerances, component-level approval of a particular build and field performance remain outside the evidence. No external drawings, updates or event results used. No event-specific change to either bonus threshold appears in this snapshot (EVENTS, RP, RANK, pp. 135–136 §11.9 and glossary pp. 137, 138, 142). See [independent review](review.md) and [checkpoint status](status.json) for this snapshot.

## Route atlas

Read a cycle as a sequence of segments. Pick a Community exit, transit line, source and return to an assigned opening. Reserve the return lane separately. The two ends reflect the same constraints in Fig 5-6, but tags and alliance colors change. The figures support topology and nominal screens only.

**SPACE** Across the 216 in Community the centered 97.25 in station leaves (216−97.25)/2 = 59.375 in nominal per flank to the boundary plane. Grid far tape edge to near station edge is 98.625−76.125/2 = 60.5625 in nominal along center. These are upper geometric screens before structure, cable, tape, turning sweep and operating margin.  *From ZONES, PIVOT, SCOPE.*

**SIDE** Straight, centered, identical bumper-inclusive rectangles on the 96 × 48 in deck without overhang or clearance require transverse width ≤48 in for two or ≤32 in for three, depth ≤48 in. More generally sum widths plus all gaps ≤96 in. A geometric screen for this formation only. Dock scoring tests contact.  *From PIVOT, DOCK.*

**RAIL** Between scoring rail and short station edge, crossing cable.  *From MAP, CABLE, SPACE.*

**WALL** Between station and Barrier side, threading past loading-zone tape beyond the wall.  *From MAP, ZONES, SPACE, RIGHT, STOW.*

**DECK** Along long-edge ramps from Grid or midfield. Traverse across both or terminate on station.  *From PIVOT, LEVEL, DOCK, CARE.*

**MARKS** Short out-and-back to own staged pieces beyond Community, including outer versus inner approach.  *From MARK, START, HALF, BASE.*

**CROSS** Midfield diagonal between Community exits and own Loading Zone mouth across the opposing traffic stream.  *From MAP, ZONES, RIGHT, ONE, HALF.*

**CHUTE** Approach along own Loading Zone to guardrail feed.  *From SINGLE, MAP, FEED, BORDER.*

**SHELF** Continue down Loading Zone to Double, choose rail-side or Grid-side shelf.  *From DOUBLE, MAP, FEED, BORDER.*

**FACE** Grid-side apron between station and targets, subdivided into center and restricted ends.  *From GRID, TARGET, SPACE, ZONES, COUNT.*

**PARKWAY** Finish on Community carpet off station, clear of ramps and scoring work.  *From BASE, DOCK, SPACE, SETTLE.*

### Pass 1 • Physical routes and choke points

|Route / claim|Strength|Weakness|Opportunity|Threat|
|---|---|---|---|---|
|RAIL-P|Rail defines continuous edge|Raised strip spans exit|Approach outer mark away from Barrier|Exit piece at rail narrows clearance|
|WALL-P|Avoids scoring-rail cable|Barrier base takes floor space|Line toward own loading route|Colored tape steps across preferred cut|
|DECK-P|Direct central opening|Moving obstacle|Avoid occupied flanks when clear|Tilt can present steep far side|
|MARKS-P|Near supply without long crossing|Inner marks behind station from center|Approach inner from outside station|Adjacent partner paths converge at 48 in pitch|
|CROSS-P|Room to change flanks beyond structures|Mouth concentrates traffic|Switch entry before merging|Legal screen can divert into protected tape|
|CHUTE-P|Side entry avoids deep corner|One opening at rail|Leave end wall free for partner|Turning can obstruct deeper shelf approach|
|SHELF-P|Two output positions|End wall forces reversal or turn|Split partner destinations|Grid-side structure and rail-side boundary constrain different edges|
|FACE-P|Connected target frontage|Center approach bounded by ramp|Translate inside after flank entry|Outer rail or Barrier clips off-axis approach|
|PARKWAY-P|No need to mount platform|Stepped tape boundary|Use free flank last|Blocks late inbound robot if parked too soon|

Each row inherits the route evidence plus the following conditions. RAIL-P (MARK, MAP) · WALL-P (CABLE, RIGHT) · DECK-P (SPACE, LEVEL) · MARKS-P (SPACE, PIVOT) · CROSS-P (STOW, PIN) · CHUTE-P (DOUBLE, ZONES) · SHELF-P (SINGLE, RIGHT) · FACE-P (PIVOT, CABLE) · PARKWAY-P (GRID, ZONES).

### Pass 2 • Tasks and traffic

|Route / claim|Strength|Weakness|Opportunity|Threat|
|---|---|---|---|---|
|RAIL-T|Outbound mobility path|Must clear last bumper past local tape|Return same lane with outer piece|Wrong clearance call loses mobility|
|WALL-T|Alternative one-piece shuttle|Stow before opponent tape|Take when partner claims rail|Even incidental opponent contact inside costs foul|
|DECK-T|AUTO balance or Endgame scoring|Traversal and settling contend|Claim one AUTO station role|Late transit can ruin partner engagement|
|MARKS-T|Second AUTO piece without human feed|Four finite marks|Reserve a missed pickup for Teleop|Unannounced retry conflicts with partner|
|CROSS-T|Connects both feeds|Must ferry one in open field|Recover a loose piece instead|Forceful long feed outside Community costs Tech|
|CHUTE-T|Teleop floor or catch feed|Requires synchronized release|Divert shelf queue here|Miss leaves loose piece near next pickup|
|SHELF-T|Stage piece on slider|Shared portal serializes handoff|Request orientation before shelf moves|Touch during robot contact triggers warning|
|FACE-T|Choose open node by marginal Link|Occupied node wastes attempt before completion|Close across adjacent Grids|Blocking release with robot invalidates count|
|PARKWAY-T|Preserves two while others settle|No contribution to Activation|Abort climb while clear exit remains|Touching station undocked can cancel Engage|

Each row inherits the route evidence plus the following conditions. RAIL-T (MARK, BASE, SETTLE) · WALL-T (ONE, RIGHT, STOW) · DECK-T (CLOCK, DOCK, BASE) · MARKS-T (CLOCK, ONE, INPUT) · CROSS-T (ONE, THROW, FAIR) · CHUTE-T (ONE, SINGLE, FEED) · SHELF-T (ONE, DOUBLE, FEED) · FACE-T (ROW, EXTRA, COUNT) · PARKWAY-T (DOCK, BASE, CLOCK).

### Pass 3 • Robot capabilities to test

|Route / claim|Strength|Weakness|Opportunity|Threat|
|---|---|---|---|---|
|RAIL-K|Straight stowed drive sufficient in principle|Needs belly and approach clearance|Tune retention over cable|Bounce can shed cube|
|WALL-K|Compact footprint avoids ramp|Must track whole robot and bumper separately|Interlock deployment before boundary|Localization bias exposes arm|
|DECK-K|Drive and pitch sensing can serve two phases|Must clear moving breakover|Share low stow with travel|Partner weight shift defeats single-robot tuning|
|MARKS-K|Floor intake reusable in Teleop|Unknown pickup pose|Detect miss and abort near center|Overrun reaches forbidden half|
|CROSS-K|Stowed payload protects handling hardware|Acceleration competes for current|Reuse retention and heading control|Collision exposes bumper gaps|
|CHUTE-K|Floor recovery reuses mark intake|Bounce and cone pose vary|Catch before landing if tested|Fixed catcher misses with setback change|
|SHELF-K|Lift can serve shelf and Grid|Must reach 37⅜ in plus grasp offset|Reuse release orientation|Offsets and neighboring structure spoil blind preset|
|FACE-K|Poles and tags offer alignment|Deep targets consume reach|Use hard presets with visual correction|Occlusion or fin collision on withdrawal|
|PARKWAY-K|Drive-only finish|Driver must judge full bumper envelope|Add boundary cue|Coast after zero risks tape or ramp|

Each row inherits the route evidence plus the following conditions. RAIL-K (OBJECT, ARMOR) · WALL-K (LIMIT, STOW, RIGHT) · DECK-K (SIDE, ARMOR, LEVEL) · MARKS-K (OBJECT, ONE, HALF) · CROSS-K (POWER, ONE, HIT) · CHUTE-K (SINGLE, OBJECT, ONE) · SHELF-K (DOUBLE, TARGET, OBJECT) · FACE-K (TARGET, LIMIT, SENSE) · PARKWAY-K (BASE, DISPLAY, DOCK).

## Match decisions and break-even tests

### Scoring • manage the whole board

**LINKMATH** For each uninterrupted row run of n occupied nodes count floor(n/3) Links, then sum across runs. This packs the maximum disjoint triples because each consumes three and consecutive triples attain that bound. A bridge joining runs a,b creates floor((a+1+b)/3)−floor(a/3)−floor(b/3), either zero or one. Four contiguous score one, six score two. Full board 27 occupied, nine Links worth 45 points before supercharge.  *From GRID, ROW, EXTRA.*

**MINIMUM** Ordinary Sustainability by placement needs ≥18 distinct scored nodes or ≥15 with Co-op. At most three Links are hybrid. Each upper triple needs exactly two cones and one cube. Thus ≥6 upper cones and ≥3 upper cubes for six, or ≥4 and ≥2 for five. All hybrids plus a full upper row realize six. All hybrids plus two disjoint upper triples realize five if both meet Co-op. Own full hybrid row already includes three center pieces. Opponent G405 awards are a separate exception.  *From LINKMATH, RP, THROW.*

**GAP** Teleop on fresh nodes with no lost scores and no supercharge, a hybrid closing a new Link adds 2+5 = 7 points vs isolated top 5. At equal time and zero on failure, hybrid wins expected points when 7p_h > 5p_t, i.e. p_h > (5/7)p_t. For isolated top vs isolated middle compare 5p_t/t_t to 3p_m/t_m in points/s including complete cycle and misses. Equal success permits top to take <5/3 as long for strictly greater rate. Recompute if partners can fill the same gap.  *From ROW, LINKMATH, EXTRA, SETTLE.*

**BUDGET** Teleop before Endgame is 135−30 = 105 s. With three durable AUTO placements all contributing to target triples, six Links require ≥15 further placements or five per robot if evenly split. Five Links require ≥12 or four each. If reserving all Endgame, no downtime and exactly those completions, mean time budget 105/5 = 21 s or 105/4 = 26.25 s per success per robot including failed attempts. For one defender doing no Teleop scoring, aggregate budgets become 210/15 = 14 or 210/12 = 17.5 robot-seconds per success across two scorers. Uneven loads and end positions can bind earlier.  *From MINIMUM, CLOCK, RANK, SETTLE.*

**SCORE** Strength — hybrid accepts either piece and any row can close a Link. Weakness — hybrid-only scoring saturates at nine and upper cube slots alone cannot form a Link. Opportunity — assign center hybrids and reserve upper cubes for partners’ cone pairs, recheck displayed bonuses, repair lost AUTO nodes. Threat — two robots targeting one gap waste a trip. Recount the board before chasing extras because opening a single node disables all supercharge credit.  *From GAP, BUDGET, DISPLAY, COUNT, EXTRA, MINIMUM.*

**QUAL** For eligible qualification teams compare expected RP = 2P(win)+P(tie)+P(Activation)+P(Sustainability), probabilities including any eligibility losses. No independence assumption. With equal tie and other bonus chances, +ΔP(bonus) offsets up to ΔP(bonus)/2 lost win probability. Playoffs optimize winning including applicable tiebreaks.  *From RP, RANK, BRACKET, FAIR.*


### Endgame • preserve shared credit

**BANK** Ordinary station total = A + d × (6+4e) points. A = 0,8,12 from AUTO, d = final Docked count, e = 1 if Engage condition holds, else 0. Park contributes zero to Activation. With A=0 need three Engaged (30), A=8 or 12 needs two Engaged (28 or 32) or three Docked without Engage (26 or 30). Two Docked without Engage plus 12 gives 24. One Engaged plus 12 gives 22. Both miss. No mixed 10+6 on a single station in ordinary scoring.  *From DOCK, LEVEL, BASE, RP, RANK.*

**THIRD** Two Engaged plus separate Park = 22 Endgame points. All three Engaged = 30 (+8), three merely Docked = 18 (−4). With just those outcomes attempt beats 22 if 30p+18(1−p)>22, so p>1/3. If failure instead leaves two Docked and third touching station undocked but parked clear of both robots =14 (−8), need p>1/2. If failed robot also misses Park, 12 implies p>5/9. In 14-point case even A=12 yields only 24 station points vs ≥28 with two Engaged and A≥8. Include any lost final cycle separately.  *From BANK, BASE, DOCK.*

**LAST** For a single robot choosing certain Park vs Engage attempt yielding only Engage or zero with no partner effects, require 10p > 2+v, where v is expected points from extra scoring forgone. Giving up one certain isolated top (v=5) requires p>0.7. If two partners are involved, compare whole outcomes under THIRD and QUAL instead. Start return when time remaining reaches measured return + queue + align + settle + safety margin, all in seconds. Budget no powered motion after zero.  *From THIRD, QUAL, CLOCK, SETTLE, GAP.*

**FINISH** Assign a station caller. Verify AUTO award separately because outer yellow lamps do not distinguish 8 from 12. Reserve a tested approach and clear ramp for partners. With AUTO station points, prioritize a verified two-robot Engage for Activation. Keep third clear unless joint trial outcomes and RP justify adding it. With zero AUTO station points, only three Engaged reach ordinary Activation, so weigh that upside against disrupting two.  *From BANK, THIRD, LAST, DISPLAY, SIDE, DECK-T, PARKWAY-T.*


### Defense • budget lost offense and contact exposure

**DENY** Over a fixed interval, net expected change in point margin = D−L−5F−12T−K. D is opponent points actually lost after reroutes and catch-up, L own alliance points displaced, F,T expected additional Foul and Tech counts conceded and K other net point losses excluding already counted effects. One isolated top denied vs one isolated middle forgone leaves 2 points before exposure. With no other costs, F must be <0.4 if T=0 or T <1/6 if F=0. A delay without a changed final score is worth zero here. Cards, auto-awards and RP effects require separate outcome checks. Never plan a violation.  *From COST, GAP, DISCIPLINE, QUAL, SHIELD, STATION.*

**DEFEND** Strength — a single compact robot can impede a route and force redirection in open midfield in Teleop. Weakness — removes scoring bandwidth and can obstruct partners. Opportunity — after own preload and safe mobility, shadow a critical upper-piece carrier away from protected tape when the alliance can absorb lost cycles. Threat — an opponent can initiate contact against an intruder, and forced movement, pin resets, damage and station awards can reverse the margin. Avoid G405 entirely.  *From DENY, BUDGET, CROSS-P, PIN, RIGHT, FAIR, HIT, THROW.*

**RELEASE** Select a solo lateral screen in open field clear of both protected volumes. Keep arms in and bumper contact controlled. Break before five seconds allowing time to achieve six feet of separation, wait at least three seconds before retry. Never coordinate closure. Abort on tipping risk, contested tape, or lost partner lane. Withdraw early enough to clear station approaches before Endgame, return via free flank to Park or assigned station position.  *From DEFEND, PIN, STOW, SHIELD, STATION, HIT, FINISH, RAIL, WALL.*


### Autonomous • preserve fallback value

**OPENING** Ignoring new Links, one retained top plus mobility = 6+3 = 9. Top plus Engage = 18, adding mobility makes 21 only if bumpers fully exit first or otherwise during AUTO. Top plus mobility plus a second top = 15. If one partner already earns station credit the second station attempt offers no additional AUTO slot. In 15 s require release + travel + acquisition + return + second alignment/release + margin ≤15 s for a two-piece path, counting concurrent actions once.  *From CLOCK, SETTLE, BASE, ROW, DOCK.*

**AUTOCHOICE** After an identical retained preload, compare mutually exclusive branches. If safe mobility yields 3 and risky station-only attempt yields 12 with probability e, 8 with probability d and otherwise zero, choose station on points when 12e+8d>3. With no Dock-only fallback, break-even e=25%. Against certain mobility plus certain second isolated top require >9, so e>75% if d=0. Adding mobility to certain Engage at risk of falling to Dock-only costs 4 per downgrade. With certain mobility and only these outcomes, net =3−4P(downgrade). Include partner effects, bonus chances and ending pose separately.  *From OPENING, QUAL, BANK.*

**AUTO** Strength — reserved preload starts with payload and AUTO gives one extra point per occupied row target relative to Teleop. Weakness — 15 s with no intervention and a single station award. Opportunity — allocate independent outer departures to obtain mobility and leave center to a station specialist. Threat — pickup variability, drift through center before Teleop, stale vision, failed station settling and later removal of preload score.  *From AUTOCHOICE, READY, INPUT, HALF, MARKS-T, SENSE, SETTLE.*

**ABORT** Preselect side, starting pose, mark type and lane with partners. Check entire start footprint and preload. Release, confirm clearance, stow, then run only assigned branch. Outer robots clear tape with rear bumper, stop short of center with full swept envelope and braking reserve, retry only inside reserved time/space. Center robot approaches alone and stops to settle. On weak pose confidence or late pickup cancel next action and hold clear through transition. No retries through a partner path.  *From AUTO, MARKS-K, RAIL-T, WALL-T, DECK-T, READY, HALF, CLOCK, INPUT.*

## Complete roles and robot concepts

### Sequences to rehearse

**SHUTTLE** Outer scorer starts with a reserved upper target, runs ABORT with RAIL to the outer mark and returns only on a validated branch. In Teleop use any retained pickup first, then exit RAIL, cut across CROSS, enter own Loading Zone and request a SHELF piece. Human clears hands before robot approach. Grasp one, retract and confirm, reverse through CROSS and use WALL to FACE if opponent-zone margin is sound, else RAIL. Release and back clear. Switch to CHUTE floor recovery if equipped and the queue warrants it. Finish in assigned station slot or PARKWAY.  *From ABORT, RAIL-K, RAIL-P, SHELF-K, SHELF-P, SHELF-T, CROSS-K, CROSS-T, WALL-K, WALL-P, WALL-T, CHUTE-T, FACE-T, SCORE, FINISH, FEED.*

**ANCHOR** Center robot takes a separate preload node, drives DECK to settle alone in AUTO and leaves only after transition. In Teleop, shelf-only MID crosses via CROSS to SHELF. Agree on separate Double slots or alternate arrivals with SHUTTLE. Wait off the approach while busy, confirm human hands clear under H506, grasp one and stow before returning. Only a robot equipped for floor retrieval should recover an unclaimed MARKS piece or collect on the floor after CHUTE release. Reserve a direct catch for a proven catcher. Deliver to FACE, alternating with SHUTTLE on the return lane. Re-stage for station when LAST requires. Third robot on independent side starts with easy hybrid preload and mobility, feeds missing hybrid Links or switches to RELEASE only when DENY and BUDGET justify it. Keep station exit reserved and default to PARKWAY if two already secured Activation.  *From DECK-K, DECK-P, ABORT, MARKS-P, MARKS-T, CHUTE-P, CHUTE-K, SHUTTLE, FACE-P, FINISH, RELEASE, LAST, DENY, BUDGET, SHELF-T, SHELF-K, FEED.*

**QUEUE** For same return target and success value compare expected seconds per successful delivery (including drops and retries). With deterministic equal success choose shelf if t_s + q_s < t_c + q_c, where t includes travel, pickup, return, align, release and retract and q is waiting in seconds for shelf s or chute c. If per-attempt probabilities differ use expected points per attempt / expected seconds per attempt, including failed time. For last cycle also check available time and board marginal points.  *From GAP, LAST, SHUTTLE, ANCHOR.*


### Geometry and test boundaries

**POSE** Screen a face-normal top-cone approach with frame side g inches from front plane and robot hardware reaching b inches beyond the pole axis. Assume pole center alignment at release. Measure actual gap, gripper offset, flex and overshoot with full bumpers and payload. This hypothetical pose is not required by rule.  *p. 27 Fig 5-16, p. 78 Fig 9-2*

**CONEREACH** Under POSE, g+39.75+b ≤48 in leaves g+b ≤8.25 in for top cone, versus 25.25 in for middle. A straight upright base-above-tip insertion would put cone top above 46 + 12.8125 = 58.8125 in, leaving <19.1875 in below 78 for lift clearance and hardware above cone if kept under that plane. Height limit applies to robot. Check full sweep and withdrawal around fin and lower pole. This test does not bound offset placement strategies.  *From POSE, LIMIT, SIZE, TARGET, OBJECT, COUNT.*

**PACK** For scale only, try a 30 × 30 in rectangular frame with illustrative 3.25 in bumpers per side (nominal ¾ + 2½ before fabric and mount changes) and hypothetical 50 in stowed height. Measure finished bounding box in every pose, verify with gate and perimeter gauges.  *p. 89 Fig 9-7, p. 77 R104*

**SWEEP** PACK yields 120 in perimeter, 36.5 in overall width and ~51.62 in flat rotation diameter (36.5√2). Nominal straight gate slack 1.5 in. Three abreast need 109.5 in, exceeding the 96 in deck by 13.5 in under SIDE. Two leave 23 in total across width. A full spin fits the idealized 59.375 in flank with only ~7.76 in total surplus before obstructions. No allowance here for protruding cargo or dynamic drift.  *From PACK, MAP, SPACE, SIDE.*

**BASELINE** Prototype compact protected drive with one working face, captive single-piece retention, positive stow and power-off release first. Gauge the footprint before committing frame cuts. Compare a turn-to-align drive to lateral alignment on the same restricted-end approaches. One face reduces conflicting deployments but can cost turning time. Limit speed and lift while traveling, interlock opposite deployments, default stowed on loss of zone confidence. Reserve service access and test with a dead battery.  *From RAIL-K, WALL-K, FACE-K, CROSS-K, ARMOR, SAFETY, MASS, SIZE, POWER, CHANGE, STOW, BORDER, ONE.*

**HAND** For a floor pickup, compare pivoting over intact bumper against a center opening. The latter preserves only the space between mandatory corner segments and exposes internals in contact. A shared compliant roller or jaw must retain a 23 oz cone under cable shock without rupturing a 2.5 oz cube. Check tilted poses, wear, trapped-piece release unpowered and drop direction. A separate orienter can save repeated driver alignment but occupies lift volume and introduces jams.  *From BASELINE, OBJECT, HIT, PADDING, ARMOR, CARE, SAFETY, RAIL-T, CHUTE-K.*

**SENSORS** Try pitch feedback with a deadband inside Level and stationary settling tests. Verify station lamps and partner contact independently. For alignment compare tagged pose plus local odometry with manual presets under occlusion and changed orientation. Gate automatic release on plausible tag ID, age, alignment and possession. Keep operator fallback in Teleop. Log actual bandwidth, current, delay and missed locks. Calibrate statically at survey, exercise motion only in permitted practice.  *From SENSE, SIGNAL, DISPLAY, LEVEL, DECK-K, SURVEY, CALL, INPUT, POWER.*

**SIGNOFF** Before committing, weigh each complete build and union of inspected modules separately, verify non-kit FMV and build origin, lock starting size, manual release and moving envelope with gauges. Audit exact device list, wire protection, breaker access, disabled behavior, console and any air system before inspection. Ask LRI about changes, plan student-led recheck with energy removed. Avoid late uninspected swaps in short playoff turnarounds.  *From MASS, SIZE, BUILD, SOURCE, POWER, SIGNAL, AIR, CHANGE, SAFEIN, PASS, ROSTER, SAFETY, LIMIT, READY.*


### Comparing bundles

**LOW** Floor specialist. BASELINE + HAND with low discharge, no high lift. Preloaded hybrid and side mobility, collect staged or chute pieces, fill hybrid gaps, transition to legal midfield defense when useful and finish on carpet. Lower integration burden by deleting elevated positioning. Depends on partners for all upper Links, lacks shelf-direct fallback and suffers if hybrid slots fill early. Measure reliable two-piece-type acquisition, lane time and retained Park.  *From BASELINE, HAND, CHUTE-K, MARKS-K, SCORE, AUTO, RELEASE, PARKWAY-K, MINIMUM, SIGNOFF.*

**MID** Middle and station generalist. BASELINE with one lift, controlled wrist, shared shelf/middle gripper, low release and SENSORS pitch option. Preload middle and AUTO station, then use the ANCHOR shelf branch for assigned middle triples with hybrid fallback, joint station or Park. Share lift between the 37⅜ in supply and middle scoring, but shelf-only pickup forfeits loose pieces. Relative to LOW, add controlled axes, tuning and stability work. Test release over walls, around pole and back to low stow while partner approaches.  *From BASELINE, SHELF-K, TARGET, FACE-K, FINISH, SENSORS, ANCHOR, MINIMUM, SIGNOFF.*

**HIGH** All-row candidate. Add deep reach and floor pickup to MID, with compliant dual-piece wrist or internal handoff. Choose an outer second-piece branch or station assignment before start, run SHUTTLE with high targets when GAP warrants and retain station fallback only after stowed testing. Adds two Teleop points over middle at identical success and Link state, plus more open targets. Additional tasks include managing interference among lift, transfer and rolling intake, flex, tip resistance, wiring travel, blocked vision and longer recovery. Measure full cycle with failed transfers and lost low-row opportunities.  *From MID, HAND, CONEREACH, SHUTTLE, GAP, AUTOCHOICE, SWEEP.*

**VALUE** Compare whole alliance runs with the same partner tasks, start pieces, traffic and terminal state. Assign each actual score and Link delta once, including displaced partner work and held end points. Intake, wrist, camera and drive can improve the same placement. Credit only the change in success, time or access attributable to their combination. Separate AUTO and Endgame station credits, shared engineering effort once. Track person-hours for CAD, fabrication, software, calibration, maintenance and practice separately. No effort or performance estimates supported by this PDF.  *From LOW, MID, HIGH, BUDGET, QUAL, BANK, GAP.*


### Holds and release tests

**Q-FIT** Does the final hardware reach, release, retract and stay legal at the outer top nodes? Confirm actual frame-to-grid gap, gripper sweep, deflection and margins on a full-depth mockup including earlier scores, fin and both outer boundaries. Nominal dimensions alone cannot certify this.  *p. 17 §5, p. 27 Figs 5-15–16, p. 78 R105*

**Q-JOINT** Can the intended partners enter, remain fully supported and settle together before zero and through assessment? Measure bumper and wheel locations, joint pitch, time and score distribution on representative tilting hardware, including failed late approach and undocked contact.  *p. 23 §5.4, p. 45 §6.4, p. 47 §6.4.2*

**Q-CYCLE** Which bundle and route delivers the highest retained alliance contribution? Run paired trials with variable piece poses and portal variants, record full cycle distributions by outcome, station displacement, opponent delay and fouls. Include failed runs and rework hours.  *p. 29 Fig 5-18, p. 31 Fig 5-21, p. 47 Table 6-2*

**Q-AUTO** Which start and fallback paths are repeatable inside the 15 s and pre-Teleop boundaries? Verify mirrored starts, legal H309 contact, mark offsets, partner paths, time to stow, stopping distance, disable drift and retained score in full sequences. No dynamic testing in T401 window.  *p. 44 §6.2, p. 60 G302–303, p. 71 H309*

**FITDEC** Held. Commit deep extension only after Q-FIT clears, preserving middle and low access.  *From HIGH, Q-FIT.*

**JOINTDEC** Held. Approve a specific two- or three-robot formation only with Q-JOINT data and a scored abort plan.  *From FINISH, Q-JOINT.*

**CYCLEDEC** Held. Freeze acquisition architecture and preferred route only after Q-CYCLE compares complete roles with the same partners.  *From VALUE, Q-CYCLE.*

**AUTODEC** Held. Enable a specific multi-action AUTO only after Q-AUTO testing beats the simpler substitute on retained value.  *From AUTOCHOICE, Q-AUTO.*

**FULLDEC** Held. Release the all-row, multi-action, shared-station package only if combined trials justify giving up the simpler configurations.  *From FITDEC, JOINTDEC, CYCLEDEC, AUTODEC.*


## Match ledger

**START** Each side gets half of 54 cones and 44 cubes. Optional one fully supported preload per robot. Choose four pieces staged one each covering or surrounding each own mark center from above, outer cubes and inner cones by default. Balance in substations (20–27 cones, 15–22 cubes). Bumpers fully in Community plus H309. If placement order matters, alert Head Referee at setup for alternating placement, red first by station number in qualifications, lower seed first in playoffs.  *p. 43 §6.1, Fig 6-1, p. 44 §6.1.2*

**CLOCK** AUTO 15 s with no drive team input, 3 s scoring delay, Teleop 135 s including final 30 s Endgame. Field timer rules over audio. No code deployment connected to FMS.  *p. 44 §§6.2–6.3, p. 42 §5.10, Table 5-3*

**SETTLE** At each phase zero, grid scoring continues up to 3 s. Station assessed 3 s after each zero and Park 3 s after Teleop zero. Removing an AUTO score in Teleop removes its points until the node is rescored, restoring the original AUTO value.  *p. 45 §6.4 A–D and following text*

**COUNT** No direct or indirect alliance robot support. Bottom either piece fully within Grids and touching carpet, Barrier in only one hybrid node and/or pieces touching carpet and/or Barrier in only one hybrid node. Middle/top cone must enclose node tip in conical volume. Cube, any inflation, needs at least partial cube-node support or support from a cube at least partly supported by a cube node.  *p. 45 Table 6-1, p. 46 §6.4.1*

**ROW** Per bottom/middle/top scored piece AUTO 3/4/6 points, Teleop 2/3/5. Three horizontally adjacent scored nodes earn 5 points per Link, optimized without piece reuse.  *p. 45 §6.4.1, p. 46 Fig 6-2, p. 47 Table 6-2*

**EXTRA** One counted piece per node until all populated. Once complete, 3 points per node with multiple scored pieces. Extra pieces earn no row or Link points and each can supercharge only one node.  *p. 46 §6.4.1, Fig 6-3, p. 47 Table 6-2*

**BASE** All bumpers completely leave Community at any AUTO instant for 3 mobility points per robot. Park scores 2 at Teleop finish if bumpers entirely in Community and robot not Docked.  *p. 47 Table 6-2*

**DOCK** Dock requires contact only with own station and/or items fully supported by it directly or transitively. Engage requires Level and every friendly robot touching station Docked. Dock only vs Dock plus Engage earns 8 vs 12 points AUTO (one robot max) and 6 vs 10 each at end.  *p. 47 §6.4.2, Table 6-2*

**RP** Qualification win 2 RP or tie 1. Activation adds 1 RP at ≥26 station points across AUTO and Endgame. Sustainability adds 1 RP at ≥6 Links, reduced to ≥5 for both if each side scores ≥3 pieces on its own Co-op Grid. Max 4 RP. No playoff RP.  *p. 47 Table 6-2, p. 48 Table 6-2 continued*

**COST** Foul gives opponent 5 match points, Tech Foul 12. Second yellow in phase means red and disqualification (zero team points and RP in qualification, zero alliance points in playoff). Disabled means outputs off for rest of match.  *p. 48 Table 6-3*

**SCOPE** Specific rule text controls over headlines and blue boxes, imperial units control over approximations. Arena figures and dimensions are nominal. Use this English PDF snapshot only.  *p. 11 §1 manual conventions, p. 12 §1.8, p. 17 §5 preamble*

**RANK** Two assigned partners per qualification. Ranking Score = earned RP / scheduled matches excluding surrogate appearances, truncated to two decimals. Surrogate gets zero RP with match excluded. DQ and no-show get zero without that exclusion. Break ties by average alliance match points excluding fouls, then average station, average AUTO, FMS random.  *p. 120 §11.6.2, p. 121 §11.6.3 Table 11-2*

**BRACKET** Standard playoff double elimination bracket ties go by points from opponent Tech Fouls, then station, AUTO, replay. Standard Finals first to two wins, tied scores stand as ties through first three games, then up to three overtime games use those breakers. Einstein Finals tied scores replay, lineup change allowed.  *p. 121 §11.7, p. 124 Table 11-4, p. 125 §11.7.2.2, p. 136 §11.9.4*

**ROSTER** Standard playoff lineup three. One backup coupon for mechanical/software trouble after first playoff match, normally unavailable for replay except qualifying Arena fault. Backup must play next. Coupon and submitted lineup due 2 min before expected start. Under 24 teams anticipate short turns. Multi-day ≤24 use fewer alliances with byes. District Championship Playoffs restrict new backups to highest in own division pool if unused. FIRST Championship has four-team playoff alliances, any three play, no backups.  *p. 125 §11.7.3 T703–704, p. 126 T705–706, §11.7.4, p. 127 T709, §11.7.6, p. 128 §11.7.6, p. 135 §§11.8.3.1, 11.9.2*

**DISCIPLINE** Momentary <~3 s, continuous >~10 s, repeated >once per match are guidance. H201 guidance lists pins over 15 s and exploiting the 3 s post-match scoring window to avoid violations as yellow or red card offenses. Never use assessment time to circumvent a rule. Yellow or red carries a yellow forward subject to phase clearing. Surrogate-match cards apply to previous match. Playoff cards apply alliance-wide, first red loses if both red.  *p. 49 §6.5, p. 66 H201, p. 67 H201 examples d–e, p. 117 §11.2.2, p. 118 Table 11-1, §11.2.4*


## Field and interfaces

**MAP** Carpet ~26 ft 3½ in × 54 ft 3¼ in. Single stations along guardrail and Doubles beside opposing walls. Each Community bounded in part by scoring-table rail, Barrier and tape, adjacent to opponent Loading Zone. Center line bisects length. Gate opening 38 in, rail 20 in high.  *p. 17 §5.1 Fig 5-1, p. 18 Figs 5-2–3, p. 19 §5.1 Fig 5-4, p. 20 Fig 5-6, p. 21 §5.2*

**ZONES** Both volumes infinitely tall including tape, generally 2 in tape width. Community 216 in wide, depth 132⅜–193¼ in. Loading Zone 99 in wide, depth 132¼–264¼ in. Barrier plastic defines separation where present. Barrier assembly 88 in long, base 16 in wide × ¼ in tall, plastic 12¼ in high × ½ in thick.  *p. 20 §5.2 Fig 5-6, p. 21 §5.2, p. 22 §5.3 Fig 5-8*

**CABLE** From scoring-table rail toward each station, 66 in cable run, floor segments 7 in wide and ~⅞ in tall installed with ~45° approaches. Exit intrusion 1¾ in.  *p. 19 §5.1, p. 20 Fig 5-5*

**MARK** Four marks per end across Community width centered as a group, 48 in pitch, 224 in from far edge of Grid tape. Black crosses 4 × 4 in.  *p. 21 §5.2 Fig 5-7*

**PIVOT** Station centered laterally, center 98⅝ in from far edge of Grid tape, footprint 97¼ × 76⅛ in. Deck 96 × 48 in, ±15° travel, 9⅛ in level height, high edge 16 in at full tilt. Sliding long-edge ramps 15⅛ in, ~34¼° when level, ~11° and ~71½° at limits. Guards on short sides.  *p. 22 Fig 5-9, p. 23 §5.4 Fig 5-10*

**LEVEL** Level within ~2½° of carpet parallel. Alliance color lights on station signal Level in match.  *p. 23 §5.4, p. 24 Table 5-1 Fig 5-11*

**GRID** Tape defines front plane, outer Grids flank center Co-op. Three rows of nine across Grids. Bottom nine hybrid, upper two rows each repeat cone–cube–cone three times. Hybrid depth 16 in, widths 18½ in or 25¾ in at restricted outer ends. Dividers 5 in tall.  *p. 25 Figs 5-12–13, p. 26 §5.5 Fig 5-14, p. 27 Fig 5-15*

**TARGET** Middle/top cone centers 22¾/39¾ in behind front plane, tips 34/46 in up, 1.66 in OD pipe, separating fin. Cube shelf fronts 14¼/31⅝ in back, wall tops 23½/35½ in up. Shelf 18¼ × 17 in with 3 in walls and angled upper rear wall on top node.  *p. 26 §5.5, p. 27 Figs 5-15–16*

**SINGLE** Single chute field opening 22¾ in wide × 18 in high at 27⅛ in above ground, retaining flap. Wall setback behind rail 3⅛ in traditional or 4¼ in AndyMark.  *p. 28 §5.6 Fig 5-17, p. 29 Fig 5-18*

**DOUBLE** Double extends 14 in into field, 96 in wide. Two human-operated sliding shelves 14 × 13 in at 37⅜ in, central portal between window and bent guard. Portal edge to Grid 34¼ ±1 in and to rail 34⅞ in traditional or 34 in AndyMark.  *p. 30 §5.6.2 Fig 5-19, p. 31 Figs 5-20–21*

**OBJECT** Rubber cone 12 13/16 in high, square base 8⅜ ±⅛ in, 1 lb 7 oz. Rounded PVC fabric cube 9½ ±¼ in face-to-face, potentially uneven, patched, 2.5 oz. Exited pieces returned near exit when safe. Damaged pieces wait for reset, starting damaged alone no Arena fault.  *p. 36 §5.8.1 Fig 5-26, p. 37 §5.8.2 Fig 5-27, p. 51 §6.7*

**SENSE** 16h5 tags 1–8, 8 in square with 6 in black core region, bottom at 14¼ in on middle cube fronts or 23⅜ in on Doubles. Tags wear. Cone poles have 4 in reflective bands likely hidden when filled.  *p. 38 Fig 5-29, p. 39 §5.9.1 Fig 5-30, p. 40 §5.9.2 Fig 5-31, p. 41 Figs 5-32–33*

**DISPLAY** Official timer at station 2. Layered lights show Link progress, Co-op magenta at center station, Sustainability by center white with alliance color, completion by center yellow, and AUTO Dock or Engage by four outer yellow lamps without distinguishing those two.  *p. 34 §5.7.1, p. 35 Table 5-2*

**SURVEY** At least 30 min before qualification for field survey and calibration. T401 permits enabled robots in that interval but prohibits driving, extending beyond perimeter or interacting with field elements including pieces. Outcome-changing Arena fault replay subject to Head Referee judgment and affected team's request.  *p. 119 §§11.3–11.4 T301, T401*

## Actions, state transitions and penalties

**READY** H309 tightens START. Entire inspected robot in Community at starting size, sole team item left, no station contact, fully supported by carpet, gaffers tape and/or cable protector and fully and solely supporting ≤1 piece. Practice exceptions apply. Slow correction risks disable and reinspection. No delay for alignment. On-field tethering requires special circumstances and explicit FTA or referee permission.  *p. 71 H309, p. 67 H301, p. 68 H301–302*

**CREW** Up to five per team, ≤1 nonstudent. Up to three student drivers/human players combined, one coach and one technician. Start drivers, coach and remaining human players behind Alliance Area line with ≥1 human player behind Substation Area line and technician designated separately. No prearranging supply. Restricted-area technician cannot coach during match. Keep strategy aids within H303, no wireless coordination.  *p. 49 §6.6, p. 50 Table 6-5, p. 65 H108, p. 69 H303, p. 71 H310–311*

**INPUT** Before start disconnect held/worn driver and human controls. AUTO no touching ahead of line except safety/permission (Foul), no direct/indirect console or robot input except personal or console safety or E-stop (Foul + yellow). Only own drivers or human players may operate (else disabled). Remain in starting area subject to H502 exceptions.  *p. 72 H401–403, H501–502*

**FEED** Teleop only, human player through portal only, Foul per piece otherwise. No coach touching barring safety. Single human reach momentary only (Foul). No body entry while robot in same portal and no touching robot-contacted piece (warning then yellow). No modifying pieces except temporary deformation.  *p. 73 H503–506, p. 66 H110*

**BORDER** Dangerous robots barred or disabled. Robot or controlled object touching outside field disables except momentary portal contact. Bumper zone violation Foul, repeated or longer than momentary disables. Detached segment, exposed corner through failure or indeterminate number/color disables. Intentional part shedding earns red.  *p. 52 G101–105, p. 17 §5.1*

**LIMIT** In play max height 78 in as on flat floor. Extension beyond perimeter max 48 in. For G107, momentary AND inconsequential overage excepted. Height Foul. Overreach Foul, Tech if scores piece, red if blocks all access to field element.  *p. 52 G106, p. 53 G107 Fig 7-1, p. 54 Fig 7-2*

**STOW** Any bumper intersecting opponent Loading Zone or Community bars extension (Foul, Tech on repetition). Else limit to projection of one perimeter side at a time, arcs have infinite sides. G109 exceptions for robot fully inside own Community or Loading Zone and momentary adjacent-side transfer. Both rules exempt momentary inconsequential deviations. G109 Foul, Tech if scores, red for blocking all access to element.  *p. 54 G108–109, p. 55 Fig 7-3*

**FAIR** No strategies aimed at forcing violations (Foul, Tech on repetition, target excused) distinct from normal impediment. No throwing or ranking manipulation. Reciprocal intentional violations for RP cost yellow and both bonuses.  *p. 56 G201, p. 64 H105, p. 65 H106–107, p. 66 H111*

**PIN** No blocking movement via direct/transitive contact >5 s. Count persists until separation ≥6 ft, either moves 6 ft from origin or defender becomes pinned. Wait ≥3 s before attempting to pin the same target again. If the pinning robot gets pinned, the original count terminates. Otherwise a premature re-pin resumes the original count. Desired direction of travel is irrelevant. Foul plus Tech each 5 s uncorrected. Coordinated closure of major play by ≥2 robots costs Tech plus Tech each 5 s uncorrected. Solo blocking or independent marking alone does not trigger G203.  *p. 56 G202–203, p. 57 G203 examples*

**HIT** Only strongest of G204–206 per interaction. Initiating inside opponent frame projection with exterior nonbumper component costs Foul except bumper opening or space above. Deliberate damage/impairment or initiating damaging contact inside projection including via controlled piece costs Tech + yellow (red if unable to drive), subject to G205-B opening and unintentional tipped-opponent exceptions. Deliberate attachment/tip/entanglement Tech + yellow, red instead of yellow if continuous or unable to drive.  *p. 57 G204–205, p. 58 G205–206*

**RIGHT** Any robot part in opponent Loading Zone or Community makes opponent contact a Foul per instance regardless of initiator. Fully riding partner costs Tech per instance unless supporting partner bumpers intersect its Community.  *p. 58 G207, p. 59 Fig 7-4 G208*

**SHIELD** Endgame no direct or piece-mediated contact either initiator with opponent touching own station or supported by partner touching it. G209 excludes station-contacting robot partly in its opponent's Loading Zone. Violation deems contacted opponent, station contacts then and supported partners Docked and all final Docked robots Engaged for affected alliance.  *p. 59 G209*

**STATION** No causing or preventing opponent station movement directly or via piece unless momentary minimal movement or specified forced contact. Foul per instance, in Endgame station contacts then and supported partners deemed Docked, final Docked deemed Engaged. Scoring interference G305 alliance red. Inserting robot into station assembly to inhibit function G306 red.  *p. 60 G304, p. 61 G304–306 Fig 7-5*

**HALF** Until Teleop no robot intersection with opposite side volume bounded by center line, rails, opponent wall and own Double. Foul, Tech for opposing robot contact, opposing station contact awards opponent AUTO Dock + Engage. Moving opponent staged pieces from starts costs Tech each.  *p. 60 G302–303*

**CARE** No gripping, attaching to or deforming field structures, no entanglement, suspension or damage including piece damage beyond ordinary wear. During play Tech, repeated or prolonged beyond momentary adds yellow and likely further robot damage to elements risks disable. Intentional piece ejection from field Foul each. Deliberate piece use to modify field challenge Tech each.  *p. 60 G301, p. 61 G401–402*

**ONE** Completely outside own Loading Zone or Community, control ≤1 piece even indirectly. Full support or intentional directed movement qualifies, incidental displacement for access excluded. Foul per extra plus yellow if egregious.  *p. 61 G403, p. 62 G403*

**THROW** Forceful launch including kick across floor requires some robot part in own Community or Tech per piece with escalation. Typical short intake reversal or herding displacement distinguished. Moving a scored opponent piece off its node costs Foul and gives them Sustainability RP in qualification. Complete-grid removal risks further sanction.  *p. 62 G404–405, p. 67 H201 example f, p. 48 Table 6-2*


## Build and inspection gates

**SIZE** Fixed structural frame perimeter in bumper zone, excluding bumpers and minor protrusions ≤¼ in, ≤120 in, start height ≤54 in. No start overhang except bumpers and minor protrusions. Demonstrate maximum 48 in beyond frame in every configuration, including corner envelope.  *p. 76 R101, p. 77 R102, R104 Fig 9-1, p. 78 R105 Fig 9-2*

**MASS** Match configuration ≤125 lb including mechanisms used together, excluding bumpers, battery with its half quick connector and specified hardware (≤12 in cable per leg), event location tags. Each bumper set ≤15 lb including fasteners and attachment structures. For multipart mounts assign permanently robot-mounted elements to the robot under R103 and bumper-side elements to the bumper set.  *p. 77 R103, p. 86 R407*

**ARMOR** Each outside corner ≥6 in protection along both sides reaching within ¼ in, full protection on sides <12 in and arcs. Bumpers fixed, readily removable, within floor–7½ in as on flat floor, both alliance colors available, white numerals ≥4 in tall and ≥½ in stroke, visible all around.  *p. 83 R401, p. 84 Fig 9-3, p. 85 R402–405 Fig 9-4, p. 86 R406*

**PADDING** Nominal ¾ in by 5 ±½ in specified wood, hard projection ≤1 in, stacked pair uniform nominal 2½ in noodles in smooth rugged cloth with corners filled and bumper mounted rigidly. Back ≥½ in at wood ends with ≤¼ in gap. Additional gaps ≤¼ in deep or ≤8 in wide.  *p. 86 R408, p. 87 R408 C, p. 88 R408, p. 89 R409–410 Figs 9-7–8, p. 90 R410 Fig 9-9*

**SAFETY** Non-damaging traction and piece contact, no unsafe edges, hazards, interference or lubricant contamination. Must remove pieces and robot from field elements disabled and unpowered.  *p. 78 R201–203, p. 79 R203–206*

**BUILD** Non-KOP individual item or software FMV ≤USD 600 subject to R301 valuation (ADIS16448 allowance). No pre-Kickoff fabricated items outside R302 A–E exceptions, pre-Kickoff design/software sources must already have been public before Kickoff. Event work restricted to open pit hours except specified R302 items, software development and charging.  *p. 79 R301, p. 80 R301 valuation, p. 81 R301–302, p. 82 R303, p. 83 R304*

**POWER** Select only permitted motors and alterations, regulators and allocations (R501–505), including PWM COTS servos retail <USD 75. Motor controller branches allow one controller per breaker up to 40 A, with a 12 AWG minimum for 31–40 A branch wiring subject to R622 exceptions. One secure 12 V SLA main battery 17–18.2 Ah at 20 h rate with R602 computing exceptions. Accessible single 120 A breaker. Reserve protected branches and specified wire sizes, isolate frame and keep distribution inspectable.  *p. 90 Table 9-1, p. 91 Table 9-1, p. 92 R502–503, p. 93 R504, p. 94 Table 9-2 R505, p. 95 R601–602, p. 96 R606–609, p. 97 R610–613, p. 101 Tables 9-3–4, p. 102 Table 9-4*

**SIGNAL** One roboRIO or 2.0 image ≥2023_v3.1 controlling, one keyed OM5P-AN/AC, Table 9-5 ports and ≤4 Mbit/s console traffic. Use field network, visible radio diagnostics and 1–2 signal lights. Preserve legal actuator command paths and CAN. NI Driver Station ≥23.1, direct field Ethernet under R903, visible diagnostics, no extra wireless. Console ≤60 in long ×14 in deep (R904-B depth exception only for items held or worn by drivers during the match, even though R902 also covers human player equipment), ≤78 in above floor.  *p. 103 R701–704, p. 104 R705–709, p. 106 R712–714, p. 107 R715–718, p. 110 R901, p. 111 R901–905*

**AIR** Optional pneumatics need approved components and robot compressor air, ≤120 psi stored and ≤60 psi working via single primary regulator, visible gauges, relief set 125 psi, pressure switch or permitted analog sensor per R812 and accessible vent per R813.  *p. 107 R801–803, p. 108 R804–805, p. 109 R805–808, p. 110 R809–814*

**PASS** Team builds robot and major mechanisms. Lead Robot Inspector rules on legality. Practice before inspection subject to safety. Initial full pass before qualification/playoff participation, otherwise team DQ before start or alliance red if discovered after start. Inspected bypass can retain eligibility.  *p. 112 §10 I101, p. 113 I102*

**CHANGE** Present console and all planned configurations, mechanisms and decorations. Combined limit 150 lb excluding console and R103 exceptions, match still 125 lb. Include permanent robot-side mount hardware in both robot weighings and leave bumper-side hardware with the excluded bumpers. Reinspect changes unless I104 exceptions without significant size, weight, legality or safety change (fasteners, labels, code, identical replacements, inspected subsets). No cycling to evade weight. Retroactive DQ possible.  *p. 113 I103–104, p. 114 I104–105, p. 77 R103, p. 86 R407*

**SAFEIN** Bring student. Power off, depressurize and minimize stored energy for inspection except required checks. Inspector may permit energy for volume validation if required with safety interlocks.  *p. 114 I106, p. 115 I106–107*

**CALL** One student from drive team for ruling or score questions after reset signal at question box. Head Referee final, no video review. Practice matches may be absent at District events.  *p. 67 H202, p. 116 §§11–11.2.1*

**SOURCE** COTS generally means standard unmodified item available to all from qualifying vendor, software exception and discontinued-equivalent allowance. Fabrication includes changes toward final form. Retain specifications for non-kit legality checks.  *p. 74 §9 definitions, p. 75 §9 vendor, p. 76 §9 fabricated items*


**ATTEND** Once inspected, participate in assigned qualifications and playoffs with at least one drive team member in the Alliance Area at start even if the robot cannot play. Absence after passing earns red. Use designated station, proper identification and buttons.  *p. 70 H305–307 Fig 8-1, p. 112 §10, p. 121 §11.6.3*

**EVENTS** This snapshot gives one set of qualification bonus thresholds. The Co-op adjustment depends on both boards, not the event. Championship format and small-event scheduling exceptions do not provide alternate targets.  *From RP, RANK, ROSTER.*
