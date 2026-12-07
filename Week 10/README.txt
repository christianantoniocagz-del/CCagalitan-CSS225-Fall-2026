# Fantasy Locksmith Game – README

## 1. Where the Code Is Hosted

The project is currently stored locally on my computer in a PyCharm project folder called **WelcomeScreen**. The game is written in separate Python files for each chapter. It can be uploaded to GitHub or another code hosting platform in the future, but it is currently maintained as a local project.

## 2. External Services

This game does not require any external services, databases, or online accounts to run. Everything is handled locally through Python. The game does not require an internet connection.

## 3. Languages and Technologies

The main programming language used for this project is **Python**.

Some of the Python features and modules used include:

- `random` – Used to randomize combinations, materials, creatures, and other game events.
- `textwrap` – Used to format and organize text displayed in the game.
- Lists and dictionaries – Used to store game information, choices, and answers.
- Functions – Used to organize the code and keep different parts of the game separate.
- Classes – Used for organizing creature information and behavior.
- Loops and conditional statements – Used to control gameplay and check player answers.

The project was developed using PyCharm.

## 4. System Requirements and Supported Applications

To run the game, the computer needs:

- Python 3 installed.
- PyCharm or another Python-compatible editor.
- A terminal or console that can run Python programs.
- A Windows, macOS, or Linux computer.

No special hardware is required. A basic computer that supports Python should be able to run the game.

## 5. Coding and Naming Conventions

The project uses simple and organized Python coding practices to make the code easier to read and maintain.

Some conventions used include:

- Variable names generally use camelCase, such as `userInputList` and `mainDictionary`.
- Function names use lowercase words with underscores, such as `manual_print()`.
- Class names use PascalCase, such as `Gargoyle`.
- Dictionaries and lists are used to organize information.
- Comments are included to explain important sections of code.
- Each chapter has its own main function to keep the chapters separate.
- The `if __name__ == "__main__":` statement is used to prevent a chapter from automatically running when imported into another file.

The goal is to keep the code organized and make it easier to understand when changes need to be made.

## 6. How to Run, Build, and Deploy the Program

This project does not need to be compiled because Python runs the code directly.

To run the game:

1. Make sure Python 3 is installed.
2. Open the project folder in PyCharm.
3. Make sure all chapter files are in the correct folder.
4. Open the main program file.
5. Run the program.

There is no separate build process or deployment server required. The project can be shared by providing the Python files and making sure the person running it has Python installed.

If an error occurs, check that:
- All chapter files are present.
- Imported modules have the correct file names.
- Function names match where they are being called.
- Indentation is correct.
- Player input is being checked against the correct answers.

## 7. Overview of the Architecture

The game is divided into five separate chapters. Each chapter has its own gameplay mechanics and is designed to work independently.

The main program acts as the starting point and allows the player to access the different chapters through a menu.

The five chapters include:

- **Chapter 1 – Lock Game:** The player attempts to unlock a randomized combination lock using different physical or magical actions.
- **Chapter 2 – Elven Bank Security System:** The player solves an Elvish rune and security code puzzle to gain access to the bank.
- **Chapter 3 – Demonic Rune Puzzle:** The player shifts symbols in a rune grid to solve a magical puzzle.
- **Chapter 4 – Elemental Key Forging:** The player creates keys using different materials, checks their weight and danger classifications, and completes a shipping order.
- **Chapter 5 – Creature Clinic:** The player examines fantasy and real-world creatures by checking their appearance, movement, and sounds to determine which ones need medical attention.

Each chapter uses its own functions, variables, lists, and dictionaries to handle its gameplay.

Keeping the chapters separate makes it easier to fix errors or update one chapter without having to rewrite the entire game.

## 8. How to Start the Program (Start the Game)

To start the game, open the main project folder in PyCharm and run the main Python file (LockGame.py).

Once the program starts, the main menu will appear. The player can select a chapter and begin playing.

Each chapter has its own gameplay and completion requirements. After completing a chapter, the player can return to the main menu and continue with another chapter.

If the game does not start, check that Python is installed, the main file is in the correct location, and all chapter files are available for importing.

