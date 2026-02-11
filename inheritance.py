#injeritance a child class inherits attributes and methods form parent
#super/parent
class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def  speak(self):
        return f"Hello"
    def supermethod(self):
        return f"Hello form a method in super class"
#child/sub class
class Dog(Animal):
    def speak(self):
        return "bark now"
    def chrome(self):
        return f"hello from a method in dog class"
#add a class cat that inherits from animal
class Cat(Animal):
    def speak(self):
        return f"meow"
    def chrome(self):
        return f"hello from a method in cat class"
#create a cat object
mycat=Cat("Miles",3)
print(mycat.name)
print(mycat.age)
print(mycat.speak())
#calling a parent method
print(mycat.supermethod())
#overidding method
print(mycat.speak())
#calling our method
print(mycat.chrome())
#create a dog object
mydog=Dog("bob",10)
print(mydog.name)
print(mydog.age)
print(mydog.speak())
#call a parent method
print(mydog.supermethod())
#overidding method
print(mydog.speak())
#calling our own method
print(mydog.chrome())