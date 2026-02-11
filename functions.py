#functions-perform a specific task
"""
def functonname():
    block of code
"""
from input import first_name


def demo():
    print("hello world")
#calling the function
demo()
demo()
#another function with parameter
def greetings(name):
    print("hello User",name)
#calling the function
greetings("Grayy")
greetings("Bob")
#a function with multiple parameters
def student(first_name,last_name,age):
    print(f"hello {first_name} {last_name} you are {age} years old")
#calling the function
student("Gracious","Odhiambo",18)
#a function that calculates area of rectangle l*w
def areaofrectangle(l,w):
    area=l*w
    print(f"the area of rectangle with lenght {l} and width {w} is {area}")
#caling the function
areaofrectangle(70,25)
areaofrectangle(15,13)
#a function that calculates area of a circle .a=3.14*r*r
def areaofCircle(radius,pi=3.14):
    area=pi*radius**2
    print(f"the area of circle with radius {radius} is {area}")
#calling the function
areaofCircle(21)
areaofCircle(40)
