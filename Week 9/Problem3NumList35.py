# Christian Antonio Cagalitan
# December 6, 2026
# Problem 3 - Add Numbers Until the Sum Is Greater Than 100

#Create an empty list to store the numbers
numbers = []

#Initialize the total at 0
total = 0

#Continue asking for numbers while the total is 100 or less
while total <= 100:

    #Ask the user to enter a number
    userInput = int(input("Enter a number: "))

    #Add the entered number to the list
    numbers.append(userInput)

    #Add the entered number to the running total
    total += userInput

    #Display the current total
    print("Current Sum:", total)

#Print the completed list and final sum
print("Number List:", numbers)
print("Final Sum:", total)
