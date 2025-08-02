# ----------------------------
# 📦 Imports
# ----------------------------
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ----------------------------
# 1️⃣ Data Handling with NumPy & Pandas
# ----------------------------

print("----- Data Handling -----")

# NumPy: Create and manipulate arrays
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("NumPy Array:\n", arr)
print("Array Mean:", np.mean(arr))

# Pandas: Create a DataFrame
data = {
    'Name': ['Ali', 'Sara', 'Ahmed', 'Sara', None],
    'Age': [25, 30, 22, np.nan, 28],
    'Department': ['IT', 'HR', 'Finance', 'HR', 'IT'],
    'Salary': ['50000', '60000', 'Not Disclosed', '60000', '55000']
}
df = pd.DataFrame(data)
print("\nPandas DataFrame:\n", df)

# ----------------------------
# 2️⃣ Data Cleaning & Manipulation
# ----------------------------

print("\n----- Data Cleaning & Manipulation -----")

# Handling missing values
df['Name'].fillna('Unknown', inplace=True)
df['Age'].fillna(df['Age'].mean(), inplace=True)

# Converting Salary to numeric (handle "Not Disclosed")
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
df['Salary'].fillna(df['Salary'].mean(), inplace=True)

# Remove duplicates (if any)
df = df.drop_duplicates()

# Add a new column: Bonus = 10% of Salary
df['Bonus'] = df['Salary'] * 0.10

# Group by Department
avg_salary = df.groupby('Department')['Salary'].mean()
print("\nAverage Salary by Department:\n", avg_salary)

# Filter: Employees with Salary > 55000
high_salary = df[df['Salary'] > 55000]
print("\nEmployees with High Salary:\n", high_salary)

# ----------------------------
# 3️⃣ Visualization
# ----------------------------

print("\n----- Visualization -----")

# ✅ Matplotlib: Bar plot of average salary
plt.figure(figsize=(6, 4))
avg_salary.plot(kind='bar', color='skyblue')
plt.title("Average Salary by Department (Matplotlib)")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.show()

# ✅ Seaborn: Boxplot of Salary by Department
plt.figure(figsize=(6, 4))
sns.boxplot(x='Department', y='Salary', data=df, palette='pastel')
plt.title("Salary Distribution by Department (Seaborn)")
plt.tight_layout()
plt.show()

# ✅ Plotly: Interactive scatter plot
fig = px.scatter(df, x='Age', y='Salary', color='Department',
                 size='Bonus', hover_name='Name',
                 title="Interactive Salary Plot by Age (Plotly)")
fig.show()
