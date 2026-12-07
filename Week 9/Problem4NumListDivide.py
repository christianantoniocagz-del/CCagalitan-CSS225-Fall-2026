# Christian Antonio Cagalitan
# December 6, 2026
# Problem 4 - Find Numbers Divisible by 10

#Create an empty list to store numbers divisible by 10
tens = []

#Initialize the counter at 0
counter = 0

#Continue looping while the counter is less than 50
while counter < 50:

    #Check if the counter is divisible by 10
    if counter % 10 == 0:

        #Append the counter value to the tens list
        tens.append(counter)

    #Increase the counter by 1
    counter += 1

#Print the completed list
print("Numbers Divisible by 10:", tens)
