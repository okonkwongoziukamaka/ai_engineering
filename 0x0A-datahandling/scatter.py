# a program that relates two numerical value using scatter plot

import matplotlib.pyplot as plt

import numpy as np
x = np.random.randint(0, 100, 10)
y = np.random.randint(1,60,10)

plt.scatter(x,y)
plt.xlabel("Score")
plt.ylabel("Reading time")
plt.title("Relationship between two variables")

# display the scatter random numbers
plt.show()
