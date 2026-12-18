# Run the kickoff agent package

GitHub is the source for the kickoff package and archived manuals. Codex executes the workflow in a working checkout it can create from GitHub. An empty workspace is a supported starting point. The package includes an operator skill, two agent roles, prompts you can use directly, and a checkpoint tool. Required tools are Python 3.11 or later, Git, and Poppler's `pdfinfo` and `pdftotext`. Use a PDF viewer or `pdftoppm` when the analysis needs a drawing or a table that text extraction missed.

## Start a rehearsal from GitHub

Paste the following into a new Codex thread. It works with a blank workspace. The runner records the checked-out Git commit and pins the exact manual bytes in the run manifest.

```text
Run a rehearsal of Skyview Robotics' FRC kickoff workflow for season 2022,
run ID rapid-react-rehearsal-1. Get the workflow and PDF from GitHub.
Do not assume an existing checkout or a registered $frc-kickoff skill.

Repository: https://github.com/stormbots/Tactics-Strategy-New-Manual.git
Ref: main
Workflow instructions:
https://github.com/stormbots/Tactics-Strategy-New-Manual/blob/main/.agents/skills/frc-kickoff/SKILL.md
Only game source:
https://github.com/stormbots/Tactics-Strategy-New-Manual/blob/main/resources/frc/2022/2022FRCGameManual.pdf

If the repository is missing or stale, clone main into a fresh writable
directory. A shallow sparse checkout can fetch .agents, .codex, kickoff,
tools, and resources/frc/2022. Verify that the workflow and manual are
present and record the Git commit. Run the workflow from that checkout.

Identify the manual as the archived RAPID REACT PDF with PDF metadata
dated 2022-04-12. No printed revision was found. Run the manual-only deep
analysis and independent Codex review. Record elapsed time by stage and
report review holds. If a fresh reviewer cannot be launched, save the
review checkpoint and give me the new-thread reviewer prompt.

Stop at the reviewed analysis checkpoint, or mark independent review
pending if it could not run. Save rehearsal outputs in the working
checkout. Do not push them to GitHub.
```

To rehearse another game, change the season, run ID, manual URL, sparse-checkout path, and manual revision or release identifier together. If a suitable current checkout is already open in Codex, `$frc-kickoff` can start the same workflow directly.

## Start on kickoff day

1. Unlock the official manual using FIRST’s broadcast password and attach the unlocked, unencrypted PDF to the Codex thread. Verify the year and revision on the cover or page footer. If none is printed, identify the release explicitly.
2. Enter the prompt below. Replace the year, run ID, and revision as needed. The archive instruction authorizes a GitHub push limited to the manual and index. Omit it to prepare a local archive for the publisher.
3. Keep the run open until the coordinator reports saved analysis paths and the independent review status. Hand off the verified written material if the dashboard or mentor approval takes longer.

```text
Live kickoff for season 2027, run kickoff-release-1.
Get main from https://github.com/stormbots/Tactics-Strategy-New-Manual.git.
Clone it into a writable directory if you do not already have a current
checkout. Read .agents/skills/frc-kickoff/SKILL.md from that checkout and
follow it even if the skill command is unavailable.
Use the attached unlocked official manual, revision [revision or release identifier].
Archive the PDF and update and publish only the manual index and PDF to GitHub.
Run the manual-only analysis and independent review. Stop at the reviewed analysis checkpoint.
```

Use your own Codex and GitHub access. Before kickoff, verify that the actual student operator can attach the PDF and that the designated publisher can write to the repository and deploy the approved dashboard. GitHub publication permission can be checked during rehearsal without mixing it into the manual-only analysis.

## Review in a new thread when requested

Some sessions may not expose custom agents or may not support a clean reviewer context. The coordinator will report the run folder when that happens. Open a **new thread in the same project checkout** with access to that folder. Supply this prompt with the real path:

```text
Act as the independent reviewer for .kickoff-runs/2027/kickoff-release-1.
Read and follow kickoff/prompts/review.md and kickoff/record-contract.md.
Review only the pinned manual and files named by the prompt. Save review.md and review.json.
```

If the new thread is on a different machine, transfer the run folder first. It is ignored by Git so draft checkpoints aren’t published by accident. Save a copy of the run folder somewhere the backup operator can access during rehearsal and kickoff. Return the review files to the original run folder if the reviewer used a copy. A review can be resumed from the same pinned inputs without inheriting the analyst conversation.

## Resume and hand off

In Codex, enter:

```text
$frc-kickoff Resume season 2027 run kickoff-release-1. Check the independent review and report any holds.
```

The coordinator applies supported corrections and re-pins the inputs if they change. The tool checks that the review belongs to the current PDF and analysis, and reports which open claims and dependents are held. The analysis deadline is 60 minutes. It is acceptable to hand off verified portions with named holds.

Once the reviewed checkpoint is complete, tell Codex to “Prepare the post-review handoff for this run using `kickoff/prompts/post-review.md`.” Supply the applicable team profiles and any close-match historical measurements approved for review. Jeff receives one numeric packet. Continue with the verified written briefs and strategy first, then generate and publish the dashboard from the reviewed feature catalog when the release tooling is ready.

## Check a season dashboard

Before distribution, follow the [functional contract](../dashboard/AGENTS.md) and record the baseline inventory and intentional differences in `dashboard-checks.md` inside the run. Install Python Playwright and Chromium in the test environment. From the repository root run the following command with the actual run path.

```sh
python3 tools/check-dashboard.py practice-runs/2023-charged-up/2026-12-17
```

The shared test opens each seeded editor and compares planning hours and all active goal inputs with the catalog. Each run supplies `check.py` and `ballot_test.py` for its own evidence, comparison, voting and approval cases. Start from the [CHARGED UP checks](../practice-runs/2023-charged-up/2026-12-17/dashboard-checks.md). A failing or skipped check blocks dashboard publication. Record the outcome in the run folder. The reviewed analysis checkpoint can ship independently.

## Terminal reference

These commands manage files and check records. Codex performs the analysis and review.

```bash
python3 tools/kickoff.py prepare --season 2026 --run rebuilt-rehearsal-1 \
  --manual resources/frc/2026/2026GameManual.pdf --revision TU22
python3 tools/kickoff.py status --season 2026 --run rebuilt-rehearsal-1
python3 tools/kickoff.py review-target --season 2026 --run rebuilt-rehearsal-1
python3 tools/kickoff.py status --season 2026 --run rebuilt-rehearsal-1
```

Run `review-target` only after `analysis.md` and `evidence.json` exist. For live runs, `archive --season YEAR --run RUN` copies the pinned PDF to the repository without replacing a different file. The operator skill handles the index and any explicitly requested GitHub publication. Use a revision-specific archive filename for a different PDF in the same season.

| Checkpoint status | Operator action |
| --- | --- |
| `intake` / `analysis_in_progress` | Continue the analyst pass. |
| `analysis_saved` | Pin the target and start independent review. |
| `review_target_ready` | Wait for the separate reviewer or launch the new-thread prompt. |
| `correction_required` | Apply supported corrections, pin the changed files, and request a new review. |
| `reviewed_with_holds` | Proceed with verified findings. Keep listed claims and dependents on hold. |
| `reviewed` | Prepare the post-review handoff. Numeric approval is a separate gate. |

The package covers the analyst and reviewer roles, checkpoints, and post-review instructions. The formal feature-catalog validator, scripted document and dashboard renderers, and timed student rehearsals are separate implementation work. See the [record contract](record-contract.md) and [reusable system design](../docs/kickoff-system-design.md).
