# ML
#  HANDLE MISSING VALUES

import numpy as np
import pandas as pd


data = {
    'Name': ['Alice', 'Bob', None, 'David'],
    'Age': [25, np.nan, 30, 40],
    'Salary': [50000, 60000, np.nan, 80000]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)


print("\nNull Values in Dataset:")
print(df.isnull())

print("\nCount of Null Values:")
print(df.isnull().sum())

df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
df['Name'] = df['Name'].fillna('Unknown')
print("\nDataset After Replacing Null Values:")
print(df)