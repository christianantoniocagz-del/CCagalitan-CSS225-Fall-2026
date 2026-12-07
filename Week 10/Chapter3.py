
# Chapter 3 - Demonic Rune Puzzle
import random


def main():

    # Bones
    # ("⛧⟁⟐⛥⟊⛤⟟⟠⛧⟑⟁⟡⛥⟊⟐⛤⟟⟠⟑⛧⟁⟡⛥⟊⟐⛤")
    # Make game harder with different color symbols and a specific pattern
    # based on magic mirror brand (randomized at start of the program)
    # Side project idea

    # Chap 3 important code prototype
    demonic = list("⛧⟁⟐⛥⟊⛤⟟⟠⟑⟡⟢⟣⟤⟥⟦⟧⟨⟩⟪⟫⟬⟭⟮⟯⟰")

    lock = [[random.choice(demonic) for _ in range(12)] for _ in range(3)]
    # Creates 3 lists containing 12 randomly selected demonic symbols each.

    positions = [0, 0, 0]
    # Tracks the viewing position of each row in the 3x3 display.

    # Generate a random but achievable solution
    solution = []

    for row in lock:
        start = random.randrange(len(row))

        # Selects 3 consecutive symbols from a random starting position.
        winning_row = [
            row[(start + i) % len(row)]
            for i in range(3)
        ]

        # Adds the selected symbols to the solution.
        solution.append(winning_row)

    def display_lock():
        # Loops through each row while keeping track of its index.
        print("___RUNIC LOCK___")
        for row_index, row in enumerate(lock):

            # Prints the opening bracket.
            print("< ", end="")

            # Displays 3 consecutive symbols starting at the current position.
            for i in range(3):
                symbol = row[(positions[row_index] + i) % len(row)]

                # Checks if the symbol is in the correct position.
                if symbol == solution[row_index][i]:
                    print(f"\033[38;5;208m{symbol}\033[0m", end=" ")

                # Checks if the symbol exists in the solution but is misplaced.
                elif symbol in solution[row_index]:
                    print(f"\033[93m{symbol}\033[0m", end=" ")

                else:
                    print(symbol, end=" ")

            # Prints the closing bracket and moves to the next line.
            print(">")

    chap3_completed = False

    while not chap3_completed:

        # Checks whether the 3 currently visible symbols in each row match the solution.
        if [
            [row[(positions[index] + i) % len(row)] for i in range(3)]
            for index, row in enumerate(lock)
        ] == solution:

            display_lock()
            print("The runes ignite! The compartment unlocks!")

            chap3_completed = True
            break

        display_lock()

        userChoice = input(
            "\nChoose a row (1-3)"
        )

        # TESTING - Displays the correct solution
        if userChoice == "67":
            print("\n===== RUNE DEBUG =====")
            print(f"Correct Solution: {solution}")
            print(f"Current Positions: {positions}")
            print("======================")
            continue

        try:
            rowChoice = int(userChoice) - 1

            direction = input("Shift left or right? ").lower()

            if direction == "right":
                positions[rowChoice] = (
                    positions[rowChoice] - 1
                ) % len(lock[rowChoice])

            elif direction == "left":
                positions[rowChoice] = (
                    positions[rowChoice] + 1
                ) % len(lock[rowChoice])

            else:
                print("Invalid direction")

        except (IndexError, ValueError):
            print("Invalid row! Please choose a number from 1-3.")


# Runs Chapter 3 only when this file is opened directly
if __name__ == "__main__":
    main()
