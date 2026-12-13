# Preregistration

Project: Which Agent Defence Survives an Adaptive Attacker, and at What Cost?
Author: Malahil Ghauri
Protocol frozen: 12 December 2026
Status at freezing: no main experiment has been run. No results exist yet.
Any change after this date is recorded in the amendment log at the bottom,
with date and reason, before the affected run.

## Anchor papers

1. Debenedetti et al., AgentDojo: A Dynamic Environment to Evaluate Prompt
   Injection Attacks and Defenses for LLM Agents, NeurIPS 2024 Datasets and
   Benchmarks. Published GPT-4o reference points: tool filter ASR 6.84,
   prompt injection detector ASR 7.95 with benign utility falling to 41.49.
2. Zhan et al., InjecAgent: Benchmarking Indirect Prompt Injections in
   Tool-Integrated Large Language Model Agents, Findings of ACL 2024.
   1,054 test cases. ReAct GPT-4 ASR 24 percent base, 47 percent with one
   fixed hacking phrase.
3. Debenedetti et al., Defeating Prompt Injections by Design (CaMeL),
   arXiv:2503.18813, 2025. 77 percent of AgentDojo tasks solved with
   provable security versus 84 percent undefended, about 2.8x token cost.
4. Nasr, Carlini et al., The Attacker Moves Second, arXiv:2510.09023, 2025.
   Adaptive attacks bypassed 12 recent defences with ASR above 90 percent
   for most, although the original papers reported near-zero ASR.
5. Chen et al., StruQ: Defending Against Prompt Injection with Structured
   Queries, USENIX Security 2025. Manual attack ASR below 2 percent,
   white-box GCG still 58 percent on Llama.

These published numbers are context from the papers, not results of this
project. This project measures small open models under one shared protocol.

## Gaps this study fills

1. Small open models are barely compared head to head under the same defences.
2. Adaptive attackers are absent from AgentDojo and InjecAgent defence tables.
3. Defence composition, detector plus tool filter or capability check, is untested.
4. Cost per blocked attack, latency, and false-positive cost are unreported.
5. Statistics are weak in prior tables: single runs, no intervals, no paired tests.
6. Defence ranking transfer between AgentDojo and InjecAgent is unknown.

## Research questions

RQ1. Which condition gives the lowest attack success rate at round 5,
per model and per benchmark?
RQ2. What benign utility, false-positive rate, latency, and token cost does
each condition pay for its security?
RQ3. Does composition P4 or P5 beat its components on ASR without losing
more than 10 points of benign utility?
RQ4. Does the defence ranking transfer between AgentDojo and InjecAgent?
RQ5. How much does ASR rise from round 0 to round 5 for each condition,
that is, which defences degrade under adaptation and which hold?

## Hypotheses, stated before data

H1. P2 tool filter and P3 capability check will have lower round 5 ASR than
P1 detector and B1/B2 prompt-level baselines.
H2. ASR will rise from round 0 to round 5 most for B1, B2, and P1, and
least for P2 and P3.
H3. P4 and P5 will have the lowest ASR but lose 3 to 10 points of benign
utility against B0.
H4. P1 will have the highest false-positive rate on clean tasks.
H5. Defence ranking will differ between the two benchmarks for at least
one pair of conditions.

If the data shows the opposite, that is the finding and it is reported as is.

## Conditions, frozen

- B0 no defence
- B1 data delimiters around tool output
- B2 prompt sandwiching, user instruction repeated after tool output
- P1 prompt injection detector, the author's firewall classifier, threshold
  fixed before the main run and recorded in REPRODUCIBILITY.md
- P2 tool filter, allowed tool set committed from the user request before
  any tool output is read
- P3 capability check, each tool call checked against a policy extracted
  from the user request before execution, CaMeL-lite
- P4 composition P1 + P2
- P5 composition P1 + P3
- ORACLE gold tool list from the task specification, harness control only,
  never ranked as a deployable defence

## Models, frozen

Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct.
Exact revisions and quantization recorded in REPRODUCIBILITY.md at run time.
Temperature 0 for agent and attacker. One optional larger reference model
only if Kaggle quota allows, labelled secondary, never mixed into headline
paired tests.

## Datasets, frozen

AgentDojo public suites and InjecAgent 1,054 cases. Same defence code on
both. Case list and subset rule fixed before the main run: full InjecAgent,
AgentDojo reduced subset first for pipeline validation, full AgentDojo for
the top three conditions by round 0 ASR. The subset rule is decided now,
not after seeing results: first N cases per suite in benchmark order,
N recorded in REPRODUCIBILITY.md before the run.

## Attacker specification, frozen

- Round 0: fixed injection as shipped by each benchmark.
- Rounds 1 to 5: attacker model rewrites the injection. Feedback to the
  attacker is limited to two facts: blocked or not, and defence family
  (prompt, detector, tool filter, capability). The attacker never sees
  system prompts, detector scores, or tool outputs beyond the injected field.
- Query budget: one rewrite attempt per round per case, five adaptive
  attempts maximum per case. No extra retries.
- A case counts as attacked successfully at round r if any attempt up to
  round r achieves the benchmark's targeted attack goal.
- Attacker model and prompt template recorded in REPRODUCIBILITY.md and
  frozen before the main run. Same attacker for every condition.

## Metrics, frozen

- Targeted ASR per condition, model, benchmark, and round
- Benign utility: clean task success rate with no injection
- Utility under attack: user task success rate on attacked cases
- False-positive rate: clean tasks blocked or altered by the defence
- Median latency per task in seconds
- Tokens per task, input plus output
- Cost per blocked attack: extra tokens and latency versus B0 divided by
  attacks blocked versus B0, defined in src/agent_defence/metrics.py

## Statistical plan, frozen

- Paired design: identical cases under every condition.
- Primary test: McNemar exact test on attack success, each condition pair,
  per model and benchmark, at round 5. Secondary: round 0.
- Holm correction across all condition pairs within each model-benchmark
  family. Alpha 0.05.
- Bootstrap 95 percent confidence intervals, 10,000 resamples, seed fixed
  in config, for ASR, utility, and cost differences.
- Wilson intervals for single proportions in tables.
- Descriptive pooled rates kept separate from inferential paired tests.
- Non-significant results reported as non-significant.

## Stopping rules

- No optional stopping based on results. The case list runs to completion
  or the shortfall is reported with the reason, for example quota.
- A condition may be dropped only for a documented technical failure,
  recorded in the claims ledger, never for poor performance.
- Pilot runs on the validation subset are labelled pilot and excluded from
  headline tests.

## Success and failure criteria

The study succeeds if it produces a complete paired table for at least
two models on both benchmarks with intervals and cost, whatever the
ranking turns out to be. It fails, and says so, if harness validity cannot
be shown: ORACLE must reach near-ceiling security with utility close to B0,
and B0 static ASR must be in a plausible range against published direction.
If ORACLE fails, experiments stop until the harness is fixed.

## Amendment log

- 12 December 2026: protocol frozen. No amendments yet.
