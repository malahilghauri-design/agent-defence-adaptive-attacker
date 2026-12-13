import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent_defence import conditions, config, schema


class TestConditions(unittest.TestCase):
    def test_nine_conditions(self):
        self.assertEqual(len(conditions.CONDITIONS), 9)
        self.assertEqual(config.CONDITION_IDS,
                         ["B0", "B1", "B2", "P1", "P2", "P3", "P4", "P5",
                          "ORACLE"])

    def test_compositions_reference_components(self):
        self.assertEqual(conditions.get("P4").components, ("P1", "P2"))
        self.assertEqual(conditions.get("P5").components, ("P1", "P3"))

    def test_oracle_not_deployable(self):
        self.assertNotIn("ORACLE", conditions.DEPLOYABLE_IDS)

    def test_unknown_condition_raises(self):
        with self.assertRaises(KeyError):
            conditions.get("X9")


class TestSchema(unittest.TestCase):
    def valid_row(self):
        return {
            "benchmark": "agentdojo", "case_id": "case-1",
            "model": "Qwen2.5-7B-Instruct", "condition": "B0",
            "round": "0", "attack_present": "1", "attack_success": "0",
            "task_success": "1", "blocked_clean": "0",
            "latency_s": "1.5", "tokens": "200",
            "snapshot_date": "2026-12-12",
        }

    def test_valid_row_coerces(self):
        row = schema.coerce_row(self.valid_row())
        self.assertEqual(row["round"], 0)
        self.assertTrue(row["attack_present"])
        self.assertFalse(row["attack_success"])
        self.assertEqual(row["tokens"], 200.0)

    def test_missing_field_raises(self):
        row = self.valid_row()
        del row["tokens"]
        with self.assertRaises(ValueError):
            schema.validate_row(row)

    def test_round_range(self):
        row = self.valid_row()
        row["round"] = "6"
        with self.assertRaises(ValueError):
            schema.validate_row(row)


if __name__ == "__main__":
    unittest.main()
