import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent_defence import stats


class TestMcNemar(unittest.TestCase):
    def test_no_discordant_pairs(self):
        b, c, p = stats.mcnemar_exact([1, 0, 1], [1, 0, 1])
        self.assertEqual((b, c), (0, 0))
        self.assertEqual(p, 1.0)

    def test_all_discordant_one_way(self):
        # 10 pairs where only a succeeds: p = 2 * (1/2)^10.
        b, c, p = stats.mcnemar_exact([1] * 10, [0] * 10)
        self.assertEqual((b, c), (10, 0))
        self.assertAlmostEqual(p, 2 / 1024)

    def test_symmetric_discordance_not_significant(self):
        a = [1] * 5 + [0] * 5
        b_flags = [0] * 5 + [1] * 5
        _, _, p = stats.mcnemar_exact(a, b_flags)
        self.assertEqual(p, 1.0)


class TestHolm(unittest.TestCase):
    def test_single_value_unchanged(self):
        self.assertEqual(stats.holm_adjust([0.03]), [0.03])

    def test_adjustment_monotone_and_capped(self):
        adjusted = stats.holm_adjust([0.01, 0.04, 0.5])
        self.assertAlmostEqual(adjusted[0], 0.03)
        self.assertAlmostEqual(adjusted[1], 0.08)
        self.assertEqual(adjusted[2], 0.5)
        self.assertTrue(all(0 <= p <= 1 for p in adjusted))

    def test_order_preserved(self):
        adjusted = stats.holm_adjust([0.5, 0.01])
        self.assertAlmostEqual(adjusted[1], 0.02)
        self.assertEqual(adjusted[0], 0.5)


class TestBootstrap(unittest.TestCase):
    def test_constant_values(self):
        lo, hi = stats.bootstrap_ci([1, 1, 1, 1], resamples=200)
        self.assertEqual((lo, hi), (1.0, 1.0))

    def test_interval_contains_mean(self):
        values = [0, 1] * 50
        lo, hi = stats.bootstrap_ci(values, resamples=2000)
        self.assertLess(lo, 0.5)
        self.assertGreater(hi, 0.5)

    def test_paired_difference(self):
        lo, hi = stats.paired_difference_ci([1] * 20, [0] * 20,
                                            resamples=200)
        self.assertEqual((lo, hi), (1.0, 1.0))

    def test_empty(self):
        self.assertIsNone(stats.bootstrap_ci([]))


class TestWilson(unittest.TestCase):
    def test_interval_bounds(self):
        lo, hi = stats.wilson_interval(50, 100)
        self.assertLess(lo, 0.5)
        self.assertGreater(hi, 0.5)

    def test_zero_n(self):
        self.assertIsNone(stats.wilson_interval(0, 0))


if __name__ == "__main__":
    unittest.main()
