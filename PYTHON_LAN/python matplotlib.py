# import matplotlib.pyplot as plt
# import numpy as np

# x = [20, 30, 40, 50, 60]
# y = [10, 20, 30, 40, 50]
# plt.bar(x, y)
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.title("Linear Graph", color="red")
# plt.show()


# import matplotlib.pyplot as plt
# import numpy as np

# x = ["Vishal", "Rahul", "Priya", "Neha", "Amit"]
# y = [65, 90, 95, 80, 70]
# plt.pie(y, 
#          labels=x, 
#          autopct="%1.1f%%" )
# plt.title("Pie Chart", color="red")
# plt.show()


# import matplotlib.pyplot as plt
# import numpy as np

# x = np.array([20, 30, 40, 50, 60])
# y = np.array([10, 20, 30, 40, 50])
# plt.plot(x, y, color = "blue", linewidth = 3)
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.title("Linear Graph", color = "red", fontsize = 15, fontweight = "bold", fontname = "arial")
# plt.show()


import matplotlib.pyplot as plt
import numpy as np

x = np.array([50, 30, 90, 70, 60])
y = np.array([40, 20, 80, 60, 10])
plt.hist(y, label = "y-axis", color = "blue", edgecolor = "black", bins = 5)
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("Histogram", color = "yellow", fontname = "arial", fontsize = 15)
plt.show()