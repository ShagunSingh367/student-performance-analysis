import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import analysis  # noqa: E402


class TestAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.students = analysis.load_students()
        cls.summary = analysis.summarise(cls.students)

    def test_dataset_loads(self):
        self.assertEqual(len(self.students), 60)
        for s in self.students:
            self.assertTrue(0 <= s["marks"] <= 100)
            self.assertTrue(0 <= s["attendance"] <= 100)

    def test_average(self):
        self.assertEqual(analysis.average([10, 20, 30]), 20)
        self.assertEqual(analysis.average([]), 0.0)

    def test_correlation_perfect_and_none(self):
        self.assertAlmostEqual(analysis.correlation([1, 2, 3], [2, 4, 6]), 1.0)
        self.assertEqual(analysis.correlation([5, 5, 5], [1, 2, 3]), 0.0)

    def test_study_buckets(self):
        self.assertEqual(analysis.study_bucket(1.5), "Under 3 hrs")
        self.assertEqual(analysis.study_bucket(4), "3-5 hrs")
        self.assertEqual(analysis.study_bucket(6), "5+ hrs")

    def test_grade_bands_cover_everyone(self):
        self.assertEqual(sum(self.summary["grade_bands"].values()), 60)

    def test_study_hours_positive_relationship_in_sample(self):
        # In this synthetic sample, more study hours -> higher average marks.
        by_bucket = self.summary["by_study_bucket"]
        self.assertGreater(by_bucket["5+ hrs"], by_bucket["Under 3 hrs"])
        self.assertGreater(self.summary["corr_study_marks"], 0.5)


if __name__ == "__main__":
    unittest.main()
