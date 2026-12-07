# Christian Antonio Cagalitan
# November 22, 2026
# Problem 3: Write a Python function to multiply all the numbers in a list. Use list [5, 2, 7,
#-1].

# Function to multiply all numbers in a list
def multiplyList(numbers):
    result = 1

    # Multiply each number in the list by the previous result
    for number in numbers:
        result = result * number

    return result


# Create the list of numbers
myList = [5, 2, 7, -1]

# Call the function and display the result
answer = multiplyList(myList)
print("The product of the list is:", answer)
