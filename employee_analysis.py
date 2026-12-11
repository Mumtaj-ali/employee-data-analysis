"""
Employee Data Analysis Project
Requirements: Python 3 and pandas
Install pandas with: python -m pip install pandas
Run: python employee_analysis.py
"""

from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).with_name("employees.csv")
OUTPUT_FILE = Path(__file__).with_name("high_salary_employees.csv")
SALARY_THRESHOLD = 50000  # Change this value as needed


def load_employee_data(file_path):
    """Read employee records from a CSV file."""
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")
    return pd.read_csv(file_path)


def analyze_data(df):
    """Display the average salary and number of employees in each department."""
    print("\n========== EMPLOYEE DATA ANALYSIS ==========")
    print(f"Total employees: {len(df)}")
    print(f"Average salary: Rs. {df['Salary'].mean():,.2f}")

    print("\nEmployee count by department:")
    print(df["Department"].value_counts().sort_index())


def filter_high_salary(df, threshold):
    """Return employees whose salary is greater than the threshold."""
    return df[df["Salary"] > threshold].sort_values(
        by="Salary", ascending=False
    )


def export_results(df, output_file):
    """Save filtered employee records into a new CSV file."""
    df.to_csv(output_file, index=False)
    print(f"\nFiltered results saved to: {output_file.name}")


def main():
    try:
        employees = load_employee_data(DATA_FILE)

        required_columns = {"EmployeeID", "Name", "Department", "Salary"}
        missing = required_columns.difference(employees.columns)
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

        analyze_data(employees)

        print(f"\nEmployees earning more than Rs. {SALARY_THRESHOLD:,}:")
        high_salary = filter_high_salary(employees, SALARY_THRESHOLD)
        if high_salary.empty:
            print("No employees found above this salary threshold.")
        else:
            print(high_salary[["EmployeeID", "Name", "Department", "Salary"]].to_string(index=False))

        export_results(high_salary, OUTPUT_FILE)

    except (FileNotFoundError, ValueError, KeyError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
