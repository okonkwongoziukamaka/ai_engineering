# A program to predit the valuse of accuracy, precision, f1-score, recall and confusion matrix

import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score, precision_score, f1_score, confusion_matrix, recall_score


df = pd.read_csv("ml/iris.csv")

print(df.head())
print(df.info())
print(df.shape)
print(df.duplicated().sum())
df = df.drop_duplicates()

X = df[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
y = df["species"]


X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.2,random_state=42)

# create the model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
# predict the model
predict = model.predict(X_test)

score = cross_val_score(model, X, y, cv=cv, scoring="accuracy")

# print the model
print(score)
print(score.mean())
print(score.std())
print(precision_score(y_test, predict, average="macro"))
print(f1_score(y_test, predict, average="macro"))
print(recall_score(y_test, predict, average="macro"))
print(accuracy_score(y_test, predict))
print(confusion_matrix(y_test, predict))

