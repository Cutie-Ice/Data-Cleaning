import pandas as pd
import numpy as np

data = pd.read_csv(r"C:\Users\DELL\Desktop\python notes\PANDAS\Data_cleaning_with_pandas\data\raw\class_work_2.csv")
df = pd.DataFrame(data)#.set_index('Customer_ID')


#INSPECTION LIST
# print(df.columns)
# print(df.info())
# print(df.dtypes)
# print(df.describe())
# print(df.isnull().sum())
# print(len(df))
# print(df.shape)

# DROPPING CRITICAL MISSING DATAS
df.dropna(subset=['Purchase_Amount'], inplace=True)


#FILLING NON CRITICAL  DATAS

median_df = df['Age'].median()

df['Age'] = df['Age'].fillna(median_df)
df['Age'] = df['Age'].astype('int64')

df['Email'] = df['Email'].fillna('no@email.com')
df['First_Name'] = df['First_Name'].fillna('Unknown')
df['Last_Name'] = df['Last_Name'].fillna('Unknown')

df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'], errors='coerce')
# print(df['Purchase_Date'])

# print(df)
# print(df.dtypes)
print(df.info())
# print(df.isnull().sum())

df.to_csv(r"C:\Users\DELL\Desktop\python notes\PANDAS\Data_cleaning_with_pandas\data\clean\clean_work.csv", index=False)
print("✅Successfully Cleaned and Uploaded!!!")