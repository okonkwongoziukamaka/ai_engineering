# a program to draw a histogram

import matplotlib.pyplot as plt

# draw a histogram


y = [10,20,30,40,50,60]

plt.hist(y, bins=5)
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.title("Histogram")

# draw a histogram
plt.show()