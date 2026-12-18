# Independent review of CHARGED UP

Corrections required before release. The scoring arithmetic checks out. Clarify the shelf-only role, pin reset and escalation, and hardware exceptions. Retain four measurement holds and re-pin the corrected analysis for a fresh review.

Separate Codex reviewer frc_independent_reviewer for the charged-up-2026-12-17 rehearsal. Only the pinned English manual supplied game evidence.

## Checks

### Coverage

Compared 33 inventory entries with the contents and section boundaries. All 142 PDF pages are covered. The exclusions leave match thresholds and tournament exceptions in scope. The nine routes have separate physical, task and capability SWOTs. SHUTTLE, ANCHOR and the three concepts synthesize them. SCORE, DEFEND and AUTO have distinct SWOTs.

### Citations

Checked the three input hashes, printed footers and cited rule text, including §§5–8, build and inspection limits in §§9–10 and tournament exceptions in §11. Inspected field and reach diagrams, station, loading and scoring illustrations, and Tables 6-1 through 6-3. Printed numbers match cited physical pages. Front matter uses Roman numerals on PDF pp. 2–5 and has no game citations. This is a design review, not a component-by-component inspection.

### Arithmetic

Exhaustively tested all 512 nine-node rows against independent disjoint triple enumeration. Six and five Links require at least 18 and 15 occupied nodes, with 6 and 4 upper cones respectively. Recomputed 21, 26.25, 14 and 17.5 robot-seconds per success, 7 vs 5 for a fresh Link closer, AUTO break-evens of 25% and 75%, and defense cost limits of 0.4 Fouls or 1/6 Tech Foul. Enumerated 0, 8 and 12 AUTO station points against all ordinary final states. Third-robot thresholds are 1/3, 1/2 and 5/9. The single-robot threshold is 70% with five points forgone. These are conditional models.

### Strategic claims

Checked §6.4 delayed assessment, AUTO replacement credit, complete-grid exclusivity, G209/G304 awards, G405 and H111 against the advice. The protected drive and low release are reasonable first tests. G202 guidance needs a narrower reset statement. No team timing, partner fit or realized value follows from this manual.

### Relationships

Checked 141 unique claims and their references for cycles, missing IDs and hold propagation. The four open questions reach four individual release decisions and FULLDEC. Compared whole sequences for travel, feed, station contention and shared credit. Verified 59.375 in nominal flank, 60.5625 in central clearance, 51.62 in turn diameter and 13.5 in three-abreast excess under PACK. MID needs a compatible ANCHOR branch.

## Required corrections

**MID · ANCHOR**  MID specifies shelf-only intake but depends on ANCHOR, whose center robot goes to a floor mark or the chute after release. Neither guarantees an accessible piece for this machine. The Single outlet and Double sliding shelves differ (§§5.6.1–2, pp. 29–31). Add an explicit center-to-SHELF branch after AUTO, coordinate the queue with SHUTTLE, and reserve mark, floor or catch options for suitably equipped robots. Connect this branch to the shelf task and H506 checks.

**PIN · DISCIPLINE**  G202 (p. 56) requires a three-second wait, but its guidance terminates the original count when the pinning robot gets pinned. The blanket early-repin resumption statement misses that exception. Separate these cases, retain RELEASE’s conservative wait, and cite H201 guidance (p. 67, d–e) flagging pins over 15 seconds and exploitation of the post-match scoring window for cards.

**SIGNAL**  R904-B (p. 111) excludes only items held or worn by DRIVERS during the MATCH from the 14 in console depth. R902 also covers HUMAN PLAYER equipment. Narrow the exemption to the stated role and time before using the dimension in a console check.

**MASS**  R407 (p. 86) distinguishes multi-part mounts. The general phrase “including its attachments” can move robot-side hardware into the wrong allowance. Specify that permanently robot-mounted pieces count with the robot under R103 (p. 77), and bumper-side parts count with the 15 lb set. Apply that allocation to the I103 union as well.

## Verified calculations

**LINKMATH · MINIMUM · GAP · BUDGET · BANK · THIRD · LAST · OPENING · AUTOCHOICE · DENY**  The stated conditional calculations agree with the scoring and penalty tables (pp. 45–49). No second AUTO station slot, mixed ordinary Engage credit, reusable Link piece or duplicated endgame Park credit was assumed.

## Holds

**Q-FIT · FITDEC**  Figures 5-15–16 and 9-2 (pp. 27, 78) support 48 − 39.75 = 8.25 in nominal setback plus hardware, not actual clearance. Test the loaded mechanism through release and withdrawal around occupied targets and both outer edges.

**Q-JOINT · JOINTDEC**  The tilt limits and scoring rules (pp. 23–24, 45, 47) cannot establish partner fit or settling. Test joint approaches, failed third arrivals and support through assessment on representative hardware.

**Q-CYCLE · CYCLEDEC**  Sections 5.6 and 6.4 (pp. 28–31, 44–48) define the feeds and scoring. They give no cycle or failure distributions. Compare paired complete trials, including queue delays, damaged pieces, misses, displaced partner work and fouls.

**Q-AUTO · AUTODEC**  Timing, setup and half-field rules (pp. 44–45, 60, 71) leave braking and drift unknown. Test mirrored starts, failures and transitions with partners in legal practice. T401 (p. 119) bars dynamic testing at survey.

**FULLDEC**  All four release dependencies remain open. Require their tests and a combined run against the simpler concepts before committing to the integrated package.

## Reviewed SHA-256 hashes

- `manual.pdf`  `b97e41fc77db8f67bd7f3c77c6f859825f58df92b08699a4bd6d192a1997fcc8`
- `analysis.md`  `59c6a8d94c4373dda1f8a5ad40484a8226f391c3acd5af2bdf39d9a1858075f4`
- `evidence.json`  `740459068d692ad7cf8f02a7edbd74e521556d9c877525bb865e598b44fa1006`
