# Arsen Tolobekov , Sezimgul Zhusupova , Aman Osmonov, Christian Antonio| October 13, 2026
# CSS 225 - Module 4 Team Project
# Team members: Add names here before submitting.

# Keep showing the menu until the user chooses 0.
while True:
    print("\n===== FOOD MENU =====")
    print("1. Pizza")
    print("2. Burger")
    print("3. Sushi")
    print("4. Pasta")
    print("5. Salad")
    print("6. Soup")
    print("0. Exit")

    choice = input("Enter your choice (0-6): ").strip()

    if choice == "1":
        print("You selected option 1: Pizza.")
    elif choice == "2":
        print("You selected option 2: Burger.")
    elif choice == "3":
        print("You selected option 3: Sushi.")
    elif choice == "4":
        print("You selected option 4: Pasta.")
    elif choice == "5":
        print("You selected option 5: Salad.")
    elif choice == "6":
        print("You selected option 6: Soup.")
    elif choice == "0": # If user types 0 then program ends
        print("You selected option 0: Exit. Goodbye!") # End message on the screen
        break
    else:
        print("Invalid choice. Please enter a number from 0 to 6.") # If user types anything different than 0-6, therefore program will not break
