
# Chapter 4 - Elemental Key Forging
import random
import textwrap  # Imports the textwrap module, which allows long text to be wrapped onto multiple lines.


def main():

    # This is a dictionary with information of the stones the player can infuse their key parts with
    # like color, name, weight in grams, its element, and information on the material itself
    # This dictionary will be used in many of the things that happen in the code and is referred to alot
    mainDictionary = {
        "1": ["\033[38;5;208m", "Flaming Jade", 37, "Fire",
              "- a dense and tough gem mined from the beneath the Brimstone Valley's renowned Volcano Range. "
              "The crystal resembles a flame in its flickering, translucent orange color, yet it shares the "
              "nature of magma through its unique ability to radiate a constant, searing heat that never cools.",
              "Handle with care, this is a dangerous material"],  # Orange

        "2": ["\033[36m", "Cryo Alloy", 28, "Ice",
              "- A lightweight, pale-blue metal forged by blending rare northern ores with glacial minerals. The alloy "
              "feels slick and unnaturally cool to the touch, and stays that way even in a hot environment.",
              "This material is safe to touch"],  # Cyan

        "3": ["\033[33m", "Thunderous Shale", 33, "Electric",
              "- A dark, layered slate quarried from storm-lashed mountain peaks and laced with glittering veins of natural carbon and pyrite. "
              "The stone hums with static energy, effortlessly conducting raw electrical currents and releasing sharp bursts of thunder when struck.",
              "Handle with care, this is a dangerous material"],  # Yellow

        "4": ["\033[32m", "Photosynthetic Amber", 13, "Nature",
              "- A featherlight, golden-green fossilized resin harvested from the ancient canopies of sun-drenched forests. "
              "The translucent stone drinks in ambient sunlight shifting from warm honey to deep emerald as it converts solar rays into a steady, living current.",
              "This material is safe to touch"],  # Green

        "5": ["\033[34m", "Aqua Prism", 25, "Water",
              "A clear, sea-blue crystal that forms naturally in six-sided columns deep within flooded caverns and aquifers. "
              "The gem bends and splits passing light into shimmering aquatic spectrums while holding pure, condensed moisture locked inside its lattice.",
              "This material is safe to touch"],  # Blue

        "6": ["\033[38;5;213m", "Corrosive Copper", 57, "Poison",
              "A heavy, pitted metal tainted with volatile salts and crusted in an aggressive "
              "blue-green patina. The alloy weeps a caustic brine upon contact with air or moisture",
              "Handle with care, this is a dangerous material"],  # Pink

        "7": ["\033[37m", "Sanctified Silver", 51, "Holy",
              "A remarkably heavy, mirror-bright metal purified through sacred forge-rites and temple blessings. The silver never tarnishes or "
              "dulls, channeling radiant energy with unmatched purity while searing away curses and dark corruption.",
              "This material is safe to touch"],  # White

        "8": ["\033[38;5;93m", "Corpse Iron", 56, "Undead",
              "A cold, pale-gray metal smelted from bog ores and the crushed bone-ash of ancient burial grounds. "
              "The iron rings with a dull, hollow thud when struck, carrying a brittle edge that drains life",
              "Handle with care, this is a dangerous material"]  # Dark Purple
    }

    # This function makes printing out the material options easier.
    # So instead of writing a long and complicated print statement it loops through the dictionary and prints the material
    # with the color that corresponds to that material in the options.
    def manual_print():
        print("Jaimund Deepdelver Huttin's Mystical Geology | Book 4 | Chapter 67: Materials Fit for Elemental Keys")

        # Loops through the values of mainDictionary to access each material's information.
        for material in mainDictionary.values():
            print(f"\n{material[0]}{material[1]}", "\033[0m")

            description = material[4]

            print(textwrap.fill(description, width=100))

            dangerClassification = material[5]

            print(f"Danger Classification: {dangerClassification}")

    def key_forge():
        key_weight = 0

        userInputList = []

        handle = input("Choose a material to infuse into the keys handle: \n"
                       "Pick a number between [1 - 8] \n")

        shaft = input("Choose a material to infuse into the keys shaft: \n"
                      "Pick a number between [1 - 8] \n")

        post = input("Choose a material to infuse into the keys post: \n"
                     "Pick a number between [1 - 8] \n")

        if int(handle) > 8 or int(shaft) > 8 or int(post) > 8:
            error_text = "You put an imaginary ingredient, thus you get an imaginary key. When your ready to make a REAL key use REAL ingredients"
            print(error_text)
            return ""

        elif int(handle) < 1 or int(shaft) < 1 or int(post) < 1:
            error_text = "You put an imaginary ingredient, thus you get an imaginary key. When your ready to make a REAL key use REAL ingredients"
            print(error_text)
            return ""

        else:
            # Draw the key
            print(mainDictionary[handle][0] + "       ______")
            print("      /      \\", mainDictionary[shaft][0] + " ________________________", mainDictionary[post][0] + "__________")
            print(mainDictionary[handle][0] + "     |        |", mainDictionary[shaft][0] + "________________________", mainDictionary[post][0] + "M  M  M  M")
            print(mainDictionary[handle][0] + "      \\______/", mainDictionary[post][0] + "                          V  V  V  V")

            print("\033[0m")  # make text white again

            userInputList.append(handle)
            userInputList.append(shaft)
            userInputList.append(post)

            # Prints key_weight for this function
            key_weight = mainDictionary[handle][2] + mainDictionary[shaft][2] + mainDictionary[post][2]
            print("This key weights ", key_weight, "grams")

            return userInputList

    x = 0

    inputNames = [
        "Handle Material",
        "Shaft Material",
        "Post Material",
        "Weight Classification",
        "Dangerous Material Classification",
        "Shipping Address"
    ]

    while x < 1:

        y = 0
        keyMade = False

        # rightInputs = [correctMaterial1[1-8],correctMaterial2[1-8],correctMaterial3[1-8], weight[0-2],DangerousMaterial[0-1],address

        # List of fantasy towns that customers can live in, inspired towns mixed with popular US city names
        townNames = [
            "New Yorkenfall",  # New York
            "Los Angelthorn",  # Los Angeles
            "Chicagorim",  # Chicago
            "San Franciscairn",  # San Francisco
            "Las Veydras",  # Las Vegas
            "Miamire",  # Miami
            "Philadelphorn",  # Philadelphia
            "Bostonhollow",  # Boston
            "Seattleveil",  # Seattle
            "Denverspire",  # Denver
            "Austenthorn",  # Austin
            "Phoenixkeep",  # Phoenix
            "Portlandrift",  # Portland
            "San Diegohaven",  # San Diego
            "Nashvillerune",  # Nashville
            "Orlandusk",  # Orlando
            "Atlantis Falls",  # Atlanta
            "Detroithollow"  # Detroit
        ]

        # Randomly selects three materials from the dictionary. Repeats are allowed.
        rightMaterials = random.choices(list(mainDictionary.keys()), k=3)

        # Retrieves the weight of each material and adds them together.
        keyWeight = (mainDictionary[rightMaterials[0]][2] +
                     mainDictionary[rightMaterials[1]][2] +
                     mainDictionary[rightMaterials[2]][2])

        # Determines the weight classification based on the combined weight.
        if keyWeight <= 98:
            weightClass = 0  # Lightweight
        elif keyWeight <= 125:
            weightClass = 1  # Mediumweight
        else:
            weightClass = 2  # Heavyweight

        # Checks whether at least one of the three materials is dangerous.
        if (mainDictionary[rightMaterials[0]][5] == "Handle with care, this is a dangerous material" or
                mainDictionary[rightMaterials[1]][5] == "Handle with care, this is a dangerous material" or
                mainDictionary[rightMaterials[2]][5] == "Handle with care, this is a dangerous material"):
            dangerousMaterial = 1
        else:
            dangerousMaterial = 0

        # Randomly generates a street number and chooses a fantasy town.
        streetNumber = random.randint(1, 9999)
        town = random.choice(townNames)

        # Combines the street number and town name to create the customer's address.
        address = str(streetNumber) + " " + town

        # Combines all the randomized customer requirements into one list.
        rightInputs = [
            rightMaterials[0],
            rightMaterials[1],
            rightMaterials[2],
            weightClass,
            dangerousMaterial,
            address
        ]
        print("You are in the workshop, checking your scroll box for any requests from customers. Most of it is spam scrolls, but you find a order.")
        print("You recieved a customer order")
        print("Dear Locksmith I need an elemental key for my Elemental Lock sent to my address:", address)
        print("I need the key to have its parts imbued in this order:",
              mainDictionary[rightMaterials[0]][3],
              mainDictionary[rightMaterials[1]][3],
              mainDictionary[rightMaterials[2]][3])

        while y < 1:

            userChoice = input(
                "Choose action:\n"
                "[ 1 = Make a key | 2 = look at Key Forging Manual | 3 = Send Key to Customer ]\n"
            )

            if userChoice == "1":
                for number, material in mainDictionary.items():
                    print(f"{material[0]}{number} - {material[1]}\033[0m", end=", ")
                print()

                userInputList = key_forge()

                if len(userInputList) == 3:
                    keyMade = True

                print(userInputList)

            elif userChoice == "2":
                manual_print()

            elif userChoice == "3":
                if keyMade == True:
                    print("Before you can send the key you must fill out the shipment details")

                    # KEY WEIGHT CLASSIFICATION CHECK
                    print("\n--- Shipping Label ---")
                    print("Select the key's weight class:")
                    print("[0] Lightweight")
                    print("[1] Mediumweight")
                    print("[2] Heavyweight")

                    userWeight = input("Enter the corresponding number: ")

                    # DANGEROUS KEY CLASSIFICATION CHECK
                    print("\nIs the key made with dangerous materials?")
                    print("[0] No, the key is safe")
                    print("[1] Yes, the key contains dangerous materials")

                    userDanger = input("Enter the corresponding number: ")
                    userDanger = int(userDanger)

                    # Address
                    userAddress = input("Enter the customer's shipping address: ")

                    # Converts the weight input into an integer.
                    userWeight = int(userWeight)

                    # Combines the key materials and shipping information into one list.
                    userFullInputs = userInputList + [userWeight, userDanger, userAddress]

                    # List that stores the parts the player got wrong.
                    wrongAnswers = []

                    # Checks each position in the player's list against the correct answers.
                    for i in range(len(rightInputs)):
                        if userFullInputs[i] != rightInputs[i]:
                            wrongAnswers.append(inputNames[i])

                    # Determines whether the shipment is approved or rejected.
                    if len(wrongAnswers) == 0:
                        print("Shipment approved! Your key has been successfully delivered!")
                        x = x + 10000
                        y = y + 1000

                    else:
                        print("Shipment rejected! You made some mistakes.")

                        # Prints each incorrect answer.
                        print("The following parts were incorrect:")
                        for mistake in wrongAnswers:
                            print("-", mistake)
                        print("The Level is being reset")
                        y = y + 1000

                else:
                    print("Before you can send a key, you have to make a key")

            # TESTING - Displays the correct customer order
            elif userChoice == "67":
                print("\n===== KEY FORGE DEBUG =====")
                print(f"Correct Materials: {rightMaterials}")
                print(f"Correct Shipping Information: {rightInputs}")
                print(f"Correct Key Weight: {keyWeight} grams")
                print(f"Weight Classification: {weightClass}")
                print(f"Dangerous Material Classification: {dangerousMaterial}")
                print(f"Customer Address: {address}")
                print("===========================")

            else:
                print("Please enter a valid choice")


# Runs Chapter 4 only when this file is opened directly
if __name__ == "__main__":
    main()
