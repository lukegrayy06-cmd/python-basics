"""
try:
    block of code that can cause error
except:
    #code that runs if error happens
"""
try:
    num=int(input("enter the number"))
    print(10/num)
except:
    print("you cannot divide by zero")
#another example
try:
    print(x)
except NameError:
    print("The variable x is not defined")
with open("abcd.txt","r") as x:
    print(x.read())
try:
    with open("abcd.txt","r") as x:
        print(x.read())
except FileNotFoundError:
    print("file not found")
