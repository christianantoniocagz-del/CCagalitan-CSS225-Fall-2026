
# Chapter 2 - Elven Bank Security System
import random


def main():

    english = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    elvish = list("ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟᛝᛠ")

    rcList = ["Reboot Thyself", "Reboot These Mystic Roots",
              "Let This System Rebirth Itself Anew"]

    acList = ["Open Sesame", "Access This System of Old",
              "Open The Gates And Lower the Drawbridge"]

    rtList = ["Bridge Words New To Old", "Rearrange Symbols Maketh Sense",
              "Rewrite Language of Old"]

    random.shuffle(elvish)

    # Randomly generates the correct codes
    rCode = rcList[random.randint(0, len(rcList))]
    accessCode = acList[random.randrange(0, len(acList))]
    rTranslatorCode = rtList[random.randrange(0, len(rtList))]

    userManual = (
        f"SYSTEM MANUAL\n"
        f"Reboot Code: {rCode}\n"
        f"Access Systems Code: {accessCode}\n"
        f"Reboot Translator Code: {rTranslatorCode}\n"
    )

    userStatus = ""
    alphabet = dict(zip(english, elvish))

    # Randomly replaces some English letters with Elvish
    def random_elvish(text):
        result = ""

        for letter in text.upper():
            if letter in alphabet and random.random() < 0.3:
                result += alphabet[letter]
            else:
                result += letter

        return result

    # Displays the English to Elvish translation sheet
    def cheatsheet():
        print("Cagliostros Translationary | English to Old Elvish Chapter")
        count = 0

        for english, elvish in alphabet.items():
            print(f"{english} = {elvish}", end="    ")
            count += 1

            if count % 4 == 0:
                print()

        print("\n| Letters and Symbols Page-------------- pg CXXVII")

    # Translates English text into Elvish
    def translate(text):
        result = ""

        for letter in text.upper():
            if letter in alphabet:
                result += alphabet[letter]
            else:
                result += letter

        return result

    chap2_Completed = False

    print("Welcome to Chapter 2")

    # Main Chapter 2 game loop
    while not chap2_Completed:

        userChoice = input(
            "Choose action:\n"
            "[ 1 = try to debug the system | "
            "2 = look at English to Elvish page | "
            "3 = look at system manual ]\n"
        )

        if userChoice == "1":


            userInput = input(random_elvish("What do you wish to do?"))

            # This won't let the user be able to reboot the system if they have not accessed the system

            if userInput == accessCode.lower():
                print(random_elvish("Access Code Accepted USER ACCESS GRANTED"))
                userStatus = "GRANTED"

            elif userStatus == "GRANTED" and userInput == rCode.lower():
                print("CODE ACCEPTED REBOOT INITIATED")
                print("The job is done and the system fixed")
                chap2_Completed = True

            else:
                print(random_elvish("CODE DENIED ACCESS HAS NOT BEEN GRANTED"))



        elif userChoice == "2":
            cheatsheet()

        elif userChoice == "3":
            print(
                "It appears the tablet that contains the manual for the system "
                "is bugged. Rockroaches have eaten patches of the manuals "
                "translation spell"
            )
            print(random_elvish(userManual))

        # TESTING - Displays the correct codes
        elif userChoice == "67":
            print("\n===== SYSTEM DEBUG =====")
            print(f"Access Code: {accessCode}")
            print(f"Reboot Code: {rCode}")
            print(f"Translator Code: {rTranslatorCode}")
            print(f"User Status: {userStatus}")
            print("========================")

        else:
            print("Not a valid choice")


# Runs Chapter 2 only when this file is opened directly
if __name__ == "__main__":
    main()
