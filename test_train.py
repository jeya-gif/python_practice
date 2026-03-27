# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split

# X = [[1], [2], [3], [4], [5]]
# y = [2, 4, 6, 8, 10]

# # Split data
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# # Train model
# model = LinearRegression()
# model.fit(X_train, y_train)

# # Predict
# y_pred = model.predict(X_test)

# print("Actual:", y_test)
# print("Predicted:", y_pred)


# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression

# # Step 1: Data
# X = [[1], [2], [3], [4], [5]]   # Experience
# y = [20000, 30000, 40000, 50000, 60000]  # Salary

# # Step 2: Split data
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.3, random_state=1
# )

# # Step 3: Train model
# model = LinearRegression()
# model.fit(X_train, y_train)

# # Step 4: Predict
# y_pred = model.predict(X_test)

# # Step 5: Compare
# print("Test Experience:", X_test)
# print("Actual Salary:", y_test)
# print("Predicted Salary:", y_pred)


# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# x = [[1], [2], [3], [4], [5]]
# y = [30, 40, 50, 60, 70]
# x_train, x_test, y_train, y_test = train_test_split( x, y, test_size=0.2, random_state=1)
# model = LinearRegression()
# model.fit(x_train, y_train)
# y_pred = model.predict(x_test)
# print("study hours", x_test)
# print("actual marks", y_test)
# print("predicted marks", y_pred)

# from sklearn.model_selection import train_test_split
# # from sklearn.linear_model import LinearRegression
# # x = [[25], [30], [35], [40], [45]]
# # y = [50000, 60000, 70000, 80000, 90000]
# # x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=45)
# # model = LinearRegression()
# # model.fit(x_train, y_train)
# # y_pred = model.predict(x_test).round(2)
# # print("age", x_test)
# # print("actual salary", y_test)
# # print("predicted salary", y_pred)

# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# x = [[25], [30], [35], [40], [45]]
# y = [50000, 60000, 70000, 80000, 90000]
# x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=1)
# model = LinearRegression()
# model.fit(x_train, y_train)
# y_pred = model.predict(x_test).round(2)
# print("age", x_test)
# print("actual salary", y_test)
# print("predicted salary", y_pred)


