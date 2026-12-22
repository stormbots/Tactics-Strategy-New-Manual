# 2027 kickoff day — operator and student handoff plan

**Status:** proposed operating plan, December 22, 2026. Review and rehearse before January 9, 2027. This supplements the [2027 kickoff runbook](2027-kickoff-runbook.md) and [operator guide](../kickoff/README.md); it does not replace their evidence, review, numeric approval or publication gates.

## Objective

The three student analysts (Louie, Shelly and Charlie) have approximately one hour while the rest of the team is doing other kickoff activities. They should receive a useful, independently reviewed package early enough to interpret it and brief the wider team themselves. Ryan plans to be outside the room. The tooling must not make the students spend the hour babysitting an agent.

- Target: verified written briefs and a read-only informational HTML dashboard available to students by approximately minute 30, leaving around 30 minutes for review and discussion. This is a rehearsal target, not a guaranteed timing or permission to skip review.
- Preserve the runbook's independently reviewed analysis checkpoint by minute 60. If minute 30 is missed, send verified partial written material with explicit holds as soon as it is ready; then continue the reviewed package.
- The voting dashboard is a later deliverable; don't make the first handoff depend on Jeff's approval of game-dependent design effort or goal estimates.

## Recommended primary launch path (subject to rehearsal)

Ryan can initiate the run remotely from his personal Dot, Méabh, when the official manual is publicly available. Méabh coordinates a dedicated Codex task, not a single extended Dot chat that tries to perform all analysis itself. The remote operator uses Ryan's authorized access and normal Codex allowance; students never need Ryan's login, personal account, or Dot access.

Example live instruction for Ryan:

> The official 2027 FRC game manual is live. Use GPT-6.3 Astra with high reasoning and start the 2027 kickoff routine in stormbots/Tactics-Strategy-New-Manual. Retrieve the official PDF from FIRST, use the broadcast password I supply if it is still encrypted, and pin the exact manual revision and bytes. Follow the repository's kickoff operator guide and frc-kickoff skill. Prepare the independently reviewed written package and informational dashboard first. Continue to the authorized handoff and report holds, timing and exact output paths. Do not make numerical voting recommendations before required approval.

1. Confirm official FIRST source, released season and version, readable unlocked PDF, and exact bytes/hash; request the public broadcast password from Ryan if needed. Never save the password in the repo or output files. Do not use historical manuals or unofficial summaries for current game facts.
2. Select the tested **GPT-6.3 Astra, high reasoning** configuration, if available. The CHARGED UP rehearsal supports it as the current preferred configuration, not a guarantee of live timing. Verify model access and sufficient usage in advance. If it cannot be selected or the allowance cannot support the run, report the problem and obtain Ryan's decision before substituting. No kickoff-day model experiment.
3. Start a fresh, writable Codex workspace using the intended verified workflow commit and record it in the manifest. Run [the operator package](../kickoff/README.md) with season 2027 and run ID `kickoff-release-1`, unless a changed revision or a deliberate retry requires a different ID. Save and pin the analysis/evidence and independent review; re-pin corrections, record holds, and continue verified portions. Archive the official unlocked PDF and index only under explicit operator authorization.
4. Hand off information-only artifacts from the reviewed records, with visible source revision, manual citations, open issues, hold-dependent recommendations clearly suppressed, and links to approved outputs. Use a team-accessible location and named publisher established in rehearsal. The remote launch is not blanket authorization to deploy or to share private information.
5. Record actual stage timings: intake, analyst, independent review and corrections, first readable written material, informational dashboard, handoff, and student briefing. Report progress and exceptions to Ryan. Preserve the run folder and manifest so a backup operator can resume rather than restart.

## Student-facing outputs and roles

Use one independently reviewed source of facts and evidence and the same stable feature/tactic IDs; different renderings should never silently contradict one another.

