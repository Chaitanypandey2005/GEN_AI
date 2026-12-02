# -----------------------------------
# PROJECT: EMPLOYEE DATA ANALYSIS
# -----------------------------------

# Step 1: Import Pandas Library
import pandas as pd

# Step 2: Create Employee Data
data = {
    "Name": ["Rahul", "Amit", "Priya", "Neha", "Rohit"],
    "Age": [25, 28, 24, 30, 27],
    "Department": ["IT", "HR", "IT", "Sales", "HR"],
    "Salary": [35000, 45000, 40000, 50000, 30000]
}

# Step 3: Convert Data into DataFrame
df = pd.DataFrame(data)

# Step 4: Display Complete Data
print("\n--- Employee Data ---")
print(df)

# Step 5: Display First 5 Rows
print("\n--- First 5 Rows ---")
print(df.head())

# Step 6: Check Total Employees
print("\nTotal Employees:")
print(df["Name"].count())

# Step 7: Calculate Total Salary
print("\nTotal Salary:")
print(df["Salary"].sum())