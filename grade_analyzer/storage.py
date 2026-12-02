"""Saving, loading and exporting data."""

import csv
import json
import os

from . import calculator
from .models import Student


def _ensure_folder(path: str) -> None:
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def save_students(students: list[Student], path: str) -> None:
    _ensure_folder(path)
    with open(path, "w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in students], f, indent=2)


def load_students(path: str) -> list[Student]:
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as f:
            return [Student.from_dict(d) for d in json.load(f)]
    except (json.JSONDecodeError, KeyError):
        print("Warning: data file is corrupted. Starting with an empty list.")
        return []


def export_csv(students: list[Student], subjects: list[str], path: str) -> None:
    _ensure_folder(path)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", *subjects, "Total", "Average", "Grade", "Status"])
        for s in students:
            avg = calculator.calculate_average(s)
            writer.writerow([
                s.name,
                *[s.marks.get(sub, "") for sub in subjects],
                calculator.calculate_total(s),
                round(avg, 2),
                calculator.get_grade(avg),
                calculator.get_status(s),
            ])