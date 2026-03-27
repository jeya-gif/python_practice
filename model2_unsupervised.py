from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Input data (no output labels)
X = [[1, 2], [2, 3], [3, 4], [8, 7], [9, 8], [10, 9]]

# Create model
model = KMeans(n_clusters=2)

# Train model
model.fit(X)

# Get cluster predictions
y_pred = model.labels_

# Plot data
x_vals = [i[0] for i in X]
y_vals = [i[1] for i in X]

plt.scatter(x_vals, y_vals, c=y_pred)

plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("K-Means Clustering")

plt.show()
