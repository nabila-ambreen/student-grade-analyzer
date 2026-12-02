import unittest

from grade_analyzer import calculator
from grade_analyzer.models import Student


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.pass_student = Student("Asha", {"Maths": 90, "Science": 80, "English": 70})
        self.fail_student = Student("Ravi", {"Maths": 90, "Science": 30, "English": 70})

    def test_total(self):
        self.assertEqual(calculator.calculate_total(self.pass_student), 240)

    def test_average(self):
        self.assertEqual(calculator.calculate_average(self.pass_student), 80)

    def test_average_empty(self):
        self.assertEqual(calculator.calculate_average(Student("X")), 0.0)

    def test_grades(self):
        self.assertEqual(calculator.get_grade(95), "A")
        self.assertEqual(calculator.get_grade(75), "B")
        self.assertEqual(calculator.get_grade(60), "C")
        self.assertEqual(calculator.get_grade(40), "D")
        self.assertEqual(calculator.get_grade(39.9), "F")

    def test_status(self):
        self.assertEqual(calculator.get_status(self.pass_student), "Pass")
        self.assertEqual(calculator.get_status(self.fail_student), "Fail")

    def test_topper(self):
        students = [self.pass_student, self.fail_student]
        self.assertEqual(calculator.get_topper(students).name, "Asha")

    def test_subject_averages(self):
        students = [self.pass_student, self.fail_student]
        result = calculator.subject_averages(students, ["Science"])
        self.assertEqual(result["Science"], 55)


if __name__ == "__main__":
    unittest.main()