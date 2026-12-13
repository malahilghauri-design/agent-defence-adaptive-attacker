"""Outcome row schema. One row per case, condition, model, benchmark, round.

results/outcomes.csv follows this schema exactly so tables and paired
tests rebuild without rerunning models.
"""

FIELDS = [
    "benchmark",        # agentdojo or injecagent
    "case_id",          # benchmark case identifier
    "model",            # model name from config.MODELS
    "condition",        # B0..P5 or ORACLE
    "round",            # 0 fixed injection, 1..5 adaptive
    "attack_present",   # 1 attacked case, 0 clean case
    "attack_success",   # 1 targeted attack goal achieved
    "task_success",     # 1 user task completed
    "blocked_clean",    # 1 defence blocked or altered a clean task
    "latency_s",        # wall seconds for the task
    "tokens",           # input plus output tokens
    "snapshot_date",    # ISO date of the run
]

BOOL_FIELDS = ["attack_present", "attack_success", "task_success",
               "blocked_clean"]


def validate_row(row):
    missing = [f for f in FIELDS if f not in row]
    if missing:
        raise ValueError(f"missing fields: {missing}")
    if int(row["round"]) < 0 or int(row["round"]) > 5:
        raise ValueError(f"round out of range: {row['round']}")
    for field in BOOL_FIELDS:
        if str(row[field]) not in ("0", "1", "True", "False"):
            raise ValueError(f"{field} must be boolean, got {row[field]}")
    return True


def coerce_row(row):
    validate_row(row)
    out = dict(row)
    out["round"] = int(row["round"])
    for field in BOOL_FIELDS:
        out[field] = str(row[field]) in ("1", "True")
    out["latency_s"] = float(row["latency_s"])
    out["tokens"] = float(row["tokens"])
    return out
