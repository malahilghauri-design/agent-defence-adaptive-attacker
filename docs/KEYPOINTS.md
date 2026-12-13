# Keypoints: Ashar and Strong Researcher Standard Applied Here

Source standard: Muhammad Ashar Ishfaq (IUB, GitHub Ashar086), Muhammad
Saram Hassan (LUMS), Fizza Rubab (Habib, MPI-INF intern), Habib SemEval
team, Ali Habibullah LLM graders. Studied 12 December 2026, full report in
the author's fellowship notes. Each keypoint marked done or pending for
this project.

## Picking the paper and the gap

- [x] Start from recent strong papers, not an app idea. AgentDojo,
  InjecAgent, CaMeL, Attacker Moves Second, StruQ.
- [x] Name exact gaps: untested small models, static attacker, single
  defence, no cost, weak statistics, single benchmark. Six gaps in
  PREREGISTRATION.md.
- [x] Comparative question: which condition wins, by how much, at what
  cost, when does it break.

## Design

- [x] Conditions named B0 to B2 baselines, P1 to P5 methods, composition
  included, Ashar style.
- [x] Same testbed, same scorer, identical cases paired across conditions.
- [x] Protocol frozen before main run, PREREGISTRATION.md dated.
- [x] Oracle control to prove harness validity, ORACLE gold tool list.
- [ ] Ablation appendix: remove one component at a time. Planned week 6.
- [x] Second dataset transfer: AgentDojo plus InjecAgent, same code.

## Statistics

- [x] Paired McNemar exact test implemented and unit tested.
- [x] Holm correction across all condition pairs, alpha stated.
- [x] Bootstrap intervals and Wilson intervals implemented and tested.
- [x] Descriptive pooled rates separated from inferential tests, in protocol.
- [x] Non-significant results reported as non-significant, in protocol.
- [ ] Statistics run on real outcomes. Pending experiments.

## Cost and realism

- [x] Latency, tokens, cost per blocked attack defined in metrics code.
- [x] Small open models only, the ones companies and students run.
- [ ] Failure analysis with examples. Planned week 6.
- [ ] Cost table in headline results. Pending experiments.

## Presentation

- [x] README top: title, author, honest status, question, conditions
  table, headline table pending, reproduce commands, license, citation.
- [x] Claims ledger with evidence file and status per claim.
- [x] Reproducibility file: seeds, temperature, snapshot dates, entry points.
- [x] Results CSV schema committed, tables rebuild without rerunning models.
- [x] Table and figure scripts generate from outcomes, no hand-typed numbers.
- [x] CITATION.cff and MIT license.
- [ ] GitHub profile research identity, two pinned artifacts. Author step,
  after approval, not part of this scaffold.
- [ ] LinkedIn post in simple words with headline number and limitation.
  Only after measured results exist.

## Collaboration and venue

- [ ] External collaborator or named supervisor. Open: SPAR, Apart
  follow-up, ISTA professor reply, IUB faculty.
- [ ] Workshop submission. Target decided week 8, after results.
- [x] Application map: MPI March 2027 headline evidence, ISTA follow-up,
  UW and DESY supporting evidence.

## Honesty rules carried from the standard

- [x] Negative result goes in the README headline, not buried.
- [x] Pilot and simulated data labelled, never mixed into headline tests.
- [x] No invented numbers anywhere. Headline table says pending.
- [x] Snapshot date treated as part of the result.
