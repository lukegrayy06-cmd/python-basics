#class is aa blue print for creating objects
#object-is an uinsance of class
class Employee:
    # constructor
    # runs automatically when an object is created
    def __init__(self,name,salary,department,age):
        self.name=name
        self.salary=salary
        self.department=department
        self.age=age

        # returns a readable string when you print object
    def __str__(self):
            return f"The employee name : {self.name} age : {self.age}  department : {self.department}"
    #returns annual salary
    def annual_salary(self):
        return f"{self.salary *12}"
    #returns fullname
    def name(self):
        return f"{self.name}"
# create an object
emp1=Employee("Kamau",18000,"PYTHON",24)
#another
emp2=Employee("Grayy", 15000,"Secretary", 25)
#Acess the attribute
print(emp1.annual_salary)
print(emp1.department)
print(emp1.age)
#printing object
print(emp1)
#calling annual salary
print(emp1.salary)
print(emp1.department)
print(emp1.annual_salary())
print(f"{emp1.name} salary is {emp1.annual_salary()} age is {emp1.age}")
#printing object2
print(emp2)
#calling the annual salary
print(emp2.annual_salary())
print(f"{emp2.annual_salary()} salary is {emp2.salary} age is {emp2.age}")
#calling the fullname
print(emp1.name)
print(emp2.name)