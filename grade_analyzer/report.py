"""Formatted console reports."""

from . import calculator
from .models import Student


def print_report(students: list[Student]) -> None:
    if not students:
        print("\nNo students added yet.")
        return

    line = "=" * 56
    print(f"\n{line}")
    print(f"{'Name':<16}{'Total':>8}{'Avg':>8}{'Grade':>7}{'Status':>9}")
    print(line)

    for s in sorted(students, key=calculator.calculate_total, reverse=True):
        avg = calculator.calculate_average(s)
        print(
            f"{s.name:<16}{calculator.calculate_total(s):>8.1f}{avg:>8.2f}"
            f"{calculator.get_grade(avg):>7}{calculator.get_status(s):>9}"
        )

    print(line)
    passed = sum(1 for s in students if calculator.get_status(s) == "Pass")
    print(f"Topper        : {calculator.get_topper(students).name}")
    print(f"Class average : {calculator.class_average(students):.2f}")
    print(f"Pass rate     : {passed}/{len(students)} ({passed / len(students):.0%})")


def print_subject_stats(students: list[Student], subjects: list[str]) -> None:
    if not students:
        print("\nNo students added yet.")
        return

    averages = calculator.subject_averages(students, subjects)
    print(f"\n{'Subject':<12}{'Average':>9}{'Highest':>20}{'Lowest':>20}")
    print("-" * 61)
    for sub in subjects:
        scored = [s for s in students if sub in s.marks]
        high = max(scored, key=lambda s: s.marks[sub])
        low = min(scored, key=lambda s: s.marks[sub])
        print(
            f"{sub:<12}{averages[sub]:>9.2f}"
            f"{high.name + ' (' + format(high.marks[sub], '.0f') + ')':>20}"
            f"{low.name + ' (' + format(low.marks[sub], '.0f') + ')':>20}"
        )