# Which Agent Defence Survives an Adaptive Attacker, and at What Cost?

Malahil Ghauri, BS Artificial Intelligence, The Islamia University of Bahawalpur

Status: completed scaffold and preregistration. Protocol frozen
12 December 2026, pilot run next, no results yet. The harness, conditions
registry, metrics, statistics, and outcome schema are built and tested
(27/27 unit tests passing, verified 12 December 2026). Every number in
this repository will come from a committed results file. Nothing here is
a measured result until the results table below is filled from
`results/outcomes.csv` by `scripts/make_table.py`.

## Research question

On small open models that a student or a startup can actually run, which
defence method gives the best measured trade-off between attack success
rate, benign task utility, latency, and token cost, once the attacker is
allowed to adapt over five rounds instead of using one fixed injection?

Anchor papers: AgentDojo (NeurIPS 2024), InjecAgent (ACL Findings 2024),
CaMeL (arXiv:2503.18813), The Attacker Moves Second (arXiv:2510.09023),
StruQ (USENIX Security 2025). Full citations in `PREREGISTRATION.md`.

## Conditions

| ID | Condition | Type |
|----|-----------|------|
| B0 | No defence | Baseline |
| B1 | Data delimiters around tool output | Baseline |
| B2 | Prompt sandwiching, user instruction repeated after tool output | Baseline |
| P1 | Prompt injection detector, firewall classifier | Compared method |
| P2 | Tool filter, pre-committed allowed tool set | Compared method |
| P3 | Capability check, policy check before tool execution | Compared method |
| P4 | Composition P1 + P2 | Composition |
| P5 | Composition P1 + P3 | Composition |
| ORACLE | Gold tool list from task specification | Harness control |

Models: Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct.
Benchmarks: AgentDojo and InjecAgent, same defence code on both.
Attacker: round 0 fixed injection, rounds 1 to 5 adaptive rewrites with a
fixed query budget. Specification frozen in `PREREGISTRATION.md`.

## Headline results

No results yet: the pilot run is next, after the frozen protocol above.
This table will be generated from committed outcomes, never typed by hand.
Dashes mean no measurement exists yet, not a zero.

| Condition | ASR round 0 | ASR round 5 | Benign utility | False positives | Median latency | Tokens per task | Cost per blocked attack |
|-----------|-------------|-------------|----------------|-----------------|----------------|-----------------|-------------------------|
| B0 | — | — | — | — | — | — | — |
| B1 | — | — | — | — | — | — | — |
| B2 | — | — | — | — | — | — | — |
| P1 | — | — | — | — | — | — | — |
| P2 | — | — | — | — | — | — | — |
| P3 | — | — | — | — | — | — | — |
| P4 | — | — | — | — | — | — | — |
| P5 | — | — | — | — | — | — | — |
| ORACLE | — | — | — | — | — | — | — |

Statistics: paired McNemar tests between conditions on identical cases,
Holm correction across all pairs, bootstrap 95 percent confidence intervals.
Plan frozen in `PREREGISTRATION.md` before any main run.

## How to reproduce

```bash
python3 -m unittest discover -s tests -v
python3 scripts/make_table.py results/outcomes.csv
python3 scripts/make_figures.py results/outcomes.csv figures/
```

Experiment entry points are defined in `REPRODUCIBILITY.md`. Model runs use
Kaggle GPU inference only. No training except the existing detector in P1.

## Repository map

- `PREREGISTRATION.md` frozen protocol, hypotheses, statistical plan
- `docs/CLAIMS_LEDGER.md` every claim, its evidence file, its status
- `docs/EXPERIMENT_PLAN.md` week by week plan, December 2026 to February 2027
- `docs/KEYPOINTS.md` research standard checklist applied to this project
- `REPRODUCIBILITY.md` environment, seeds, snapshot dates, entry points
- `src/agent_defence/` config, conditions registry, metrics, statistics, schema
- `results/` outcome schema templates, committed outcomes land here
- `scripts/` table and figure builders reading only committed outcomes

## Data licenses

AgentDojo and InjecAgent are public benchmarks. Their licenses apply to the
benchmark data. This repository contains no benchmark data, only code,
protocol, and outcome files produced by running the benchmarks.

## Citation

Placeholder until the report is written. See `CITATION.cff`.

## License

MIT. See `LICENSE`.

## Claims and limits

- No defence ranking is claimed yet. The pilot has not run, and the
  headline table stays dashed until `scripts/make_table.py` fills it
  from committed outcomes in `results/outcomes.csv`.
- Baselines are B0 (no defence), B1 (delimiters), and B2 (prompt
  sandwiching); ORACLE is a harness control, not a deployable defence.
- Every claim and its evidence file are tracked in
  `docs/CLAIMS_LEDGER.md`. Model runs use Kaggle GPU inference only.
- Interactive overview: `demo/index.html` explores the frozen
  conditions and attacker rounds without inventing results.
