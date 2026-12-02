# Student Grade Analyzer

A menu-driven Python application that analyzes student marks, assigns grades, and generates performance reports with persistent storage.

## Features
- Add and delete students with input validation (0-100)
- Total, average, grade (A-F) and Pass/Fail status
- Class topper, class average and pass rate
- Subject-wise average, highest and lowest scorer
- Data saved automatically in JSON
- Export report to CSV
- Unit tests for all calculation logic

## Tech Stack
Python 3.9+ (standard library only, no external dependencies)

## Project Structure
```
student-grade-analyzer/
├── grade_analyzer/
│   ├── config.py       # Subjects, pass mark, grade scale
│   ├── models.py       # Student dataclass
│   ├── calculator.py   # Calculation logic
│   ├── storage.py      # JSON save/load, CSV export
│   └── report.py       # Console reports
├── tests/
│   └── test_calculator.py
└── main.py             # Menu-driven CLI
```

## How to Run
```
git clone https://github.com/YOUR_USERNAME/student-grade-analyzer.git
cd student-grade-analyzer
python main.py
```

## Run Tests
```
python -m unittest discover tests
```

## Grading Scale
| Average  | Grade |
|----------|-------|
| 90+      | A     |
| 75-89    | B     |
| 60-74    | C     |
| 40-59    | D     |
| Below 40 | F     |

A student fails if any subject is below 40.

## Sample Output
```
========================================================
Name               Total     Avg  Grade   Status
========================================================
Asha               240.0   80.00      B     Pass
Ravi               190.0   63.33      C     Fail
========================================================
Topper        : Asha
Class average : 71.67
Pass rate     : 1/2 (50%)
```

## Future Improvements
- GUI using Tkinter
- Custom subjects at runtime
- Charts using matplotlib

## Author
Nabila Ambreen