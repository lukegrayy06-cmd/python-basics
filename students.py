#class is aa blue print for creating objects
#object-is an uinsance of class
class Student:
    #constructor
    #runs automatically when an object is created
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course
    def __str__(self):
        return f"The student name : {self.name} age : {self.age}  course : {self.course}"
    def get_email(self):
        return f"{self.name}@emobilis.ac.ke"
#create an object
#object is an insurance of a class
#objectname=classname(values)
student1=Student("Grayy",18,"PYTHON")
student2=Student("Jane",19,"PYTHON")
print(student1.name)
#call our function
print(student1.get_email)