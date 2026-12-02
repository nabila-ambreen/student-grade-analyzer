"""Project-wide settings."""

SUBJECTS = ["Maths", "Science", "English"]
PASS_MARK = 40
MAX_MARKS = 100
DATA_FILE = "data/students.json"
EXPORT_FILE = "data/report.csv"

# (minimum average, grade), checked from top to bottom
GRADE_SCALE = [(90, "A"), (75, "B"), (60, "C"), (40, "D")]
FAIL_GRADE = "F"