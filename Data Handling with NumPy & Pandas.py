# Importing required libraries
import numpy as np
import pandas as pd

# ---------------------------------------
# 📌 NumPy Examples
# ---------------------------------------

# 1. Creating a NumPy array
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("NumPy Array:\n", arr)

# 2. Array operations
print("Array Shape:", arr.shape)
print("Array Mean:", np.mean(arr))
print("Transposed Array:\n", arr.T)

# 3. Element-wise operations
print("Array + 10:\n", arr + 10)
print("Array Squared:\n", arr ** 2)

# ---------------------------------------
# 📌 Pandas Examples
# ---------------------------------------

# 1. Creating a DataFrame
data = {
    'Name': ['Ali', 'Sara', 'Ahmed', 'Sara'],
    'Age': [25, 30, 22, 30],
    'City': ['Lahore', 'Karachi', 'Islamabad', 'Karachi'],
    'Salary': [50000, 60000, 45000, 60000]
}
df = pd.DataFrame(data)
print("\nPandas DataFrame:\n", df)

# 2. Viewing data
print("\nFirst 2 rows:\n", df.head(2))
print("Column names:", df.columns.tolist())

# 3. Data Filtering
print("\nFilter Age > 25:\n", df[df['Age'] > 25])

# 4. Handling duplicates
df_no_duplicates = df.drop_duplicates()
print("\nAfter Removing Duplicates:\n", df_no_duplicates)

# 5. Adding a new column
df['Tax'] = df['Salary'] * 0.10
print("\nAfter Adding Tax Column:\n", df)

# 6. Grouping and Aggregation
grouped = df.groupby('City')['Salary'].mean()
print("\nAverage Salary by City:\n", grouped)

# 7. Missing data handling
df.loc[1, 'Age'] = np.nan  # Introducing a missing value
print("\nWith Missing Age:\n", df)
df['Age'].fillna(df['Age'].mean(), inplace=True)  # Filling missing value
print("\nAfter Filling Missing Age:\n", df)
