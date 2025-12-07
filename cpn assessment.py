import pandas as pd
import numpy as np


data = pd.read_csv(r'C:\Users\DELL\Desktop\python notes\PANDAS\Data_cleaning_with_pandas\data\raw\Pakistan_COVID19.csv')
covid_df = pd.DataFrame(data)

# CODE TO DISPLAY DATAFRAME=
print('\n---The Data Frame---')
print(covid_df)


# INSPECTION SECTIONS

# CODE FOR DATA INFORMATION
print('\n--- Data Info ---')
print(covid_df.info())

# TO CHECK DATA DUPLICATES
print('\n--- Checking Duplicates ---')
print(covid_df.duplicated().sum())

# DISPLAY THE HEADINGS
print('\n--- Display the Headings ---')
print(covid_df.columns)


# A SAMPLE OF THE FIRST 5 DATAS
print('\n--- The First 5 Datas ---')
print(covid_df.head())


# A SAMPLE OF THE LAST 5 DATAS
print('\n--- The last 5 Datas ---')
print(covid_df.tail())

#TO CHECK THE SUM OF THE MISSING DATAS IN EACH COLUMNS
print('\n--- Checking missing Datas in each Columns---')
print(covid_df.isna().sum())


#TO CHECK THE DATA SHAPES (DIMENSION)
print('\n--- Checking the dimensions of the Dataframe ---')
print(covid_df.shape)

# CODE FOR STATISTICAL SUMMARY
print('\n--- The Statistical Summary of the Columns ---')
print(covid_df.describe())


# DISPLAY THE DATA TYPES
print('\n--- Display the Data types of each Columns ---')
print(covid_df.dtypes)
