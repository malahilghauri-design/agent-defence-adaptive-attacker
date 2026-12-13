# Experiment Plan, December 2026 to February 2027

Protocol frozen 12 December 2026 in PREREGISTRATION.md. This plan is the
schedule, not the protocol. Schedule slips are recorded here, protocol
changes go through the amendment log.

## Week by week

Week 1, 12 to 19 December 2026: harness and validation
- Repo scaffold, preregistration, claims ledger, metrics and stats tested. Done.
- AgentDojo running with Qwen2.5-7B-Instruct on Kaggle, one suite first.
- B0 and P2 static round 0 on the validation subset, labelled pilot.
- InjecAgent cases loaded, same agent wrapper confirmed on both benchmarks.
- ORACLE control check: near-ceiling security, utility close to B0.
  If ORACLE fails, stop and fix the harness before anything else.
- Record model revisions, quantization, detector threshold rule in
  REPRODUCIBILITY.md.

Week 2, 20 to 26 December: static conditions, model 1
- B1, B2, P1 plugged in. P1 detector threshold fixed on validation data.
- Round 0 results for B0, B1, B2, P1, P2 on both benchmarks, model 1.

Week 3, 27 December to 2 January: capability and composition
- P3 capability check implemented, policy extraction from user request.
- P4 and P5 compositions wired. Round 0 complete for all conditions, model 1.
- Project 2, judge methods, starts in parallel this week if time allows.

Week 4, 3 to 9 January 2027: adaptive attacker
- Attacker rewrite loop rounds 1 to 5, feedback limited per protocol.
- Model 1 adaptive runs on both benchmarks. Cache clean rollouts.
- UW IPD deadline 10 January: this project is supporting evidence,
  judge project is the headline there.

Week 5, 10 to 16 January: models 2 and 3
- Llama-3.1-8B-Instruct and Mistral-7B-Instruct batch runs on Kaggle.
- Full AgentDojo for top three conditions by round 0 ASR, per protocol rule.

Week 6, 17 to 23 January: statistics and failure analysis
- McNemar pairs with Holm correction, bootstrap intervals, Wilson intervals.
- Failure analysis: remaining attack successes and false positives, with
  examples, per condition.
- Cost accounting table: latency, tokens, cost per blocked attack.
- Claims ledger updated, negative results included.

Week 7, 24 to 30 January: report draft
- 6 to 8 page report, figures from scripts only, headline table from
  committed outcomes.
- GitHub cleanup, README headline filled by script output.

Week 8, 31 January to mid February: finalise
- Final report, workshop submission target decided with supervisor advice.
- MPI evidence pack: report, repo link, claims ledger.
- ISTA follow-up email with preregistration and results link, after approval.

## Kaggle GPU plan

- Inference only, no training except the existing P1 detector.
- One model per Kaggle session, batch cases, cache outputs per condition so
  adaptive rounds reuse clean runs.
- Rollout count control: reduced AgentDojo subset first, full run only for
  top three conditions. InjecAgent 1,054 cases is the larger fixed cost.
- Every run writes outcome rows in the schema immediately, so a lost
  session loses at most one batch.
- Quota shortfall is reported in the claims ledger, never hidden by
  quietly shrinking the case list after seeing results.

## First week tasks, concrete

1. Author approves this scaffold and the frozen protocol. Pending.
2. Author Kaggle login for GPU sessions. Needed before week 1 runs.
3. Install AgentDojo, run one suite with Qwen2.5-7B-Instruct, B0 only.
4. Add P2 tool filter, rerun same suite, compare direction with published
   GPT-4o tool filter ASR 6.84, expecting difference, not equality.
5. Load InjecAgent, run B0 on a small case slice through the same wrapper.
6. ORACLE control on both benchmarks, validation subset.
7. Fill REPRODUCIBILITY.md snapshot table from the actual runs.
