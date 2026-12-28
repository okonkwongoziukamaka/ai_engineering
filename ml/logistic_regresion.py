# a program that uses logistic regresion to classify

import numpy as np
from sklearn.linear_model import LogisticRegression

X = np.array([[1200], [3400], [890], [2100]])
y = np.array([0,1,0,1]) # 0 = beginner, 1 = expert

model = LogisticRegression()
model.fit(X, y)

predict = model.predict([[1500]])
probability = model.predict_proba([[1500]])
print(predict)
print(probability)
