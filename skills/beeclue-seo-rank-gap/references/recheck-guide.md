# Re-check Guide

Use this when the user provides a plan file previously created by this skill and wants to see what changed. The goal is an honest before/after comparison against the saved baseline, an accurate status for every planned action, and an updated plan.

## Contents
- Procedure
- Verifying actions
- Judging progress
- Handling changed circumstances
- Updating the plan file

## Procedure

1. **Read the plan file.** Parse the frontmatter (site, location, keywords, checkpoints, timeline) and the Baseline snapshot section. If the file is not in the expected format, say what is missing and reconstruct what you can from the body rather than failing.
2. **Check timing.** Compare today's date to the checkpoint dates. If the user is early (for example, 3 weeks into a 90-day plan), say so, run the re-check anyway if they want it, and set expectations that ranking movement is unlikely yet. Judge early checks only on leading indicators.
3. **Run prerequisites.** Confirm a GSC tool is available (same rule as Step 0 in SKILL.md). If it is not, ask the user to connect it first.
4. **Re-run the data collection** with the same site, keywords, and location:
   - GSC data for the same metrics as the baseline, over the same length of window (for example, the most recent 90 days), plus the baseline-period figures for comparison.
   - Search the same keyword phrasings used originally and record who now ranks in the top 3.
   - Re-audit the user's site and the original 3 competitors with the same checklist and scoring.
5. **Verify every action** (see below).
6. **Compare and judge** (see below).
7. **Write the updated plan** (see below), and give the user a short summary in chat.

## Verifying actions

For each action ID in the plan, run its verification check against the live site or GSC. Assign one status:

- **Done:** the verification check passes.
- **Partial:** some of it is in place (state exactly what is missing).
- **Not done:** the check fails and nothing relevant has changed.
- **Cannot verify:** the check depends on something the tools cannot observe (state what the user should confirm).

Do not trust the user's recollection in place of inspection when the site can be inspected. If the user says something was done but the live site disagrees, report the discrepancy neutrally (it may be a caching issue, a staging site, or an unpublished change) and ask them to confirm.

## Judging progress

Compare current figures to the baseline for each target keyword: average position, impressions, clicks, CTR, and which page Google shows. Also compare overall top queries and the number of queries ranking in the top 20.

Classify the outcome against what the plan said to expect at this checkpoint:

- **On track or ahead:** leading indicators or rankings meet or exceed the checkpoint expectation.
- **Progressing, slower than estimated:** movement in the right direction but behind the estimate. Say why this is likely (actions incomplete, authority work lagging, competitors improved).
- **Stalled:** no meaningful movement. Look at completion rate first. If most Phase 1 and 2 actions are not done, the plan has not been tested yet, so say that and do not blame the strategy.
- **Regressed:** metrics worsened. Check for site changes, indexing problems, and competitor gains before concluding anything.

Be careful with causal claims. Rankings move for many reasons. Say "likely related to" when an improvement follows a completed action, and call out improvements or drops with no obvious cause. Differences of less than about a position or two, or of a few percent in impressions, are within normal variation, so say that rather than celebrating or alarming.

If completed actions have not produced movement after a reasonable time, say so and propose a diagnosis (wrong keyword, wrong page ranking, indexing, intent mismatch, authority gap) rather than just adding more tasks.

## Handling changed circumstances

- **Top 3 changed:** record the new top 3, audit any new entrants, and keep comparing against the original competitors as well. Note whether the user's site now outranks any of the original competitors, which is a concrete measure of progress.
- **Keyword changed or abandoned:** if the baseline analysis recommended a different keyword and the user switched, treat the new keyword as a new baseline within the same plan and note the change in the log.
- **Site migrated or restructured:** check redirects and indexing first, since a migration can overshadow everything else.
- **Large unexplained shift:** mention that a Google algorithm update or a competitor change could be responsible, and avoid asserting it as fact without evidence.

## Updating the plan file

Do not overwrite the original. Create a new dated file in the same folder and keep the old one untouched so history is preserved.

- File name: `<site-domain>_<keyword-slug>_<YYYY-MM-DD>.md` with today's date.
- Frontmatter: increment `plan_version`, set `previous_plan` to the prior file name, update `created` to today, set the next `first_checkpoint` and `main_checkpoint` (or mark `status: complete` if the user's site has reached the goal), and revise `timeline_estimate` and `timeline_confidence` if the evidence warrants it.
- **Section 8, Re-check log:** carry over earlier entries and add a new dated entry with: the date, days since the previous check, metrics before and after in a table, action statuses, the progress classification and reasoning, and any changes in who ranks in the top 3.
- **Action plan:** keep completed actions marked Done, carry over unfinished ones with their status, and add new actions only where the data justifies them. Re-prioritize based on what the re-check showed. Keep the plan short: do not let it grow without removing finished work from the active list.
- **Baseline snapshot:** keep the original baseline intact and add a "Latest snapshot" block beside it so the next re-check can compare to both the original and the most recent figures.
- **Timeline:** state plainly whether the original estimate still holds, and why or why not.

In chat, give a short summary: what improved, what did not, which actions are done and which are open, whether the user is on track against the original estimate, and the next check-back date. Then present the new file.
