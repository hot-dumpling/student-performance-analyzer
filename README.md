# Student Performance Analyzer

A beginner-friendly Python project that analyzes student academic performance using **NumPy, Pandas, and Matplotlib**.

## Features
- Loads student records from a CSV dataset.
- Displays the dataset and checks for missing values.
- Handles missing subject marks using the subject-wise class average.
- Calculates each student's total and average marks.
- Assigns grades (A+ to F) and a basic result status.
- Displays subject-wise averages and class performance insights.
- Generates charts and saves a detailed CSV report.

## Project files
- `student_performance.py` — main Python program.
- `students.csv` — sample student dataset (includes a few missing marks for demonstration).
- `requirements.txt` — required Python libraries.
- `output/` — generated charts and report after running the program.

## Requirements
Python 3.9 or newer is recommended.

Install the libraries:
```bash
python -m pip install -r requirements.txt
```

## How to run
Open a terminal in this project folder and run:
```bash
python student_performance.py
```

The program prints the analysis in the terminal and creates an `output` folder containing:
- `subject_averages.png`
- `student_averages.png`
- `grade_distribution.png`
- `student_performance_report.csv`

## Grade criteria
| Average marks | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

The pass status checks whether the student has at least 35 marks in every subject. These are sample project rules and can be changed to match an institution's grading policy.

## Technologies used
- Python
- NumPy
- Pandas
- Matplotlib
