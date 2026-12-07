
import textwrap
import random

# Creature Information Dictionary

creatureInfo = {
    "Wolf": [
        "A lean, keen-sensed canine that roams dense woodlands and frostbitten wilds in tightly coordinated packs. "
        "The predator relies on unmatched endurance and pack tactics, wearing down quarry across vast distances before closing in with crushing jaws",
        # Appearance - Healthy
        ["Silver fur", "Black fur", "White fur"],
        # Appearance - Unhealthy
        ["Patchy fur", "Balding patches", "Cloudy eyes"],

        # Movement - Healthy
        ["Moves cautiously", "Moves swiftly", "Moves normally"],
        # Movement - Unhealthy
        ["Limping", "Unsteady movement", "Difficulty standing"],

        # Sound - Healthy
        ["Loud howling", "Quiet growling", "Soft whimpering"],
        # Sound - Unhealthy
        ["Weak howling", "Meowing", "Hoarse whimpering"]
    ],

    "Cat": [
        "A lithe, silent-footed feline found prowling both shadowy alleyways and sunlit windowsills. "
        "The creature moves with fluid grace and razor-sharp reflexes, "
        "   using its keen night vision and retractable claws to stalk prey with effortless precision",
        # Appearance - Healthy
        ["Orange fur", "Black fur", "White fur"],
        # Appearance - Unhealthy
        ["Matted fur", "Balding patches", "Cloudy eyes"],

        # Movement - Healthy
        ["Moves cautiously", "Moves gracefully", "Moves quickly"],
        # Movement - Unhealthy
        ["Stumbling", "Unsteady walking", "Difficulty jumping"],

        # Sound - Healthy
        ["Loud meowing", "Quiet purring", "Occasional hissing"],
        # Sound - Unhealthy
        ["Hoarse meowing", "Quacks", "Labored breathing"]
    ],

    "Dodo": [
        "A plump, flightless bird native to isolated tropical islands, sporting soft gray plumage and a large, hooked beak. The curious creature "
        "waddles calmly across forest floors without fear of predators, relying on its peaceful temperament and sturdy build to forage among fallen fruit.",
        # Appearance - Healthy
        ["Brown feathers", "Gray feathers", "White feathers"],
        # Appearance - Unhealthy
        ["Missing feathers", "Dull plumage", "Cloudy eyes"],

        # Movement - Healthy
        ["Waddles slowly", "Walks steadily", "Moves clumsily"],
        # Movement - Unhealthy
        ["Frequent stumbling", "Difficulty standing", "Dragging a foot"],

        # Sound - Healthy
        ["Loud squawking", "Quiet chirping", "Occasional clicking"],
        # Sound - Unhealthy
        ["Weak squawking", "Hoarse chirping", "Labored breathing"]
    ],

    "Griffin": [
        " A majestic, fiercely territorial beast boasting the powerful body of a lion and the razor-beaked head and wings of an eagle. The "
        "creature rules high mountain crags from above, diving from the clouds with thunderous speed to strike with both talons and claws",
        # Appearance - Healthy
        ["Golden feathers", "Brown feathers", "White feathers"],
        # Appearance - Unhealthy
        ["Damaged feathers", "Dull plumage", "Cloudy eyes"],

        # Movement - Healthy
        ["Flies gracefully", "Soars effortlessly", "Walks confidently"],
        # Movement - Unhealthy
        ["Uneven flight", "Difficulty taking off", "Unsteady landing"],

        # Sound - Healthy
        ["Loud screeching", "Quiet chirping", "Deep roaring"],
        # Sound - Unhealthy
        ["Weak screeching", "Hoarse roaring", "Loud Honks"]
    ],

    "Basilisk": [
        " A venomous, eight-legged reptile lurking within subterranean ruins and petrified groves. The serpent-like terror "
        "leaves a trail of withered stone in its wake, paralyzing prey with a single glance before delivering a fatal, toxin-laced bite.",
        # Appearance - Healthy
        ["Green scales", "Black scales", "Toxin dripping from its mouth"],
        # Appearance - Unhealthy
        ["Cracked scales", "Dull scales", "Furry Skin"],

        # Movement - Healthy
        ["Slithers smoothly", "Moves cautiously", "Moves swiftly"],
        # Movement - Unhealthy
        ["Uncoordinated slithering", "Difficulty crawling", "Unsteady movement"],

        # Sound - Healthy
        ["Loud hissing", "Quiet clicking", "Low growling"],
        # Sound - Unhealthy
        ["Weak hissing", "Hoarse clicking", "Labored barking"]
    ],

    "Wyvern": [
        "A sleek, two-legged dragon sporting leathery wings tipped with hooked claws and a barbed, venomous tail. "
        "The airborne hunter dominates coastal cliffs and craggy peaks, swooping down to snatch prey in its talons while lashing out with its toxic stinger",
        # Appearance - Healthy
        ["Red scales", "Black scales", "Venom Dripping from its tail"],
        # Appearance - Unhealthy
        ["Damaged wing membranes", "Cracked scales", "Cloudy eyes"],

        # Movement - Healthy
        ["Flies swiftly", "Soars steadily", "Moves confidently"],
        # Movement - Unhealthy
        ["Uneven flight", "Difficulty landing", "Unsteady walking"],

        # Sound - Healthy
        ["Loud roaring", "Quiet hissing", "Sharp screeching"],
        # Sound - Unhealthy
        ["Weak roaring", "Hoarse hissing", "Labored Mooing"]
    ],

    "Pegasus": [
        "A radiant, snow-white steed crowned with a pair of sweeping, feathered wings that shimmer in the sunlight."
        " The noble creature soars effortlessly above storm clouds, combining swift aerial agility with boundless grace and loyalty.",
        # Appearance - Healthy
        ["White coat", "Gray coat", "Feathery Wings"],
        # Appearance - Unhealthy
        ["Dull coat", "Patchy mane", "Tattered Wings"],

        # Movement - Healthy
        ["Flies gracefully", "Gallops swiftly", "Walks confidently"],
        # Movement - Unhealthy
        ["Uneven flight", "Difficulty galloping", "Unsteady landing"],

        # Sound - Healthy
        ["Loud neighing", "Quiet whinnying", "Soft snorting"],
        # Sound - Unhealthy
        ["Weak neighing", "Hoarse whinnying", "Labored breathing"]
    ],

    "Chimera": [
        " A ferocious, multi-headed monstrosity combining the savage body of a lion, the horned head of a mountain goat, and a venomous serpent for a tail."
        " The beast overwhelms foes with chaotic, relentless fury, unleashing blistering jets of fire while striking from every angle at once.",
        # Appearance - Healthy
        ["Golden fur", "Curly Horns", "Healthy green scales"],
        # Appearance - Unhealthy
        ["Patchy fur", "Damaged scales", "Cloudy eyes"],

        # Movement - Healthy
        ["Moves confidently", "Walks steadily", "Moves swiftly"],
        # Movement - Unhealthy
        ["Uncoordinated movement", "Difficulty standing", "Unsteady walking"],

        # Sound - Healthy
        ["Loud roaring", "Quiet Bleating", "Unusual hissing"],
        # Sound - Unhealthy
        ["Weak roaring", "Hoarse growling", "Labored breathing"]
    ]
}


