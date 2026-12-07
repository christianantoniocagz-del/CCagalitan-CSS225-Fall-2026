# Christian Antonio Cagalitan
# November 22, 2026

"""
Problem 6 – Attribute vs. Method
- Attribute: A variable inside a class that stores information about an object. For example, self.model, self.year, and self.color.
- Method: A function inside a class that performs an action or returns information. For example, get_model() and fullspecs().
"""

# Create the car class and define its attributes
class car:

    # Initialize the car with its model, year, color, type, and manufacturer
    def __init__(self, model, year, color, type, manufacturer):
        self.model = model
        self.year = year
        self.color = color
        self.type = type
        self.manufacturer = manufacturer

    # Functions to return the car's individual attributes
    def get_model(self):
        return self.model

    def get_year(self):
        return self.year

    def get_color(self):
        return self.color

    def get_type(self):
        return self.type

    def get_manufacturer(self):
        return self.manufacturer

    # Function to return all the car's specifications
    def fullspecs(self):
        return (self.model + ' ' + str(self.year) + ' ' +
                self.color + ' ' + self.type + ' ' +
                self.manufacturer)


# Create two car objects with their corresponding attributes
car1 = car("Sports", 2012, "Blue", "Coupe", "Ford")
car2 = car("Sedan", 2020, "Black", "Luxury", "BMW")

# Print individual attributes from the car objects
print(car1.get_color())
print(car1.get_model())
print(car2.get_color())
print(car1.get_type())
print(car2.get_manufacturer())

# Print the complete specifications of both cars
print(car1.fullspecs())
print(car2.fullspecs())
