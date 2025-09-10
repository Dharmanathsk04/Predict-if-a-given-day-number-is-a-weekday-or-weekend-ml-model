
from sklearn.tree import DecisionTreeClassifier
import numpy as np


X = np.array([[1], [2], [3], [4], [5], [6], [7]])
y = np.array([0, 0, 0, 0, 0, 1, 1])


model = DecisionTreeClassifier()
model.fit(X, y)

day = int(input("Enter day number (1=Mon, 7=Sun): "))


prediction = model.predict([[day]])[0]
t
if prediction == 0:
    print(f"Day {day} is a Weekday (Work time 😓)")
else:
    print(f"Day {day} is a Weekend (Relax time 😎)")
