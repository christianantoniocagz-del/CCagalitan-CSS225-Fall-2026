# Christian Antonio Cagalitan
# November 22, 2026
# Problem 1: Write a function areaOfCircle(r) which returns the area of a circle of radius r.
# Make sure you use the math module in your solution.

import math

# Function to calculate the area of a circle using its radius
def areaOfCircle(r):
    area = math.pi * r ** 2
    return area


# Ask the user to enter the radius of the circle
radius = float(input("Enter the radius of the circle: "))

# Call the function and display the calculated area
result = areaOfCircle(radius)
print("The area of the circle is:", result)