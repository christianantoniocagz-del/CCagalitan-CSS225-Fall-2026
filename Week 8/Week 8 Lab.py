
# ==========================================
# Problem 1 - Check if Two Inputs Are Equal
# ==========================================

def checkEqual():
    #Get two inputs from the user
    num1 = input("Enter the first value: ")
    num2 = input("Enter the second value: ")

    #Check if the two inputs are equal
    if num1 == num2:
        print("The values are equal.")
    else:
        print("The values are not equal.")


#Call the function
checkEqual()


# ==========================================
# Problem 2 - Check the Sum Against 10
# ==========================================

def checkSum():
    #Get two numbers from the user
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    #Add the two numbers together
    total = num1 + num2

    #Check the sum against 10
    if total > 10:
        print("The sum is greater than 10.")
    elif total < 10:
        print("The sum is less than 10.")
    else:
        print("The sum is equal to 10.")


#Call the function
checkSum()


# ==========================================
# Problem 3 - Check if 5 Is in a List
# ==========================================

def checkList(numbers):
    #Check if the number 5 is inside the list
    if 5 in numbers:
        print("The value 5 is in the list.")
    else:
        print("The value 5 is not in the list.")


#Create a list of numbers
myList = [1, 3, 5, 7, 9]

#Call the function and pass the list
checkList(myList)


# ==========================================
# Problem 4 - Check for a Leap Year
# ==========================================

def checkLeapYear(year):
    #Check if the year is divisible by 400
    if year % 400 == 0:
        return True

    #Check if the year is divisible by 100
    elif year % 100 == 0:
        return False

    #Check if the year is divisible by 4
    elif year % 4 == 0:
        return True

    #If none of the conditions are met, it is not a leap year
    else:
        return False


#Get a year from the user
year = int(input("Enter a year: "))

#Call the function and display the result
print(checkLeapYear(year))


# ==========================================
# Problem 5 - Game Character Task Checker
# ==========================================

#Create the character class
class character:
    def __init__(self, nickname, weapons, weaknesses):
        self.nickname = nickname
        self.weapons = weapons
        self.weaknesses = weaknesses

    #Return the character's nickname
    def get_model(self):
        return self.nickname

    #Return the character's weapons
    def get_year(self):
        return self.weapons

    #Return the character's weaknesses
    def get_color(self):
        return self.weaknesses

    #Return the character's entire profile
    def profile(self):
        return self.nickname, self.weapons, self.weaknesses


#Create the player character
player1 = character('', '', '')

#Assign the character's information
player1.nickname = 'Dragon Slayer'
player1.weapons = ['pan', 'paper', 'idea', 'rope', 'groceries']
player1.weaknesses = ['slow']


#Display the character's inventory
print("\nCharacter:", player1.nickname)

for item in player1.weapons:
    print("Item:", item)

for debuff in player1.weaknesses:
    print("Debuff:", debuff)


#Documentation for all() and any()

#all() - Checks if every item in a list meets a condition.
#Returns True only if all items pass the check.
#If even one item fails, it returns False.

#any() - Checks if at least one item in a list meets a condition.
#Returns True if at least one item passes the check.
#If none of the items pass, it returns False.


#Task 1 - Climb a mountain
def climbMountain(player):
    #List the items and debuffs required for this task
    neededItems = ['rope', 'coat', 'first aid kit']
    neededDebuffs = ['slow']

    #all() checks if the player has EVERY required item.
    #any() checks if the player has AT LEAST ONE forbidden debuff.
    #not makes sure the player does not have any forbidden debuffs.
    if all(item in player.weapons for item in neededItems) and not any(debuff in player.weaknesses for debuff in neededDebuffs):
        print("You can climb the mountain!")
    else:
        print("You cannot climb the mountain.")


#Task 2 - Cook a meal
def cookMeal(player):
    #List the items and debuffs required for this task
    neededItems = ['pan', 'groceries']
    neededDebuffs = ['small']

    #Check if the player has all the required items
    #Also check that the player has none of the forbidden debuffs
    if all(item in player.weapons for item in neededItems) and not any(debuff in player.weaknesses for debuff in neededDebuffs):
        print("You can cook a meal!")
    else:
        print("You cannot cook a meal.")


#Task 3 - Write a book
def writeBook(player):
    #List the items and debuffs required for this task
    neededItems = ['pen', 'paper', 'idea']
    neededDebuffs = ['confusion']

    #Check if the player has all the required items
    #Also check that the player has none of the forbidden debuffs
    if all(item in player.weapons for item in neededItems) and not any(debuff in player.weaknesses for debuff in neededDebuffs):
        print("You can write a book!")
    else:
        print("You cannot write a book.")


#Call each function and check the character's abilities
print("\n--- Task Results ---")

climbMountain(player1)
cookMeal(player1)
writeBook(player1)
