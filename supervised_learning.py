# Step 1: Import libraries
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Step 2: Load dataset
digits = datasets.load_digits()

# Step 3: Define input (X) and output (y)
X = digits.data     # Image data (features)
y = digits.target   # Labels (0–9 digits)

# Step 4: Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 5: Create model
model = KNeighborsClassifier(n_neighbors=3)

# Step 6: Train model
model.fit(X_train, y_train)

# Step 7: Predict
y_pred = model.predict(X_test)

# Step 8: Check accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Step 9: Test with one sample
print("Predicted:", model.predict([X_test[20]]))
print("Actual:", y_test[5])
data = {
    "predicted": model.predict(X_test),
    "actual": y_test
}
plt.scatter(data["predicted"], [0]*len(data["predicted"]), c=data["actual"])
plt.show()