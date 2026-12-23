"""
Student Performance Analyzer
A beginner-friendly Python project using NumPy, Pandas, and Matplotlib.
Run: python student_performance.py
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "students.csv"
OUTPUT_DIR = PROJECT_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

SUBJECTS = ["Math", "Science", "English"]


def load_data(file_path):
    """Load student records and report missing values."""
    df = pd.read_csv(file_path)

    required_columns = ["Student_ID", "Name"] + SUBJECTS
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise ValueError(f"CSV is missing required columns: {missing_columns}")

    print("\n--- Dataset Preview ---")
    print(df.head())

    print("\n--- Missing Values Before Cleaning ---")
    print(df.isnull().sum())

    # Convert marks to numeric values; invalid entries become missing values.
    for subject in SUBJECTS:
        df[subject] = pd.to_numeric(df[subject], errors="coerce")

    # Fill missing subject marks with that subject's class average.
    for subject in SUBJECTS:
        subject_average = df[subject].mean()
        if pd.isna(subject_average):
            subject_average = 0
        df[subject] = df[subject].fillna(subject_average).clip(0, 100)

    print("\n--- Missing Values After Cleaning ---")
    print(df.isnull().sum())
    return df


def assign_grade(average):
    """Assign a grade based on the student's average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_performance(df):
    """Calculate total, average, grade, and performance status."""
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Average"] = np.round(df[SUBJECTS].mean(axis=1), 2)
    df["Grade"] = df["Average"].apply(assign_grade)
    df["Result"] = np.where(df[SUBJECTS].ge(35).all(axis=1), "Pass", "Needs Improvement")

    print("\n--- Student Performance Report ---")
    print(df[["Student_ID", "Name", "Total", "Average", "Grade", "Result"]].to_string(index=False))

    print("\n--- Subject-wise Class Averages ---")
    print(df[SUBJECTS].mean().round(2))

    print("\n--- Overall Insights ---")
    print(f"Number of students: {len(df)}")
    print(f"Class average: {df['Average'].mean():.2f}")
    print(f"Highest student average: {df['Average'].max():.2f}")
    print(f"Lowest student average: {df['Average'].min():.2f}")
    print(f"Students passing all subjects: {(df['Result'] == 'Pass').sum()}")
    print(f"Students needing improvement: {(df['Result'] == 'Needs Improvement').sum()}")

    return df


def create_charts(df):
    """Create and save charts for the report."""
    # Chart 1: Average marks by subject
    subject_averages = df[SUBJECTS].mean()
    plt.figure(figsize=(8, 5))
    subject_averages.plot(kind="bar")
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_averages.png")
    plt.close()

    # Chart 2: Each student's overall average
    plt.figure(figsize=(9, 5))
    plt.bar(df["Name"], df["Average"])
    plt.title("Overall Average by Student")
    plt.xlabel("Student")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "student_averages.png")
    plt.close()

    # Chart 3: Grade distribution
    grade_counts = df["Grade"].value_counts().reindex(
        ["A+", "A", "B", "C", "D", "F"], fill_value=0
    )
    plt.figure(figsize=(7, 5))
    grade_counts.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Grade Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "grade_distribution.png")
    plt.close()

    print(f"\nCharts saved in: {OUTPUT_DIR}")


def main():
    print("=" * 55)
    print("             STUDENT PERFORMANCE ANALYZER")
    print("=" * 55)

    try:
        student_data = load_data(DATA_FILE)
        result = analyze_performance(student_data)
        create_charts(result)

        report_file = OUTPUT_DIR / "student_performance_report.csv"
        result.to_csv(report_file, index=False)
        print(f"\nDetailed report saved to: {report_file}")
        print("\nAnalysis completed successfully!")
    except FileNotFoundError:
        print(f"Dataset not found: {DATA_FILE}")
        print("Keep students.csv in the same folder as this Python file.")
    except Exception as error:
        print(f"An error occurred: {error}")


if __name__ == "__main__":
    main()
