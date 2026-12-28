# a program to use pandas to read housing file or do an exploratory sata alanysis

import pandas as pd

df = pd.read_csv("0x0A-datahandling/housing.csv")

# print(df.head())
# print(df.shape)
# print(df.info())
# print(df.describe())
# print(df.__len__())
# print(df.columns)
# print(df.dtypes)

dup = df.duplicated().sum()
print(f"duplicate {dup}")

df = df.drop_duplicates()
missing = df.isnull().sum()
print(missing)

