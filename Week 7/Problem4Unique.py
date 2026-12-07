# Christian Antonio Cagalitan
# November 22, 2026
#Problem 4: Write a Python function that takes a list of numbers and returns a new list with
#unique elements of the first list. Use list [1, 3, 3, 3, 6, 2, 3, 5]. Use the append
#function.

# Function to find unique elements in a list
def unique(numbers):
    newList = []

    # Check whether each number is already in the new list
    for number in numbers:
        if number not in newList:

            # Add the number if it is not already in the list
            newList.append(number)

    return newList


# Create the original list of numbers
myList = [1, 3, 3, 3, 6, 2, 3, 5]

# Call the function and display both lists
result = unique(myList)

print("Original list:", myList)
print("Unique elements:", result)
