# ----------------------------
# 📦 Imports
# ----------------------------
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import pandas as pd

# ----------------------------
# 📄 Sample Data
# ----------------------------
data = {
    'Department': ['HR', 'IT', 'Finance', 'HR', 'IT', 'Finance', 'HR'],
    'Employee': ['Ali', 'Sara', 'Ahmed', 'Zara', 'Tariq', 'Usman', 'Ayesha'],
    'Age': [25, 30, 22, 28, 26, 31, 29],
    'Salary': [50000, 60000, 45000, 55000, 52000, 63000, 57000]
}
df = pd.DataFrame(data)

# ----------------------------
# 1️⃣ Matplotlib Example
# ----------------------------
# Bar chart: Average salary by department
plt.figure(figsize=(6, 4))
avg_salary = df.groupby('Department')['Salary'].mean()
avg_salary.plot(kind='bar', color='lightblue')
plt.title("Average Salary by Department (Matplotlib)")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.show()

# ----------------------------
# 2️⃣ Seaborn Example
# ----------------------------
# Boxplot: Salary distribution by department
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x='Department', y='Salary', palette='Set2')
plt.title("Salary Distribution by Department (Seaborn)")
plt.tight_layout()
plt.show()

# Pairplot: Relationship between numerical features
sns.pairplot(df[['Age', 'Salary']], kind='scatter', diag_kind='kde')
plt.suptitle("Age vs Salary (Seaborn Pairplot)", y=1.02)
plt.show()

# ----------------------------
# 3️⃣ Plotly Example
# ----------------------------
# Interactive scatter plot: Salary vs Age
fig = px.scatter(df, x='Age', y='Salary', color='Department', hover_name='Employee',
                 size='Salary', title="Interactive Scatter Plot (Plotly)")
fig.show()
