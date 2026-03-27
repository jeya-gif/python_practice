import pandas as pd
# Create a sample dataset
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "marks": [85, None, 78, None, 88],
}
df = pd.DataFrame(data)
df["marks"] = df["marks"].fillna(df["marks"].mean()).round(2)
print(df)



import pandas as pd
data = {
    "name": ["A", "A", "B", "D", "L", "L"]
}
df = pd.DataFrame(data)
df = df["name"].drop_duplicates()
print(df)


import pandas as pd
data = {
    "name": ["A", "A", "B", "D", "L", "L"],
    "city": ["mumbai", None, "delhi", "delhi", None, "pune"]
}
df = pd.DataFrame(data)
df["city"] = df["city"].fillna("not available")
print(df)


import pandas as pd
data = {
    "name" : ["A", "A", "B", "D", "L", "L"],
    "age" : [25, 30, -5, 35, 40, -56]
}
df = pd.DataFrame(data)
df = df[df["age"] > 0]
print(df)


import pandas as pd
data ={
    "name" : ["A", "B", "C", "D", "E"],
    "salary" : [50000, 60000, None, 45000, 65000]
}
df = pd.DataFrame(data)
df["salary"] = df["salary"].fillna(df["salary"].median())
print(df)