"""Known-answer tests for tools/survey_analyze.py (standard library only)."""

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import survey_analyze as sa


class SpecialFunctionsTest(unittest.TestCase):
    def test_gammaincc_half_matches_erfc(self):
        for x in (0.1, 1.0, 3.84, 10.0):
            self.assertAlmostEqual(sa.gammaincc(0.5, x), math.erfc(math.sqrt(x)),
                                   places=10)

    def test_chi2_known_critical_value(self):
        # chi2 = 3.841 at df=1 is the classic 0.05 critical value.
        self.assertAlmostEqual(sa.chi2_sf(3.8414588, 1), 0.05, places=4)

    def test_t_and_f_p_values(self):
        self.assertAlmostEqual(sa.t_sf_two_sided(2.228, 10), 0.05, places=3)
        self.assertAlmostEqual(sa.f_sf(4.965, 1, 10), 0.05, places=3)


class LinearAlgebraTest(unittest.TestCase):
    def test_jacobi_eigen_known_matrix(self):
        values, _ = sa.jacobi_eigen([[2.0, 1.0], [1.0, 2.0]])
        self.assertAlmostEqual(values[0], 3.0, places=9)
        self.assertAlmostEqual(values[1], 1.0, places=9)

    def test_inverse_and_determinant(self):
        matrix = [[4.0, 7.0], [2.0, 6.0]]
        self.assertAlmostEqual(sa.mat_determinant(matrix), 10.0, places=9)
        inverse = sa.mat_inverse(matrix)
        product = sa.mat_mul(matrix, inverse)
        self.assertAlmostEqual(product[0][0], 1.0, places=9)
        self.assertAlmostEqual(product[0][1], 0.0, places=9)


class StatisticsTest(unittest.TestCase):
    def test_alpha_of_identical_items_is_one(self):
        matrix = [[1, 1, 1], [2, 2, 2], [3, 3, 3], [4, 4, 4], [5, 5, 5]]
        self.assertAlmostEqual(sa.cronbach_alpha(matrix), 1.0, places=9)

    def test_kmo_two_variables_is_half(self):
        kmo_value, msa = sa.kmo([[1.0, 0.6], [0.6, 1.0]])
        self.assertAlmostEqual(kmo_value, 0.5, places=9)
        self.assertAlmostEqual(msa[0], 0.5, places=9)

    def test_ols_recovers_exact_line(self):
        x = [float(i) for i in range(1, 11)]
        y = [1.0 + 2.0 * v for v in x]
        result = sa.ols(y, [x], ["x"])
        self.assertAlmostEqual(result["rows"][0]["coef"], 1.0, places=8)
        self.assertAlmostEqual(result["rows"][1]["coef"], 2.0, places=8)
        self.assertAlmostEqual(result["r2"], 1.0, places=9)

    def test_pearson_and_spearman_perfect(self):
        xs = [1.0, 2.0, 3.0, 4.0, 5.0]
        self.assertAlmostEqual(sa.pearson(xs, xs)["r"], 1.0, places=9)
        self.assertAlmostEqual(sa.spearman(xs, [v * v for v in xs])["r"], 1.0,
                               places=9)


class CleaningTest(unittest.TestCase):
    def test_missing_label_reverse_and_exclusions(self):
        config = {
            "dimensions": {"A": ["Q1", "Q2", "Q3", "Q4"],
                           "B": ["Q5", "Q6", "Q7", "Q8"]},
            "scale": {"min": 1, "max": 5},
            "missing_labels": ["无法判断"],
            "reverse_items": ["Q2"],
            "duration_column": "时长",
            "min_duration_seconds": 60,
            "straight_line_min_items": 8,
        }
        good = {"时长": "300", "Q1": "5", "Q2": "1", "Q3": "无法判断",
                "Q4": "4", "Q5": "4", "Q6": "5", "Q7": "4", "Q8": "5"}
        fast = dict(good, 时长="10")
        straight = {"时长": "300", **{f"Q{i}": "3" for i in range(1, 9)}}
        data = sa.SurveyData(config, [good, fast, straight])
        self.assertEqual(len(data.kept), 1)
        self.assertEqual(len(data.excluded), 2)
        kept = data.kept[0]
        self.assertEqual(kept["recoded"]["Q2"], 5.0)   # reversed 1 -> 5
        self.assertIsNone(kept["recoded"]["Q3"])       # missing, not middle
        self.assertAlmostEqual(kept["scores"]["A"], (5 + 5 + 4) / 3)


if __name__ == "__main__":
    unittest.main()