- **Information-only dashboard:** readable game overview, scoring and ranking rules, field/routes, autonomous/defense/scoring opportunities, qualitative strategy and relevant citations; team-specific context clearly labeled. No voting, unapproved estimates presented as settled, or score-based recommendations dependent on pending numeric approval. Show review holds and conditions prominently. Make it usable offline and independently of the voting dashboard.
- **Written package:** first verified briefs, reference documents and strategy rationale; hand off reviewed portions even when a renderer or publication is blocked. Include the manual revision and holds.
- **Voting dashboard:** same reviewed upstream data and evidence; later numeric inputs require mentor review according to the runbook and existing dashboard policy. Treat provisional values as such and keep automated conclusions gated. Preserve editable estimates and manual ballots per approved dashboard behavior.
- **Louie, Shelly and Charlie:** one designated student acts as coordinator/contact, another verifies claims against the official manual and highlights uncertainty, and another organizes team-facing synthesis. Assign actual roles during rehearsal; rotate if useful. Once the first reviewed material is available, all three analyze the game and prepare a short briefing in their own words. Suggested deliverable: key rules and constraints, scoring opportunities, strategic tradeoffs and questions to take to the rest of the team. They are the interpreters, not merely presenters of AI-generated text.

## Access and fallback

- Student participation does not require sharing a personal ChatGPT login. For independent Codex operation, designate an eligible operator using their authorized account or a school/team-managed workspace with individual seats. Share only the relevant project or output artifacts; ChatGPT project sharing does not transfer Ryan's Codex subscription, model access, or usage allowance. Grant repository access according to team role; a reader/operator need not be a publisher.
- Identify a backup authorized mentor/operator with a tested local or cloud Codex entry point. Give the operator the exact fresh-clone prompt from the operator guide, pinned repo/ref, official unlocked PDF, and access to the saved run folder if resuming. No shared password/account or undocumented permission workaround.
- If the Dot cannot initiate the task, the named operator can start it directly in Codex and follow the same runbook. If independent review cannot start, use the documented clean-context reviewer handoff. If a downstream renderer is unavailable, give students the verified written material and name the missing output. If publishing fails, use the pretested authorized offline transfer path. Never loosen review or numeric gates to hit a clock.
- Assign a designated publisher and explicit output-sharing channel before rehearsal; do not depend on students joining Ryan's private Dot/Slack workspace. Confirm receiving students can open the exact version delivered, not merely that a link was sent.

## Pre-kickoff dress rehearsal acceptance

Run the intended primary remote instruction end to end on a historical manual that differs materially from the earlier rehearsal, respecting the manual-only boundary. Use the actual accounts, computers, GitHub permissions, model and usage allowance intended for kickoff. Treat prior rehearsal evidence as supporting, not substituting for, a tested handoff.

- [ ] Ryan can initiate a dedicated Codex run remotely with the requested model and inspect its status.
- [ ] Official-input download/unlock and archive workflow works without secrets in outputs.
- [ ] Pin exact manual/workflow, complete the clean-context independent review and preserve review holds.
- [ ] Produce reviewed written materials and read-only informational dashboard; check citations, shared IDs, and cross-output agreement.
- [ ] Record time to actual student access; aim for approximately minute 30. Student recipients can open offline copy and understand which claims are approved or held.
- [ ] Student analysts have time to interpret, challenge and brief; test this with the three participants rather than just measuring agent runtime.
- [ ] Backup operator resumes a saved checkpoint and designated publisher can deliver authorized outputs; describe any missing steps.
- [ ] Verify the remaining allowance before and after, with enough budget for one correction/review if needed.
- [ ] Any unapproved numbers remain out of recommendations; voting output is not critical to the first briefing.

Before January 9, record the chosen operator/publisher, student role allocation, distribution location, rehearsal timings, model/access result, and fallback. Make the live launch prompt copyable. Review common effort baselines with Jeff January 5 and 7 separately; do not treat provisional estimates as review of game facts.

If the remote run does not meet the rehearsal criteria, prefer the direct Codex operator path until repaired. Reliability matters more than adding architecture for kickoff morning.
