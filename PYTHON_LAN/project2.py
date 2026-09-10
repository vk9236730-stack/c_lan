print("====Guess number====")

import random

secret = random.randint(1, 10)

while True:
    Guess = (int(input("Guess any number 1 to 10: ")))
    if secret == Guess:
        print("you are right...")
        break
    elif secret < Guess:
        print("Decrees your number...")
    else:
        print("Increes your number...")

# f = open(r"C:\Users\DELL-PC\Desktop\c language\c_lan\PYTHON_LAN\project1.py", "a")
# data = f.write("Hello, World!")
# f.close()
# f = open(r"C:\Users\DELL-PC\Desktop\c language\c_lan\PYTHON_LAN\project1.py", "r")
# print(f.read())
# f.close()

