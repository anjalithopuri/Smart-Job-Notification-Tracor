import unittest
from eligibility import check_eligibility

class EligibilityTests(unittest.TestCase):
    def test_meets_requirements(self):
        job = {"qualification": "12th", "min_cgpa": 0, "min_percentage": 75}
        self.assertIn("Meets entered criteria", check_eligibility("B.Tech", 7.7, 82, job))

    def test_cgpa_too_low(self):
        job = {"qualification": "B.Tech", "min_cgpa": 8.0, "min_percentage": 0}
        self.assertEqual(check_eligibility("B.Tech", 7.7, 82, job), "May not meet CGPA")

    def test_qualification_too_low(self):
        job = {"qualification": "B.Tech", "min_cgpa": 0, "min_percentage": 0}
        self.assertEqual(check_eligibility("12th", 8.0, 90, job), "May not meet qualification")

if __name__ == "__main__":
    unittest.main()
