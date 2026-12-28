# A program to use unsupervised learning in determining accuracy, precision, f1-score, recall and confusion matrix

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("ml/iris.csv")

df = df.drop_duplicates()

X = df[["sepal_length", "sepal_width", "petal_length", "petal_width"]]


# create the model

model = KMeans(n_clusters=2, random_state=42, n_init=10)
labels = model.fit_predict(X)
print(labels)

centers = model.cluster_centers_
print(centers)
sns.scatterplot(data=X, x="petal_length", y="petal_width", palette="viridis", s=100)
plt.scatter(centers[:,2], centers[:,3], c="red", marker="x")
plt.legend()
plt.show()