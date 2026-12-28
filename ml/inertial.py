# a program to explains inertial, elbo method and clusters

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

inertias = []
df = pd.read_csv("ml/iris.csv")

print(df.head())
print(df.info())
print(df.shape)
print(df.duplicated().sum())
df.drop_duplicates()

X = df[["sepal_length", "sepal_width", "petal_length", "petal_width"]]


#create the model
k_values = range(1,11)

for k in k_values:
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(X)
    inertias.append(model.inertia_)

plt.plot(k_values, inertias, marker="o")
plt.xlabel("number of cluster (k)")
plt.ylabel("inertias")
plt.title("Elbow")
plt.show()




