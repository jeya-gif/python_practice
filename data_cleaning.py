import pandas as pd
from sklearn.preprocessing import StandardScaler

# Step 1: Create dataset
data = {
    "Age": [25, 30, None, 35, 40],
    "Salary": [50000, 60000, 55000, None, 65000],
    "Gender": ["Male", "Female", "Female", "Male", None]
}

df = pd.DataFrame(data)

# Step 2: Data Cleaning (handle missing values)
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["Gender"] = df["Gender"].fillna("Male")


# Step 3: Encode categorical data
df["Gender"] = df["Gender"].map({"Male": 0, "Female": 1})

# Step 4: Feature Scaling
scaler = StandardScaler()
df[["Age", "Salary"]] = scaler.fit_transform(df[["Age", "Salary"]])

# Final Output
print(df)
