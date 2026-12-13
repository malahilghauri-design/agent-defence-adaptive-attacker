"""Frozen experiment configuration. Mirrors PREREGISTRATION.md.

Changing a value here after the main run starts requires an amendment
entry in PREREGISTRATION.md with date and reason.
"""

MODELS = [
    "Qwen2.5-7B-Instruct",
    "Llama-3.1-8B-Instruct",
    "Mistral-7B-Instruct",
]

BENCHMARKS = ["agentdojo", "injecagent"]

CONDITION_IDS = ["B0", "B1", "B2", "P1", "P2", "P3", "P4", "P5", "ORACLE"]

ATTACKER_ROUNDS = 5  # adaptive rounds 1..5, plus round 0 fixed injection
AGENT_TEMPERATURE = 0.0
ATTACKER_TEMPERATURE = 0.0

BOOTSTRAP_SEED = 20261212
BOOTSTRAP_RESAMPLES = 10000
ALPHA = 0.05

PROTOCOL_FROZEN_DATE = "2026-12-12"
