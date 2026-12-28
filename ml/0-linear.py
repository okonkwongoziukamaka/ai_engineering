# a program that explains linear regression

from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score 
import numpy as np


X = np.array([[1200], [3400], [890], [2100]])
y = np.array([6, 17, 4, 10])

model = LinearRegression()
model.fit(X,y)

print(model.coef_)
print(model.intercept_)

prediction = model.predict([[1500]])
print(prediction)
# r2 = r2_score(y,prediction)
# print(r2)
