import pandas as pd
import numpy as np

# Sample raw data with issues
data = {
    'Name': ['Ali', 'Sara', 'Ahmed', 'Ali', None],
    'Age': [25, np.nan, 22, 25, 28],
    'Gender': ['Male', 'Female', 'Male', 'Male', 'Female'],
    'Salary': ['50000', '60000', 'Not Disclosed', '50000', '55000'],
    'Department': ['HR', 'IT', 'HR', 'HR', None]
}

# Creating a DataFrame
df = pd.DataFrame(data)
print("🔹 Original Data:\n", df)

# ---------------------------------------
# 📌 Data Cleaning
# ---------------------------------------

# 1. Handling missing values
df['Name'].fillna('Unknown', inplace=True)
df['Department'].fillna('General', inplace=True)
df['Age'].fillna(df['Age'].mean(), inplace=True)

# 2. Removing duplicates
df = df.drop_duplicates()

# 3. Correcting data types
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')  # Convert and handle errors as NaN

# 4. Handling incorrect entries (e.g., 'Not Disclosed' in Salary)
df['Salary'].fillna(df['Salary'].mean(), inplace=True)

# 5. Removing unnecessary whitespace (if any)
df['Name'] = df['Name'].str.strip()

print("\n✅ Cleaned Data:\n", df)

# ---------------------------------------
# 📌 Data Manipulation
# ---------------------------------------

# 1. Filtering rows (e.g., Age > 25)
print("\n🔸 Employees older than 25:\n", df[df['Age'] > 25])

# 2. Creating a new column (e.g., Bonus = 10% of Salary)
df['Bonus'] = df['Salary'] * 0.10

# 3. Grouping and summarizing (average salary by department)
print("\n🔸 Average Salary by Department:\n", df.groupby('Department')['Salary'].mean())

# 4. Sorting the data
print("\n🔸 Sorted by Salary:\n", df.sort_values(by='Salary', ascending=False))

# 5. Renaming columns
df.rename(columns={'Name': 'Employee Name', 'Salary': 'Monthly Salary'}, inplace=True)

print("\n✅ Final Manipulated Data:\n", df)
