import pandas as pd



# Exercise 1: Create DataFrame 
# Create a DataFrame with student records: student_id, name, age, grade for 5 
# students. 
data = pd.read_csv(r'C:\Users\DELL\Desktop\python notes\PANDAS\Data_cleaning_with_pandas\excercises\raw\student_records.csv')
df = pd.DataFrame(data)
print(df)


# Exercise 2: Set Custom Index 
# Set student_id as the index from Exercise 1. 
df = df.set_index('student_id')
print(df)


# Exercise 3: Load and Inspect 
# Load sales_data.csv and: 
sales = pd.read_csv(r'C:\Users\DELL\Desktop\python notes\PANDAS\Data_cleaning_with_pandas\excercises\raw\sales_data.csv')
df_sale = pd.DataFrame(sales)
print(df_sale)

# Display first 10 rows 
first_10_row = df_sale.head(10)
print(first_10_row)


# Show DataFrame shape 
dm_df = df_sale.shape
print(dm_df)

# List column names 
column_df = df_sale.columns
print(column_df)

# Check data types 
print(df_sale.dtypes)

# Exercise 4: Filter Data 
# From sales dataset, filter: 
# All products with price > 400
high_price = df_sale[df_sale['price'] > 400]
print(high_price)

# Stationery category records
stationery_df = df_sale[df_sale['category'] == 'Stationery']
print(stationery_df)

# Quantities between 50-150 
inbtwn_df = (df_sale['quantity'] > 50) & (df_sale['quantity'] < 150)
df_inbtwn_df = df_sale[inbtwn_df]
print(df_inbtwn_df)

# Exercise 5: Complex Filtering 
# Find Stationery products with price < 300 AND quantity > 50.
lo_pr_hi_q = (stationery_df['price'] <300) & (stationery_df['quantity'] > 50)
df_lo_pr_hi_q = stationery_df[lo_pr_hi_q]
print(df_lo_pr_hi_q)
