# a program to also classify iris flowers

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score, recall_score, f1_score

df = pd.read_csv("ml/iris.csv")

print(df.head())
print(df.info())
print(df.shape)
print(df.duplicated().sum())

X = df[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
y = df["species"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# creat the model
model = LogisticRegression(C=5)
model.fit(X_train, y_train)

# predict the model
predict = model.predict(X_test)
print(predict)

# print the model
print(y_test)
print(f1_score(y_test, predict, average="macro"))
print(precision_score(y_test, predict, average="macro"))
print(recall_score(y_test, predict, average="macro"))