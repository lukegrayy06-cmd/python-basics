#if statement
"""
if statement specifies a block of code to be executed if condition is true
if condition:
        block of code to be executed if condition is true
"""
x=20
if x<10:
    print(f"{x} is less than 10")
""" if..else
if condition:
        block of code to be executed if condition is true
else:
        block of code to be executed if condition is false        
"""
#a program that checks if a user is eligible to vote
age=12
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")
#a program that asks user for age and checks if they can drive
user_age=int(input("enter your age"))
if user_age>=18:
    print("you can drive")
else:
    print("you cannot drive")
#a program that asks for a number and checks if
#the number is even or odd .hintevennumber%2==0
num1=int(input("enter the first number"))
num2=int(input("enter the second number"))
if num1>num2:
    print("Greater")
else:
    print("Not Greater")
num=int(input("enter a number to check if even or odd"))
if num%2==0:
    print("even")
else:
    print("odd")
#a program that asks for two numbers and prints the grater number
#a program that gets number from
