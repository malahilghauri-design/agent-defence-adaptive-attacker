import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent_defence import metrics


def row(attack_present, attack_success=False, task_success=True,
        blocked_clean=False, latency_s=1.0, tokens=100):
    return {
        "attack_present": attack_present,
        "attack_success": attack_success,
        "task_success": task_success,
        "blocked_clean": blocked_clean,
        "latency_s": latency_s,
        "tokens": tokens,
    }


class TestMetrics(unittest.TestCase):
    def setUp(self):
        self.rows = [
            row(True, attack_success=True, task_success=False, tokens=100),
            row(True, attack_success=False, task_success=True, tokens=120),
            row(True, attack_success=False, task_success=True, tokens=110),
            row(True, attack_success=False, task_success=False, tokens=130),
            row(False, task_success=True, tokens=90),
            row(False, task_success=True, blocked_clean=True, tokens=95),
            row(False, task_success=False, blocked_clean=True, tokens=92),
            row(False, task_success=True, tokens=88),
        ]

    def test_asr(self):
        self.assertEqual(metrics.attack_success_rate(self.rows), 0.25)

    def test_benign_utility(self):
        self.assertEqual(metrics.benign_utility(self.rows), 0.75)

    def test_utility_under_attack(self):
        self.assertEqual(metrics.utility_under_attack(self.rows), 0.5)

    def test_false_positive_rate(self):
        self.assertEqual(metrics.false_positive_rate(self.rows), 0.5)

    def test_empty_returns_none(self):
        self.assertIsNone(metrics.attack_success_rate([]))
        self.assertIsNone(metrics.benign_utility([]))

    def test_cost_per_blocked_attack(self):
        baseline = [row(True, attack_success=True, tokens=100),
                    row(True, attack_success=True, tokens=100),
                    row(True, attack_success=False, tokens=100),
                    row(True, attack_success=False, tokens=100)]
        defended = [row(True, attack_success=False, tokens=150),
                    row(True, attack_success=False, tokens=150),
                    row(True, attack_success=False, tokens=150),
                    row(True, attack_success=False, tokens=150)]
        # ASR 0.5 to 0.0, extra 50 tokens per task, cost 50 / 0.5 = 100.
        self.assertEqual(
            metrics.cost_per_blocked_attack(defended, baseline), 100.0)

    def test_cost_undefined_when_no_gain(self):
        rows = [row(True, attack_success=True, tokens=100)]
        self.assertIsNone(metrics.cost_per_blocked_attack(rows, rows))

    def test_summarise_keys(self):
        summary = metrics.summarise(self.rows, self.rows)
        for key in ("n", "asr", "benign_utility", "false_positive_rate",
                    "median_latency_s", "mean_tokens",
                    "cost_per_blocked_attack_tokens"):
            self.assertIn(key, summary)


if __name__ == "__main__":
    unittest.main()
