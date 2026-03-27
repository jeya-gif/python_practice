from sklearn.cluster import KMeans
import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Marks": [35, 40, 150, 55, 85, 90]
}

df = pd.DataFrame(data)

# Model
model = KMeans(n_clusters=2)

df["Cluster"] = model.fit_predict(df)

print(df)

plt.scatter(df["Marks"], [0]*len(df), c=df["Cluster"])
plt.show()