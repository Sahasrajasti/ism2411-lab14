# For me, I htink the missing ID's of the customers feels most ambiguous. Personally, I would want to know whether costomer IDs are needed for the analysis and if they could be recovered another way as I do not want to remove them without needed.
# maybe, i might need more comments explaining my decisions 
# the maximum qunantity sold was much higher than 3 which was the median

print("--- Exercise 1 ---")

import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
print(df.info())
print(df.isnull().sum())
# Load the sales dataset to identify missing values and data quality issues
print("--- Exercise 2 ---")

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())
# Convert column names to lowercase and replace spaces with underscores to make them easier to work with in Python
print("--- Exercise 3 ---")

print("Sape before:", df.shape)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
df = df.dropna(subset=["order_id", "order_date"])
print("Shape after:", df.shape)
print(df.isnull().sum())
# Fill missing quantities with the column mean to avoid losing useful data.
# Remove rows missing order IDs or dates because they are important for tracking orders.

print("--- Exercise 4 ---")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Invalid dates:", df["order_date"].isna().sum())
df["unit_price"] = (
    df["unit_price"]
    .str.replace("$","", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)
# Convert dates to datetime format for easier date analysis.
# Remove dollar signs and commas so prices can be converted to numbers.
# Calculate revenue by multiplying unit price by quantity sold.

print("--- Exercise 5 ---")

print("Duplicates before:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)
# Remove duplicate rows to prevent counting the same sale more than once.
print("--- Exercise 6 ---")

print(df.describe())
df = df[df['quantity_sold'] != 9999]
print("Shape after removing placeholders:", df.shape)
print("Negative revenues:", (df["unit_price"] * df["quantity_sold"] < 0).sum())
# Check summary statistics to identify unusual values.
# Remove quantities of 9999 because they are placeholder values.
# Keep negative revenues because they may represent product returns.
print("--- Exercise 7---")

df.to_csv("data/clean_sales.csv", index=False)
cleaned_df = pd.read_csv("data/clean_sales.csv")
print("Reloaded without parsing dates: ")
cleaned_df.info()
# Save the cleaned dataset as a CSV file.
# Reload the file to verify that it was saved correctly.
# Parse the order dates to confirm they are stored as datetime values.
# Used the help of AI
