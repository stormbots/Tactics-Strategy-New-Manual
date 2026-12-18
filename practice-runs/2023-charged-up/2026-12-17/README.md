# CHARGED UP rehearsal · December 17, 2026

[Analysis](analysis.md) · [Claim register](evidence.json) · [Independent review](review.md) · [Gate and holds](status.json)

## Restore the checkpoint

Use a fresh directory with Git and Python 3.11 or later. Clone with history so the [archived PDF](https://github.com/stormbots/Tactics-Strategy-New-Manual/blob/34a25086dc449499b9416cfb2526b3f4da671e6c/resources/frc/2023/2023FRCGameManual.pdf) remains addressable. After merge you can also clone main. Run from the repository root after cloning.

```sh
git clone --branch practice/charged-up-2026-12-17 https://github.com/stormbots/Tactics-Strategy-New-Manual.git skyview-restore
cd skyview-restore
python3 practice-runs/2023-charged-up/2026-12-17/restore.py
python3 tools/kickoff.py status --season 2023 --run charged-up-2026-12-17
```

The script refuses to overwrite existing work. It recreates `.kickoff-runs/2023/charged-up-2026-12-17/`, reconstructs `manual.pdf` from the Git object identified in [manifest.json](manifest.json), checks SHA-256 and compares the full status against [status.json](status.json). The status tool checks all three pinned hashes against the final review. Keep open questions and their dependent claims out of commitments until resolved. To revise the core, preserve the original, run `review-target` again and request another clean review.

## Design session

[Run report](run-report.md) · [Design draft](robot-design-draft.md) · [Feature catalog](features.json) · [Jeff’s numeric review](numeric-review.md) · [Offline dashboard](dashboard/index.html)

Download the HTML file and open it locally. All controls and guide content work without a network. Only the optional manual link needs connectivity. Select the team, set a personal budget and cap, and vote across that team’s two phases. Use Edit for tallies, then Start next round to archive the results. Export each team’s JSON separately before closing the tab. Import replaces that team’s work. The HTML intentionally omits numeric scoring and automatic vote allocation pending Jeff’s signoff.

The [initial review](history/review-p982b_9q/review.md) and its exact input files remain in history. Use the top-level records for decisions. The checkpoint belongs to the practice run and leaves the production dashboard alone.

## Repeat the checks

From this directory run `python3 check.py` for review integrity, references, conflicts, calculations and agreement among the deliverables. Run `python3 ballot_test.py` with Python Playwright and Chromium to repeat the offline checks. The browser test reads the HTML directly into a network-disabled page. Neither check edits the saved run.
