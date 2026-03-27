from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

X = [[1], [2], [2.5], [5], [8]]
y = [2, 4, 6, 8, 10]

model = LinearRegression()
model.fit(X, y)

y_pred = model.predict(X)

plt.scatter(X, y)        # actual data
plt.plot(X, y_pred)      # predicted line

plt.show()