# Displays the creature manual
def creatureManual():

    print("\n========== Stheve Irwendels Bestiary ==========| Book 4 | Chapter 69: Gargoyles")
    print(textwrap.fill("A winged, stone-skinned guardian perched silently atop ancient cathedrals, fortress spires, and "
                        "crumbling ruins. By day, the creature remains completely indistinguishable "
                        "from a weathered Gothic statue,only to awaken under the cover of darkness. "
                        "They take the shape of whatever creature the mason chooses. ", width=75, initial_indent="   ", subsequent_indent="   "))
    print("Here are some common creatures gargoyles can be made: ")

    for number, (name, information) in enumerate(creatureInfo.items(), 1):

        print(f"\n{number}. {name}")

        # Retrieves the creature's description from the dictionary
        description = information[0]

        # Wraps the description so it doesn't stretch across the terminal
        print(textwrap.fill(description, width=75, initial_indent="   ", subsequent_indent="   "))

    print("\n=====================================")


# Gargoyle Class
class Gargoyle:
    def __init__(self, number, name, information):
        self.number = number
        self.name = name
        self.description = information[0]

        # Stores the creature's health information
        self.unhealthy = False
        self.abnormalTests = []

        # Stores randomized characteristics
        self.appearance = ""
        self.movement = ""
        self.sound = ""


