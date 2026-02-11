#function with return keyword return value

#function that add two numbers
def addTwoNumbers(a,b):
    sum=a+b
    return sum
#calling the function
result=addTwoNumbers(10,20)
print("The sum is",result)
#way two
print(addTwoNumbers(10,20))
#function that multiplies 3 numbers
def multiplyThreeNumbers(a,b,c):
    product=a*b*c
    return product
#calling the function
print("The product is",multiplyThreeNumbers(10,20,30))
#function that checks if a number is even or odd
def check_even_odd(number):
    if number%2==0:
        print("even number")
    else:
        print("odd number")
#calling the function
check_even_odd(10)
check_even_odd(25)
#function that finds maximum of two numbers
def maximum(number1,number2):
    if number1>number2:
        print("the maximum number is ",number1)
    else:
        print("the maximum number is ",number2)
#calling the function
maximum(10,20)