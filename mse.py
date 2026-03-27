# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_squared_error

# # Step 1: Sample dataset (House size vs House price)
# X = [[1000], [1500], [2000], [2500], [3000]]   # house size in square feet
# y = [50, 60, 70, 80, 90]                       # house price in lakhs

# # Step 2: Split dataset into training and testing
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # Step 3: Create Linear Regression model
# model = LinearRegression()

# # Step 4: Train the model
# model.fit(X_train, y_train)

# # Step 5: Predict house prices using test data
# y_pred = model.predict(X_test)

# # Step 6: Calculate Mean Squared Error
# mse = mean_squared_error(y_test, y_pred)

# # Step 7: Print results
# print("Actual Values:", y_test)
# print("Predicted Values:", y_pred)
# print("Mean Squared Error (MSE):", mse)


# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_squared_error

# # Step 1: Sample dataset (House size vs House price)
# X = np.array([1000, 1500, 2000, 2500, 3000]).reshape(-1, 1)  # house size in sq.ft
# y = np.array([50, 60, 70, 80, 90])                           # house price in lakhs

# # Step 2: Split dataset into training and testing
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y,
#     test_size=0.2,
#     random_state=42
# )

# # Step 3: Create Linear Regression model
# model = LinearRegression()

# # Step 4: Train the model
# model.fit(X_train, y_train)

# # Step 5: Predict house prices using test data
# y_pred = model.predict(X_test)

# # Step 6: Calculate Mean Squared Error
# mse = mean_squared_error(y_test, y_pred)

# # Step 7: Predict a NEW value (not in training data)
# new_house_size = np.array([[2200]])   # Example: 2200 sq.ft (not in dataset)
# new_predicted_price = model.predict(new_house_size)

# # Step 8: Print results
# print("X_test values:", X_test.flatten())
# print("Actual Values (y_test):", y_test)
# print("Predicted Values (y_pred):", y_pred)
# print("Mean Squared Error (MSE):", mse)

# print("\nNew House Size:", new_house_size[0][0])
# print("Predicted Price for new house size:", new_predicted_price[0], "lakhs")


# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import precision_score, recall_score, mean_squared_error, accuracy_score
# import numpy as np

# # Step 1: Sample dataset
# X = np.array([1, 2, 3, 10, 12, 15, 20, 25]).reshape(-1, 1)
# y = np.array([0, 0, 0, 1, 1, 1, 1, 1])

# # Step 2: Split dataset
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.25, random_state=42
# )

# # Step 3: Create model
# model = LogisticRegression()

# # Step 4: Train model
# model.fit(X_train, y_train)

# # Step 5: Predict on test data (for evaluation)
# y_pred_test = model.predict(X_test)

# # Step 6: Evaluation metrics
# accuracy = accuracy_score(y_test, y_pred_test)
# precision = precision_score(y_test, y_pred_test)
# recall = recall_score(y_test, y_pred_test)
# mse = mean_squared_error(y_test, y_pred_test)

# # Step 7: Print evaluation results
# print("X_test:", X_test.flatten())
# print("Actual Labels (y_test):", y_test)
# print("Predicted Labels (y_pred_test):", y_pred_test)

# print("\nAccuracy:", accuracy)
# print("Precision:", precision)
# print("Recall:", recall)
# print("MSE:", mse)

# # Step 8: Predict a new unseen email
# www = np.array([[17]])
# new_pred = model.predict(www)

# print("\nNew Email Spam Words:", www[0][0])
# print("Prediction for new email (0=Not Spam, 1=Spam):", new_pred[0])


#---------------------------------------------------
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score

df = pd.read_csv("test.csv")

x = df[["age", "salary"]]
y = df["purchased"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=23)

model = LogisticRegression()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)

accuracy = accuracy_score(y_test, y_pred)
pression = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
print(df.head())
print(y_pred)
print("Accuracy:", accuracy)
print("Precision:", pression)
print("Recall:", recall)

new_data = np.array([[42, 50000]])
new_pred = model.predict(new_data)

print("Prediction for new data:", new_pred[0])



#----------------------------------------------
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("student_scores.csv")

# Split features and target
X = df[["Study_Hours", "Attendance", "Sleep_Hours", "Previous_Score"]]
y = df["Final_Score"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

# Evaluate model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Squared Error (MSE):", mse)
print("R2 Score:", r2)

# Predict new student score (Unseen input)
new_student = np.array([[6, 85, 7, 60]])  
predicted_score = model.predict(new_student)

print("\nNew Student Details: StudyHours=6, Attendance=85, Sleep=7, PreviousScore=60")
print("Predicted Final Score:", predicted_score[0])
