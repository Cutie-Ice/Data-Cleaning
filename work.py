import pandas as pd
import numpy as np


data = {'City': ['NY', 'LA', 'NY', 'LA', 'NY'],
        'Product': ['A', 'B', 'A', 'A', 'B'],
        'Sales': [100, 150, 120, 90, 110]}

df = pd.DataFrame(data)
calc_mean = df.groupby('City')['Product'].nunique()
suming = df.groupby(['City', 'Product'])['Sales'].sum()
# print(df)
# print(calc_mean)
# print(suming)

customers = pd.DataFrame({'CustomerID': [1, 2, 3, 4], 
                          'Name': ['Alice', 'Bob', 'Charlie', 'David']})
orders = pd.DataFrame({'OrderID': [101, 102, 103], 
                       'CustomerID': [1, 3, 5], # Note: CustomerID 5 is missing from 'customers'
                       'Amount': [50, 75, 20]})
merge_inner = pd.merge(customers, orders, on='CustomerID', how='inner')

merge_left = pd.merge(customers, orders, on='CustomerID', how='left')
merge_right = pd.merge(customers, orders, on='CustomerID', how='right')
merge_outer = pd.merge(customers, orders, on='CustomerID', how='outer')
# merge_cross = pd.merge(customers, orders, on='CustomerID', how='cross')
# print(merge_right)
# print(merge_left)
# print(merge_outer)

# print(merge_inner)
df1 = pd.DataFrame({'A': [1, 2]}, index=['k1', 'k2'])
df2 = pd.DataFrame({'B': [3, 4]}, index=['k1', 'k3'])

# Join df2 onto df1 using their indices (left join by default)
joined_df = df1.join(df2, how='right')
# Result will have 'k1' (A=1, B=3) and 'k2' (A=2, B=NaN)
print(joined_df)