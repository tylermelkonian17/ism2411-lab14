# Reflection:

# 1: Filling missing values feels most ambiguous because it requires a decision about what value to use. The mean is a reasonable estimate when only a few numeric values are missing, but it may not be appropriate if many values are missing or if the data is skewed. In such cases, other imputation methods or domain knowledge may be needed to make an informed decision.
# 2: I think my comments explain most of my steps and decisions, but I could improve by providing more context about why certain cleaning steps are necessary. For example, explaining why we drop rows with missing essential identifiers or why we remove placeholder quantities would help others understand the rationale behind these choices.
# 3: After running describe(), I noticed that the maximum revenue value was unusually high. This could indicate a large bulk order or a possible data entry mistake. I would investigate this further by checking the corresponding order details to determine if it is valid or if it needs correction.

# Exercise 1:

import pandas as pd

# Load the messy sales CSV file
df = pd.read_csv("Documents/ism2411/unit4/data3/messy_sales.csv")

# Display information about the dataset
print("Dataset Information:")
df.info()

# Display the number of missing values in each column
print("\nMissing Values:")
print(df.isnull().sum())

# Data quality observations:
# 1. Check for columns with missing values using isnull().sum().
# 2. Check whether numeric columns have incorrect data types, such as object instead of float.
# 3. Check whether columns contain inconsistent or unexpected values.

# Exercise 2:

df.columns = df.columns.str.lower().str.replace(" ", "_")

# Print updated column names
print("Updated column names:")
print(df.columns.tolist())

# Exercise 3:

# Print the original shape before cleaning
print("Shape before cleaning:", df.shape)

# Fill missing numeric values with the mean of their columns
# The mean is a reasonable estimate when only a few numeric values are missing.
numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

# Drop rows missing essential identifiers
# Without an order ID or order date, these records may be difficult to identify or track.
df = df.dropna(subset=["order_id", "order_date"])

# Print the shape after cleaning
print("Shape after cleaning:", df.shape)

# Exercise 4:

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Count dates that became NaT
nat_count = df["order_date"].isna().sum()
print("Dates converted to NaT:", nat_count)


# Convert unit_price to float after removing $ commas and parentheses
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace(r"^\((.*)\)$", r"-\1", regex=True)
    .astype(float)
)

# Convert quantity_sold to integer
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

# Print data types to confirm
print("\nUpdated data types:")
print(df.dtypes)

# Exercise 5:

# Count duplicate rows
duplicate_count = df.duplicated().sum()

print("Number of duplicate rows:", duplicate_count)

# Print shape before removing duplicates
print("Shape before removing duplicates:", df.shape)

# Remove duplicate rows if they exist
if duplicate_count > 0:
    df = df.drop_duplicates()

# Print shape after removing duplicates
print("Shape after removing duplicates:", df.shape)

# Exercise 6:

# Display summary statistics
print("Summary statistics:")
print(df.describe())

# Suspicious statistics and business explanations:
# 1. Negative revenue may look suspicious, but it represents customer returns.
#    This is real money refunded to customers, so these rows should stay.
# 2. An unusually high maximum revenue could represent a large bulk order
#    or a possible data entry mistake that should be investigated.

# Remove rows where quantity_sold equals 9999
# This value is a placeholder entered by mistake, not a real customer order.
df = df[df["quantity_sold"] != 9999]

# Print the updated shape
print("\nShape after removing placeholder quantities:")
print(df.shape)

# Exercise 7: 

# Export cleaned data to a new CSV file
df.to_csv("Documents/ism2411/unit4/data3/clean_sales.csv", index=False)

print("Cleaned sales data saved successfully!")

# Reload the CSV file normally
df_check = pd.read_csv("Documents/ism2411/unit4/data3/clean_sales.csv")

# Check the data types
print("\nData types without parse_dates:")
df_check.info()

# Reload the CSV while recognizing order_date as a date
df_check = pd.read_csv(
    "Documents/ism2411/unit4/data3/clean_sales.csv",
    parse_dates=["order_date"]
)

# Check the data types again
print("\nData types with parse_dates:")
df_check.info()
