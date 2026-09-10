# print("====Guess number====")

# import random

# secret = random.randint(1, 10)

# while True:
#     Guess = (int(input("Guess any number 1 to 10: ")))
#     if secret == Guess:
#         print("you are right...")
#         break
#     elif secret < Guess:
#         print("Decrees your number...")
#     else:
#         print("Increes your number...")


# f = open("project.py", "r")
# data = f.read()
# print(data)
# f.close()



import matplotlib.pyplot as plt
import numpy as np

x = [20, 30, 40, 50, 60]
y = [10, 20, 30, 40, 50]
plt.bar(x, y)
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("Linear Graph", color="red")
plt.show()