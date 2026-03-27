import pandas as pd
from sklearn.preprocessing import StandardScaler

data = {
    "name": ["A", "B", "C", "D", "E"],
    "reply": ["yes", "no", "yes", "no", "yes"],
}
df = pd.DataFrame(data)
df["reply"] = df["reply"].map({"yes" : 1, "no" : 0})
print(df)


import pandas as pd
from sklearn.preprocessing import StandardScaler
data = {
    "name" : ["A", "B", "C", "D", "E"],
    "height" : [5.5, 6.0, 5.8, 5.9, 6.1],
    "weight" : [150, 180, 160, 170, 190]
}
df = pd.DataFrame(data)
sc = StandardScaler()
df[["height", "weight"]] = sc.fit_transform(df[["height", "weight"]]).round(2)
print(df)


import pandas as pd
from sklearn.preprocessing import StandardScaler
data = {
    "name" : ["a", "b", "c", "d", "e"],
    "cities" : ["mumbai", "delhi", "mumbai", "delhi", "pune"]
}
df= pd.DataFrame(data)
df["cities"] = df["cities"].map({"mumbai" : 0, "delhi" : 1, "pune" : 2})
print(df)


import pandas as pd
from sklearn.preprocessing import StandardScaler
data = {
    "name" : ["A", "B", "C", "D", "E"],
    "gender" : ["male", "female", "female", "male", "male"],
    "height" : [5.5, 6.0, 5.8, None, 6.1],
    "weight" : [150, 180, None, 170, 190]  
}
df = pd.DataFrame(data)
df["height"] = df["height"].fillna(df["height"].mean())
df["weight"] = df["weight"].fillna(df["weight"].mean())
#encode categorical data
df["gender"] = df["gender"].map({"male" : 0, "female" : 1})
#feature scaling
# sc = StandardScaler()
# df[["height" , "weight"]] = sc.fit_transform(df[["height", "weight"]]).round(2)
print(df)
