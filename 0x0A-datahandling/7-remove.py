# a program to show how we delete a dataset

import pandas as pd

data = {
    "name": ["Lion", "Goat", "Girraf"],
    "recident": ["Forest", "Home", "Bush"],
    "category": ["Wild Animal", "Domestic Animal", "Wild Animal"],
    "age": [23, 15, 29]
}
df = pd.DataFrame(data)
df=df.rename(columns={"recident": "resident"})
print(df.head())

sorted_df = df.sort_values("age", ascending = False)
print(sorted_df.head())

df = df.drop(columns=["category"])
print(df.head())

summary = df["age"].describe()
print(summary)
