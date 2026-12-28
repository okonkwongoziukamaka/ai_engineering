# a program that uses Random Forest Classifier for prediction

import numpy as py
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score

df = pd.read_csv("ml/iris.csv")

print(df.head())
print(df.info())
print(df.shape)
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.head())

X = df[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
y = df["species"]

X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.2, random_state=42)

#create the model
model = RandomForestClassifier(n_estimators=200, criterion="entropy", max_depth=5, max_features="log2",bootstrap=True, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# predict the model
predict = model.predict(X_test)
print(predict)

importance = model.feature_importances_
print(importance)

#print the model
print(accuracy_score(y_test, predict))
print(precision_score(y_test, predict, average="macro"))
print(f1_score(y_test, predict, average="macro"))
print(recall_score(y_test, predict, average="macro"))
print(confusion_matrix(y_test, predict))






