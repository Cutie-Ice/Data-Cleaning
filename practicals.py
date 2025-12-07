import pandas as pd
import numpy as np

data = {
    'Name': ['  John Doe ', 'Jane Smith', 'John Doe', 'Bob Brown', 'Alice_W'],
    'Join_Date': ['2020-01-01', '01/15/2020', '2020-01-01', 'Not Available', '2023-05-05'],
    'Salary': ['$50,000', '60000', '$50,000', '45000', np.nan],
    'Age': [25, 30, 25, 200, 29]  # Note: Age 200 is an outlier
}

df = pd.DataFrame(data)

df['Name'] = df['Name'].str.strip()
df['Salary'] = df['Salary'].astype(str).str.replace(r'[$,]','', regex=True)
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')


median_val = df['Salary'].median()
df['Salary'] = df['Salary'].fillna(median_val)
print(median_val)