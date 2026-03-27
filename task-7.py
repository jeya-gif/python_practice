import pandas as pd

# 1️ Load Data
df = pd.read_csv("data2.csv")

print("\nOriginal Info:")
print(df.info())

# 2️ Identify Problems
print("\nNull Values:\n", df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nData Types:\n", df.dtypes)

# 3️ Clean Data

# Remove extra spaces
df["Customer_Name"] = df["Customer_Name"].str.strip()

# Convert numeric columns
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Units_Sold"] = pd.to_numeric(df["Units_Sold"], errors="coerce")
df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

# Convert date
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# 4️ Handle Missing Values (No inplace)
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Units_Sold"] = df["Units_Sold"].fillna(1)
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Rating"] = df["Rating"].fillna(df["Rating"].median())

# Drop rows with missing critical fields
df = df.dropna(subset=["Customer_Name", "Order_Date"])

# 5️ Remove Duplicates
df = df.drop_duplicates()

# 6️ Optional: Convert to Int Safely
df["Age"] = df["Age"].round().astype("Int64")
df["Units_Sold"] = df["Units_Sold"].round().astype("Int64")
df["Rating"] = df["Rating"].round().astype("Int64")

print("\nCleaned Info:")
print(df.info())

print("\nCleaned Data:")
print(df)
print(df["Units_Sold"])