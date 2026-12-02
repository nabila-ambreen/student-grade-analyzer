"""Student Grade Analyzer - entry point."""

from grade_analyzer import config, report, storage
from grade_analyzer.models import Student


def read_name(students: list[Student]) -> str:
    existing = {s.name.lower() for s in students}
    while True:
        name = input("  Name: ").strip()
        if not name:
            print("  Name cannot be empty.")
        elif name.lower() in existing:
            print("  This student already exists.")
        else:
            return name


def read_marks(subject: str) -> float:
    while True:
        try:
            value = float(input(f"  {subject} (0-{config.MAX_MARKS}): "))
            if 0 <= value <= config.MAX_MARKS:
                return value
            print(f"  Marks must be between 0 and {config.MAX_MARKS}.")
        except ValueError:
            print("  Please enter a valid number.")


def add_student(students: list[Student]) -> None:
    print("\nAdd student")
    name = read_name(students)
    marks = {subject: read_marks(subject) for subject in config.SUBJECTS}
    students.append(Student(name, marks))
    storage.save_students(students, config.DATA_FILE)
    print(f"  Added {name}.")


def delete_student(students: list[Student]) -> None:
    name = input("\nName to delete: ").strip().lower()
    for s in students:
        if s.name.lower() == name:
            students.remove(s)
            storage.save_students(students, config.DATA_FILE)
            print(f"  Deleted {s.name}.")
            return
    print("  Student not found.")


MENU = """
===== Student Grade Analyzer =====
1. Add student
2. View report
3. Subject statistics
4. Delete student
5. Export to CSV
6. Exit
"""


def main() -> None:
    students = storage.load_students(config.DATA_FILE)
    print(f"Loaded {len(students)} student(s).")

    while True:
        print(MENU)
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            report.print_report(students)
        elif choice == "3":
            report.print_subject_stats(students, config.SUBJECTS)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            storage.export_csv(students, config.SUBJECTS, config.EXPORT_FILE)
            print(f"  Exported to {config.EXPORT_FILE}")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    main()