#module-python file that contains python code, it may have functions,variable
# etc that you want to include in your file
#import the module
import math
import random
import datetime
print(help("modules"))
print(math.sqrt(25))
print(math.pi)
print(math.floor(3.46))
print(math.ceil(3.46))
#generate random int btwn 5-14
print(random.randint(5,14))
#generate random num btwn 0-1
print(random.randrange())
#generate current date and time print and time
print(datetime.datetime.now())
x=datetime.datetime.now()
print(x.year)
print(x.month)
print(x.day)


