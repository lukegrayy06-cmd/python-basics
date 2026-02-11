class Car:
    def __init__(self,brand,model,color,status,price):
        self.brand = brand
        self.model = model
        self.color = color
        self.status = status
        self.price = price
    def __str__(self):
        return f"The car brand is {self.brand} model is {self.model} color is {self.color} status is {self.status} and price is {self.price}"
car1=Car("BMW","M5","black","Automatic",15000000)
car2=Car("Dodge Demon","SRT DEMON 170","white and black","Automatic",15000000)
print(car1)
print(car2)


