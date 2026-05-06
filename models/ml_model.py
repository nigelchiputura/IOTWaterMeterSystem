from sklearn.tree import DecisionTreeClassifier
import numpy as np

X = np.array([
    [7.2, 3.1, 25],
    [6.1, 7.5, 27],
    [7.8, 2.0, 24],
    [5.5, 10.0, 28]
])

y = ["Safe", "Unsafe", "Safe", "Unsafe"]

model = DecisionTreeClassifier()
model.fit(X, y)

def predict(ph, turbidity, temperature):
    return model.predict([[ph, turbidity, temperature]])[0]