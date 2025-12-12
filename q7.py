class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
class Car:
    #Creating the Car class with with attributes: make, model, year
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def describe_car(self):
        print(f"{self.year} {self.make} {self.model}")
        #the F-strings is used here to provide a concise and readable way to embed Python expressions inside a string for interpolation and formatting
# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020

# Create an instance of the Car class
car1 = Car("Toyota", "Corolla", 2020)

# Call the describe_car method
car1.describe_car()
