# a program that visualize data (to draw a graph n)

import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,25,18,30,22]

plt.plot(x,y)
plt.xlabel("Training step")
plt.ylabel("Loss")
plt.title("Trainig loss over time")
plt.show()