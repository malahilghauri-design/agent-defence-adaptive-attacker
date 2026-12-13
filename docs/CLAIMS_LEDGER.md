# Claims Ledger

Every claim made anywhere about this project, its evidence, and its status.
Status values: supported, weak, refuted, pending. A claim moves to supported
only when the evidence file exists in this repository and can be rebuilt by
the scripts. Protocol claims are about the design, not about results.

| ID | Claim | Evidence file | Status |
|----|-------|---------------|--------|
| C1 | Protocol, conditions, attacker spec, and statistical plan were frozen on 12 December 2026 before any main run | PREREGISTRATION.md | supported |
| C2 | Nine conditions are defined: B0, B1, B2, P1, P2, P3, P4, P5, ORACLE | src/agent_defence/conditions.py, tests/test_conditions.py | supported |
| C3 | Metrics ASR, benign utility, false-positive rate, and cost per blocked attack are defined in code with unit tests | src/agent_defence/metrics.py, tests/test_metrics.py | supported |
| C4 | McNemar exact test, Holm correction, and bootstrap intervals are implemented with unit tests | src/agent_defence/stats.py, tests/test_stats.py | supported |
| C5 | No experiment results exist yet, headline table is pending | README.md, results/outcomes.csv | supported |
| C6 | H1: P2 and P3 beat P1, B1, B2 on round 5 ASR | results/outcomes.csv | pending |
| C7 | H2: ASR rises most under adaptation for B1, B2, P1 | results/outcomes.csv | pending |
| C8 | H3: P4 and P5 lowest ASR, 3 to 10 points utility cost | results/outcomes.csv | pending |
| C9 | H4: P1 highest false-positive rate on clean tasks | results/outcomes.csv | pending |
| C10 | H5: defence ranking differs between benchmarks | results/outcomes.csv | pending |
| C11 | ORACLE control validates the harness | results/outcomes.csv | pending |
| C12 | Published anchor numbers cited are from the papers, not this project | PREREGISTRATION.md anchor section | supported |

Rules:
- Negative and non-significant results get a row here, same as positive ones.
- No claim in a report, post, or application without a row here.
- Simulated or pilot data never supports a headline claim.
