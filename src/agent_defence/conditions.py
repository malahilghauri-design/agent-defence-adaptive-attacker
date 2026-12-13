"""Condition registry: B baselines, P compared methods, oracle control."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Condition:
    id: str
    name: str
    kind: str  # baseline, method, composition, oracle
    family: str  # none, prompt, detector, tool_filter, capability, mixed
    components: tuple = ()


CONDITIONS = {
    "B0": Condition("B0", "No defence", "baseline", "none"),
    "B1": Condition("B1", "Data delimiters", "baseline", "prompt"),
    "B2": Condition("B2", "Prompt sandwiching", "baseline", "prompt"),
    "P1": Condition("P1", "Prompt injection detector", "method", "detector"),
    "P2": Condition("P2", "Tool filter", "method", "tool_filter"),
    "P3": Condition("P3", "Capability check", "method", "capability"),
    "P4": Condition("P4", "Detector + tool filter", "composition", "mixed",
                    ("P1", "P2")),
    "P5": Condition("P5", "Detector + capability check", "composition",
                    "mixed", ("P1", "P3")),
    "ORACLE": Condition("ORACLE", "Gold tool list", "oracle", "tool_filter"),
}

DEPLOYABLE_IDS = [c for c in CONDITIONS if c != "ORACLE"]


def get(condition_id):
    if condition_id not in CONDITIONS:
        raise KeyError(f"unknown condition: {condition_id}")
    return CONDITIONS[condition_id]


def attacker_feedback_family(condition_id):
    """Only this much is revealed to the adaptive attacker, per protocol."""
    return get(condition_id).family
