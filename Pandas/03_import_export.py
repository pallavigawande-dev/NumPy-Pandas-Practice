"""Practical 7: Importing and exporting CSV and JSON files."""
from pathlib import Path
import pandas as pd

output_dir = Path(__file__).resolve().parent
csv_path = output_dir / "employees_sample.csv"
json_path = output_dir / "employees_sample.json"

df = pd.DataFrame({
    "Employee_ID": [101, 102, 103],
    "Name": ["Amit", "Priya", "Rahul"],
    "Department": ["IT", "HR", "Finance"],
    "Salary": [30000, 35000, 32000],
})

# Export to CSV and JSON
df.to_csv(csv_path, index=False)
df.to_json(json_path, orient="records", indent=4)

# Import the saved files
csv_data = pd.read_csv(csv_path)
json_data = pd.read_json(json_path)

print("Data imported from CSV:\n", csv_data)
print("\nData imported from JSON:\n", json_data)
print(f"\nFiles created:\n{csv_path}\n{json_path}")

# For an Excel file, install openpyxl and use:
# df.to_excel(output_dir / "employees.xlsx", index=False)
# excel_data = pd.read_excel(output_dir / "employees.xlsx")
