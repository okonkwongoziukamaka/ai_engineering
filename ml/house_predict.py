# a program that predict the price of house

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "size_sqft": [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800],
    "bedrooms": [2, 3, 3, 4, 4, 5, 5, 6],
    "age_years": [20, 15, 10, 8, 5, 4, 3, 2],
    "price": [150000, 180000, 220000, 280000, 320000, 360000, 400000, 450000]
})

X = df[["size_sqft", "bedrooms", "age_years"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

new_house = pd.DataFrame({
    "size_sqft": [2400], 
    "bedrooms": [4],
    "age_years": [5]
})

predict = model.predict(new_house)
print(predict)