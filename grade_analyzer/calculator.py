"""Pure calculation logic (no input/output, so it is easy to test)."""

from .config import FAIL_GRADE, GRADE_SCALE, PASS_MARK
from .models import Student


def calculate_total(student: Student) -> float:
    return sum(student.marks.values())


def calculate_average(student: Student) -> float:
    if not student.marks:
        return 0.0
    return calculate_total(student) / len(student.marks)


def get_grade(average: float) -> str:
    for cutoff, grade in GRADE_SCALE:
        if average >= cutoff:
            return grade
    return FAIL_GRADE


def get_status(student: Student) -> str:
    if student.marks and all(m >= PASS_MARK for m in student.marks.values()):
        return "Pass"
    return "Fail"


def get_topper(students: list[Student]):
    return max(students, key=calculate_total) if students else None


def class_average(students: list[Student]) -> float:
    if not students:
        return 0.0
    return sum(calculate_average(s) for s in students) / len(students)


def subject_averages(students: list[Student], subjects: list[str]) -> dict:
    result = {}
    for subject in subjects:
        scores = [s.marks[subject] for s in students if subject in s.marks]
        result[subject] = sum(scores) / len(scores) if scores else 0.0
    return result