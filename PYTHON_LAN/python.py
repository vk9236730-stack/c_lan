#add two numbers
a = int(input("Enter first Number: "))
b = int(input("Enter Second Number: "))

c = a + b
print(c)
print("_"*40)


# Find number is even or odd
num = int(input("Enter any Number: "))

if(num % 2 == 0):
    print("Even Nmumber")
else:
    print("Odd Number")

print("_"*40)

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

# Create an object
s1 = Student("Anna", "A")
# Print the grade
print(s1.grade)
# Change the grade
s1.grade = "B"
# Print the updated grade
print(s1.grade)
print("_"*40)


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
         return self.width * self.height

# Create an object
r1 = Rectangle(5, 3)
# Print the area
print(r1.area())



class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        print(self.name)

# Create the Dog class (inherits from Animal)
class Dog(Animal):
    def __init__(self, name):
        Animal.__init__(self, name)
# Create a ob
d1 = Dog("Rex")
# Call the speak method
d1.speak()


class Cat:
    def sound(self):
        print("Meow")

# Create the Fox class
class Fox:
    def sound(self):
        print("Wa-pa-pa-pa-pa-pow!")

# Create objects and loop
c1 = Cat()
f1 = Fox()
for x in (c1, f1):
    x.sound()


class ScoreBoard:
    def __init__(self, score):
        self.__score = score
    def get_score(self):
        return self.__score



# Create an object
s1 = ScoreBoard(0)
# Print the score
print(s1.get_score())
 


