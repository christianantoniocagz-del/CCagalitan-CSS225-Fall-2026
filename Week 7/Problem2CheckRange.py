# Christian Antonio Cagalitan
# November 22, 2026
# Problem 2: Write a Python function to check whether a number is in a given range. Use
# range(1,10). Print whether the number is in or not in the range.

# Function to check whether a number is between 1 and 9
def checkRange(number):
    if number in range(1, 10):
        print(number, "is in the range.")
    else:
        print(number, "is not in the range.")


# Ask the user to enter a number
number = int(input("Enter a number: "))

# Call the function to check the number
checkRange(number)