
import pandas as pd

# Load the dataset
df = pd.read_csv("data/timesheets.csv")

# Display dataset information
print("\n===== TIMESHEET DATASET VALIDATION =====")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

# Check dataset requirements
if len(df) >= 200 and len(df.columns) == 7:
    print("\nSUCCESS: Dataset requirements satisfied!")
else:
    print("\nERROR: Dataset requirements not satisfied!")
