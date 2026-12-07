
# Chapter 1 - Lock Game
import random


# Main Chapter 1 function
def main():

    # Stores the numbers available on the lock dial
    numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

    # Stores the possible physical and magical actions
    physical_Action = ["BARE HANDS", "SLEDGE HAMMER", "TEETH", "SWORD"]

    magical_Action = [
        "froze the lock with ice magic",
        "melted the lock with your fire magic",
        "unlocked the lock with your lock magic"
    ]

    # Stores the current position of the lock dial
    x = 0

    # Randomly generates 3 unique numbers for the correct combination
    combNumb = random.sample(numbers, 3)

    # Stores the 3 numbers selected by the player
    userComb = []

    # Tracks whether the chapter has been completed
    chap1_completed = False

    # Function for attempting to open the lock
    def choice1():

        nonlocal x, chap1_completed

        choice_happening = True

        while choice_happening:

            print("The dial is at ", x)

            # Gets the direction the player wants to turn the dial
            direction = input(
                "Enter direction to turn the dial (Right/Left): "
            ).strip().lower()

            # Checks that the player entered a valid direction
            if direction not in ["right", "left"]:
                print("Invalid direction! Please type 'right' or 'left'.")
                continue

            # Gets the number of jumps the player wants to make
            try:
                count = int(input("How many jumps? "))

                if count <= 0:
                    print("Please enter a number greater than 0.")
                    continue

            except ValueError:
                print("Invalid input! Please enter a whole number.")
                continue

            # Determines whether the dial moves forward or backward
            if direction == "right":
                step = 1
            else:
                step = -1

            # Generates the numbers the dial passes through
            result = []

            for i in range(1, count + 1):

                next_number = x + (step * i)

                # Prevents the dial from moving outside the numbers 0-9
                if next_number < 0 or next_number > 9:
                    print("The lock won't move any further!")
                    break

                result.append(next_number)

            # Prints a sound depending on whether the number is in the combination
            for num in result:

                if num in combNumb:
                    sound = "clack"
                else:
                    sound = "click"

                print(num, sound, end=" ")

            print("\n")

            # Updates the dial position to the last number reached
            if result:

                x = result[-1]

                # Stores the final dial position as one selected digit
                userComb.append(x)

                # Checks the combination after the player selects 3 digits
                if len(userComb) == 3:

                    print("You have inputted 3 digits")

                    if userComb == combNumb:

                        print("The digits ", userComb, " are correct")
                        print("The Lock opens up and you give the opened chest to the customer")
                        print("You win")

                        choice_happening = False
                        chap1_completed = True

                    else:

                        print("The digits ", userComb, " are incorrect")

                        # Resets the dial and player combination
                        x = 0
                        userComb.clear()

                        choice_happening = False

    # Main Chapter 1 game loop
    while not chap1_completed:

        # Displays the available actions
        userChoice = input(
            "Choose action:\n"
            "[ 1 = try to open lock | "
            "2 = try to break the lock | "
            "3 = try to use magic to open lock ]\n"
        )

        # Option 1 - Attempt to open the lock using the dial
        if userChoice == "1":

            choice1()

        # Option 2 - Attempt to physically break the lock
        elif userChoice == "2":

            rNumb = random.randrange(0, 100)
            successNumb = random.randrange(0, 100)

            if rNumb == successNumb:

                print("You broke the lock with your ",
                      random.choice(physical_Action))

                chap1_completed = True

            else:

                print("You could not break the lock with your",
                      random.choice(physical_Action))

        # Option 3 - Attempt to magically open the lock
        elif userChoice == "3":

            rNumb = random.randrange(0, 100)
            successNumb = random.randrange(0, 100)

            if rNumb == successNumb:

                print("You", random.choice(magical_Action))
                chap1_completed = True

            else:

                print("You could not ",
                      random.choice(magical_Action))

        # Hidden developer command for testing
        elif userChoice == "67":

            print("\n===== LOCK DEBUG =====")
            print(f"Correct Combination: {combNumb}")
            print(f"Current Player Combination: {userComb}")
            print(f"Current Dial Position: {x}")
            print("======================")

        else:

            print("Invalid choice! Please enter '1', '2', or '3'. Bozo")


# Runs Chapter 1 only when this file is opened directly
if __name__ == "__main__":
    main()
