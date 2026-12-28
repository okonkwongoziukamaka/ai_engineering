# a program to draw bar chart

# a program that visualize data

import matplotlib.pyplot as plt

x = ["Computer Sci.", "Philosophy", "Medicine", "Law", "Biochemistry"]
y = [4.5, 4.7, 3.7, 4.1, 3.4]

# draw a bar chart
plt.bar(x,y)
plt.xlabel("The courses")
plt.ylabel("the CGP")
plt.title("students CGP in different courses")

# draw a bar chart
plt.show()