# Main function
def main():

    x = 0
    while x < 1:
        print("“You are at a pharmacy where a witch needs you to fix her door that leads to the room where all the potions and ingredients are stored.")
        print("The door is composed of numerous gargoyles, each sculpted in the likeness of a different animal  Their bodies intertwine and fit together like puzzle ")
        print("pieces to form a single, unified doorway. Right now they can’t fit together and its your job to fix that. The way the door works is that if there ")
        print("is a defect among the gargoyles, they can’t form the door. The player must examine each gargoyle to see what's wrong with them.")
        y = 0

        # Creates all 8 creature objects
        creatures = []

        for number, (name, information) in enumerate(creatureInfo.items(), 1):
            creature = Gargoyle(number, name, information)
            creatures.append(creature)

        # Randomly selects 4 creatures for the investigation
        selectedCreatures = random.sample(creatures, 4)

        # Randomly determines how many creatures are unhealthy
        unhealthyAmount = random.randint(0, 4)

        # Randomly selects which creatures are unhealthy
        unhealthyCreatures = random.sample(selectedCreatures, unhealthyAmount)

        # Randomly assigns characteristics to each creature
        for creature in selectedCreatures:

            # Determines whether the creature is unhealthy
            if creature in unhealthyCreatures:
                creature.unhealthy = True

                # Randomly determines which tests show abnormal signs
                creature.abnormalTests = random.sample(
                    ["appearance", "movement", "sound"],
                    random.randint(1, 2)
                )

            # Retrieves the creature's information
            information = creatureInfo[creature.name]

            # Randomizes appearance
            if "appearance" in creature.abnormalTests:
                creature.appearance = random.choice(information[2])
            else:
                creature.appearance = random.choice(information[1])

            # Randomizes movement
            if "movement" in creature.abnormalTests:
                creature.movement = random.choice(information[4])
            else:
                creature.movement = random.choice(information[3])

            # Randomizes sound
            if "sound" in creature.abnormalTests:
                creature.sound = random.choice(information[6])
            else:
                creature.sound = random.choice(information[5])

        # Stores the correct answers
        rightInputs = []

        for creature in unhealthyCreatures:
            rightInputs.append(creature.number)

        # Stores the player's answers
        userInputs = []

        while y < 1:

            userChoice = input(
                "Choose action:\n[ 1 = Run tests  | 2 = look at Beastiary | 3 = Talk to Customer  ]\n")

            if userChoice == "67":
                # TESTING - Displays randomized investigation results
                print("\n===== INVESTIGATION DEBUG =====")

                for creature in selectedCreatures:
                    print(f"\n{creature.number}. {creature.name}")
                    print(f"Appearance: {creature.appearance}")
                    print(f"Movement: {creature.movement}")
                    print(f"Sound: {creature.sound}")
                    print(f"Unhealthy: {creature.unhealthy}")
                    print(f"Abnormal Tests: {creature.abnormalTests}")

                print(f"\nCorrect Answers: {rightInputs}")
                print("================================")

            elif userChoice == "1":

                # Player chooses which test to perform
                print("\n===== CREATURE EXAMINATION =====")
                print("1. Appearance Test")
                print("2. Movement Test")
                print("3. Sound Test")

                testChoice = input("\nChoose a test (1-3): ")

                # Appearance Test
                if testChoice == "1":

                    print("\nWhich creature would you like to observe closely?")

                    # Gives the four selected creatures temporary numbers 1-4
                    for number, creature in enumerate(selectedCreatures, 1):
                        print(f"{number}. {creature.name}")

                    creatureChoice = input("\nChoose a creature (1-4): ")

                    # Prints the selected creature's appearance
                    for number, creature in enumerate(selectedCreatures, 1):

                        if number == int(creatureChoice):
                            print(f'\nYou observed the "{creature.name}" creature has: {creature.appearance}')

                # Movement Test
                elif testChoice == "2":
                    print("You let the creatures roam in an open space to see how they move")
                    print("\n===== MOVEMENT TEST RESULTS =====")

                    for creature in selectedCreatures:
                        print(f"{creature.name}: {creature.movement}")

                # Sound Test
                elif testChoice == "3":
                    print("You lined up the creature with the Witch and asked her to make the creatures make noise.")
                    print("\n===== SOUND TEST RESULTS =====")

                    for creature in selectedCreatures:
                        print(f"{creature.name}: {creature.sound}")

                else:
                    print("Invalid choice!")

            elif userChoice == "2":
                creatureManual()

            elif userChoice == "3":

                # The player reports which creatures need tending
                print("\n===== FINAL DIAGNOSIS =====")
                print("Tell the witch which creatures need tending.")

                # Creates a temporary list of the 4 available creatures
                availableCreatures = selectedCreatures.copy()

                # Allows the player to select creatures until finished
                while availableCreatures:

                    print("\nWhich creatures need tending?")

                    # Displays the remaining creatures with temporary numbers
                    for number, creature in enumerate(availableCreatures, 1):
                        print(f"{number}. {creature.name}")

                    print("0. All of them")
                    print("5. Finish selection")

                    userChoice = input("\nEnter your choice: ")

                    # Selects every remaining creature
                    if userChoice == "0":

                        for creature in availableCreatures:
                            userInputs.append(creature.number)

                        availableCreatures.clear()

                    # Finishes selecting creatures
                    elif userChoice == "5":
                        break

                    # Selects one creature
                    elif userChoice.isdigit() and 1 <= int(userChoice) <= len(availableCreatures):

                        # Gets the selected creature using its temporary number
                        chosenCreature = availableCreatures[int(userChoice) - 1]

                        # Stores its permanent number for answer checking
                        userInputs.append(chosenCreature.number)

                        # Removes it so it cannot be selected again
                        availableCreatures.remove(chosenCreature)

                    else:
                        print("Invalid choice! Try again.")

                # Compares the player's answers with the correct answers
                if sorted(userInputs) == sorted(rightInputs):

                    print("\nThe witch nods approvingly!")
                    print("You correctly identified all the creatures needing care.")

                    y = y + 1000
                    x = x + 1000

                else:
                    print("\nThe witch shakes her head.")
                    print("Your diagnosis was incorrect and the witch spent alot of gold on healthcare for a creature that was healthy.")
                    print("The Level will be reset")
                    y = y + 1000

            else:
                print("Invalid choice!")


# Starts the game when this file is run directly
if __name__ == "__main__":
    main()
