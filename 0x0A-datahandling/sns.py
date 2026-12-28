# a program to plot scattered diagram (chart) 
import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "title": ["Introduction to AI", "RAG System", "Prompt Engineering"],
    "word_count": [1500, 3000, 3500],
    "category": ["Basic", "Advance", "Intermediate"],
    "read_time": [26, 35, 41]
}
df = pd.DataFrame(data)

sns.scatterplot(data=df, x="word_count", y="read_time", hue="category")
plt.show()

