
# Main Game Menu

import Chapter1
import Chapter2
import Chapter3
import Chapter4
import Chapter5


def mainMenu():

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Lockpickin or Breakin")
        print("2. Elven Bank Security System")
        print("3. Demonic Rune Puzzle")
        print("4. Elemental Key Forging")
        print("5. Creature Clinic")
        print("6. Exit Game")
        print("===============================")

        userChoice = input("\nChoose a chapter (1-6): ")

        if userChoice == "1":
            print("\nYou are in your workshop, and a dwarf goes in and hands you a box. He wants you to unlock it")
            print("The player looks at the box and sees a dial-style lock. You cast a spell that amplifies the sound within the lock.")
            Chapter1.main()

        elif userChoice == "2":
            print("\nYou are at an Elven bank where they have tasked you with rebooting their magical security system")
            print("The system is infested with bugs and you need to reboot the system to exterminate them")
            Chapter2.main()

        elif userChoice == "3":
            print("\nYou are in the Demon realm where a customer has been locked out of their magic mirror’s security system. ")
            print("You are tasked with “workshop” resetting the mirror by turning it around and opening the runic compartment")
            print("")
            Chapter3.main()

        elif userChoice == "4":
            Chapter4.main()

        elif userChoice == "5":
            Chapter5.main()

        elif userChoice == "6":
            print("\nThanks for playing!")
            break

        else:
            print("\nInvalid choice! Please try again.")


# Starts the main menu
if __name__ == "__main__":
    mainMenu()
