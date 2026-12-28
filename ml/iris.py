# a program that classifies iris flower

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix


df = pd.read_csv("ml/iris.csv")

print(df.head())
print(df.shape)
print(df.info())
print(df.duplicated().sum())

df = df.drop_duplicates()
print(df.shape)

X = df[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
y = df["species"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# create the model
model = LogisticRegression(C=10, max_iter=200)
model.fit(X_train, y_train)

# predict the model
predict = model.predict(X_test)
print(predict)

# print the model
print(y_test)
print(accuracy_score(y_test, predict))
print(confusion_matrix(y_test, predict))
