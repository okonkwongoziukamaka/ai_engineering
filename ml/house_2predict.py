# a second program the predict the second price of a house

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

df = pd.DataFrame ({
    "house_sqft": [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3500],
    "bedroom": [2, 3, 3, 4, 4, 5, 5, 6, 6, 7],
    "age_years": [20, 15, 10, 8, 5, 4, 3, 2, 1, 1],
    "price": [150000, 180000, 220000, 280000, 320000, 360000, 400000, 450000, 500000, 600000 ]
})

X = df[["house_sqft", "bedroom", "age_years"]]
y = df["price"]

model = LinearRegression()
model.fit(X,y)

new_house = pd.DataFrame({
    "house_sqft": [3800],
    "bedroom": [8],
    "age_years": [1]
})

predict = model.predict(new_house)
print(predict)