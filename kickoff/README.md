# Run the kickoff agent package

Open this repository in Codex Desktop using the prepared Cloud environment. The package includes an operator skill, two Codex agent roles, prompts you can use directly, and a checkpoint tool. Required command-line tools are Python 3.11 or later, Git, and Poppler's `pdfinfo` and `pdftotext`. Use a PDF viewer or `pdftoppm` when the analysis needs a drawing or a table that the text extraction missed.

## Start a rehearsal

In a new repository thread, enter:

```text
$frc-kickoff Rehearsal for season 2026, run rebuilt-rehearsal-1.
Use resources/frc/2026/2026GameManual.pdf, TU22.
Run the manual-only analysis and independent review. Stop at the reviewed analysis checkpoint.
```

If the skill is unavailable, start with: “Read and follow `.agents/skills/frc-kickoff/SKILL.md` in this repository,” then give the same instructions. The workflow uses only the selected manual for game facts. Use a different season, manual path, and run ID for the other rehearsal.

## Start on kickoff day

1. Unlock the official manual using FIRST’s broadcast password and attach the unlocked, unencrypted PDF to the Codex thread. Verify the year and revision on the cover or page footer. If none is printed, identify the release explicitly.
2. Enter the prompt below. Replace the year, run ID, and revision as needed. The archive instruction authorizes a GitHub push limited to the manual and index. Omit it to prepare a local archive for the publisher.
3. Keep the run open until the coordinator reports saved analysis paths and the independent review status. Hand off the verified written material if the dashboard or mentor approval takes longer.

```text
$frc-kickoff Live kickoff for season 2027, run kickoff-release-1.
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
