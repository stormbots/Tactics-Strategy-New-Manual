# CHARGED UP rehearsal · December 17, 2026

**Reviewed with holds.** The reviewed checkpoint reached GitHub in **19 min 46 s**. The fresh-clone recovery passed at **20 min 05 s**, inside the 60-minute target. All four prototype questions remain open. Manual voting is available. Numeric approval is pending.

> **December 18 follow-up** · The timing and dashboard results below describe the original 00.015 rehearsal. [Version 00.016](dashboard-checks.md) restores editing and provisional comparisons. The core review and numeric approval state are unchanged.

## Source and timing

Run `charged-up-2026-12-17` started at 19:16:41 America/Los_Angeles (PST, UTC−08:00). The archived [2023 manual](https://github.com/stormbots/Tactics-Strategy-New-Manual/blob/34a25086dc449499b9416cfb2526b3f4da671e6c/resources/frc/2023/2023FRCGameManual.pdf) was the only game source for the analysis and both clean reviews. The fresh clone and remote main matched `34a25086dc449499b9416cfb2526b3f4da671e6c`. Dry-run and actual branch creation succeeded during intake.

- Path `resources/frc/2023/2023FRCGameManual.pdf` · 142 physical pages · 10,540,037 bytes
- SHA-256 `b97e41fc77db8f67bd7f3c77c6f859825f58df92b08699a4bd6d192a1997fcc8`
- English CHARGED UP archive created and modified April 11, 2023 at 11:18:39 PDT. The printed versions vary by section. [Manifest](manifest.json) records the version ranges. No manual-wide revision found.

Times are elapsed wall clock between recorded milestones on the intake date. The reporting clock excludes environment startup. Template inspection, sample ballot tests and preparation of the recovery script overlapped the core work. No team valuation was applied to the core.

| Stage | Local start–finish | Elapsed |
|---|---|---|
| Clone, branch check and PDF pin | 19:16:41–19:17:32 | 0:51 |
| Manual-only analysis through first pin | 19:17:32–19:28:56 | 11:24 |
| Independent review through first JSON record | 19:28:56–19:32:01 | 3:05 |
| Confirm findings, correct and re-pin | 19:32:01–19:32:33 | 0:32 |
| Clean recheck through gate confirmation | 19:32:33–19:36:25 | 3:52 |
| Checkpoint push | 19:36:25–19:36:27 | 0:02 |
| Fresh GitHub clone, restore and comparison | 19:36:27–19:36:46 | 0:19 |
| Concept decisions, catalog, numeric packet and first HTML build | 19:36:46–19:41:47 | 5:01 |
| Browser tests, visual inspection, refinement and final rerun | 19:41:47–19:42:49 | 1:02 |

## Review and recovery

[Evidence](evidence.json) covers every page in 33 inventory entries and 141 claims. [First review](history/review-p982b_9q/review.md) required corrections. The original hashes and matching inputs remain in that directory. Corrections applied in both the analysis and evidence include the following.

- MID and ANCHOR now coordinate a Double shelf branch for the shelf-only robot, with H506 hand clearance. The floor branch requires appropriate hardware.
- PIN and DISCIPLINE distinguish G202 count termination when the pinning robot is pinned from an early re-pin, and include H201 escalation guidance.
- SIGNAL restricts the R904-B depth exemption to items drivers hold or wear during the match.
- MASS and CHANGE assign multipart R407 mounts by attachment side in both the match and inspection configurations.

A separate clean reviewer checked the [new target](review-target.json), including all 512 row patterns, station outcomes, time budgets, nominal geometry, match roles and dependencies. [Final review](review.md) found no outstanding correction. [Gate](status.json) returned `reviewed_with_holds`.

[Checkpoint 161ae62](https://github.com/stormbots/Tactics-Strategy-New-Manual/commit/161ae628f79255192ef4eb09d5a5dd08bc0a7544) was pushed before design work. A fresh remote checkout matched the entire folder recursively. [Restore](README.md) extracted the original blob by immutable Git reference, checked its digest, and the recovered PDF compared byte-for-byte with the pinned working copy. The full status output matched, including the nine held IDs and empty correction list.

| Open question | Blocked decision | Affected alternatives |
|---|---|---|
| Q-FIT · reach and withdrawal under load | FITDEC | L7 |
| Q-JOINT · partner contact and settling | JOINTDEC | L6 |
| Q-CYCLE · comparative full-cycle performance | CYCLEDEC | E7, L9 |
| Q-AUTO · mirrored starts, braking and drift | AUTODEC | E6, L8, K2 |

FULLDEC remains blocked by all four. The selected configurations are prototypes. No route winner, moving autonomous program, shared formation or all-row release has been approved.

## Design and voting

The [design draft](robot-design-draft.md) assumes a reusable 2811 drive and a functioning 9567 kit. The repository supplies roles but no verified 2023 hardware or labor profiles. No matched historical measurements were provided. Start with low handling, then test the middle/shelf cassette for 2811. For 9567 prioritize a removable guide, then a straight mobility routine conditional on measured fit and braking. The guide recheck is maintenance.

[Jeff’s packet](numeric-review.md) uses the repository worksheet’s effort and impact formulas. All values are illustrative, with unknown secondary impacts left null. The [catalog](features.json) freezes pending or held proposals with no approval reference. The [standalone dashboard](dashboard/index.html) omits the numeric input arrays, ranking engine and vote allocator. Voting is manual even after an import. Pending proposal scenarios remain readable in the guide.

- **Catalog check passed.** The saved [validator](check.py) checked hashes, IDs, page references and evidence links, dependency closure, cycles, reciprocal conflicts, selected configurations, hold propagation, worksheet arithmetic and parity of the draft, JSON and embedded catalog. Nineteen records cover four team and phase configurations.
- **Offline browser checks passed.** [Playwright test](ballot_test.py) ran in Chromium 156.0.8078.79 with networking disabled. The managed browser blocked direct file navigation. The test instead loaded the exact HTML content into blank offline pages with zero HTTP requests and no script errors. Direct local-file opening on a student machine remains unverified.
- **Voting checks passed.** Blank budget lock, budget and cap reductions, manual allocation, separate tallies, personal clear, next-round archive and reset, team isolation, phase switches, mentor attribution, JSON round trip, rejection of excessive votes and altered prerequisites, and suggestion lockout. Tested defer and restore, missing prerequisites, both conflicting pairs and held selections.
- **Presentation checks passed.** Dialog and print text agreed. Markdown included every seeded ID and manual citation. Tested focus return, light/dark switching and page widths of 320, 680, 900, 1100 and 1440 px. Visually inspected desktop and narrow views. No full accessibility certification or student trial.

## Publication

The reviewed checkpoint is on `practice/charged-up-2026-12-17`. All changes are confined to this dated rehearsal folder. Production HTML and GitHub Pages remain unchanged.

The complete handoff reached the branch at 19:43:40 PST, 51 s after final testing. [PR #1](https://github.com/stormbots/Tactics-Strategy-New-Manual/pull/1) opened against main at 19:43:55. GitHub reported a clean merge state with no checks or requested reviewers. At 19:44:08 a second checkout matched all 21 published files and passed the catalog and evidence checks, 28 s after the push and **27 min 27 s from intake**. These times end at remote verification before the final report commit. The linked PR records the subsequent merge state and time. No publication blocker.
