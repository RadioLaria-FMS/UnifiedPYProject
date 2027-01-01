import os
import subprocess
import sys
from pathlib import Path


apps_folder = Path(__file__).resolve().parent / "apps"

commands = {
    "1": "greeting.py",
    "2": "2numadd.py",
    "3": "celtofer.py",
    "4": "curclearea.py",
    "5": "largefrom3.py",
    "6": "odevn.py",
    "7": "tilladd.py",
    "8": "tilladd2.py",
    "9": "tilladdn.py",
    "10": "lepcount.py",                     #Dictionary of commands with their corresponding file names
    "11": "wdmul.py",
    "12": "wdmula.py",
    "13": "primefind.py",
    "14": "largefromrng.py",
    "15": "divfind.py",
    "16": "multable.py",
    "17": "vowel.py",
    "18": "word.py",
    "19": "polindrome.py",
    "20": "addeven_n.py",
    "21": "charcount.py",
    "100": "about.py",
    "121": "test.py",
}


def clear_screen():
    if os.name == "nt":
        os.system("cls")                # Clear the screen for Windows
    else:
        os.system("clear")


def wait_for_enter():
    try:
        input("\nPress Enter to return to the menu...")
    except KeyboardInterrupt:
        print("\nWait interrupted. Returning to the menu.")        # Handle interruptions
    except EOFError:
        print("\nInput closed.")
        raise SystemExit(0)

while True:
    clear_screen()
    print("==========================")
    print("        PYTERMINAL ")
    print("==========================")
    print("Available commands:\n")
    print("1. Greeting")
    print("2. Add 2 numbers")
    print("3. Celsius to Fahrenheit")
    print("4. Circle area finder")
    print("5. Find largest of three numbers")
    print("6. Odd and even finder")
    print("7. Number addition till your range")
    print("8. Number addition till your range squared")
    print("9. Number addition till your range powered")            # Modules to display the menu 
    print("10. Leap year finder")
    print("11. Word multiplier")
    print("12. Word multiplier advanced")
    print("13. Prime number finder")
    print("14. Find largest number from your range")
    print("15. Find divisible numbers from your range")
    print("16. Number multiplier till your range")
    print("17. Count vowels in a word")
    print("18. Count words in a sentence")
    print("19. Palindrome checker for a word")
    print("20. Sum of even numbers till your range")
    print("21. Count a character in text")
    print("100. About this all")
    print("121. Test pygame app")
    print("171. Exit")

    try:
        choice = input("\nSelect operation: ").strip()         # Get user input for the operation choice
    except (KeyboardInterrupt, EOFError):
        print("\nClosing PYTERMINAL...")
        break
    print()

    if choice == "171":
        print("Shutting down... See you next time!")           #special choice
        break

    if choice in commands:
        file_path = apps_folder / commands[choice]

        if file_path.is_file():
            clear_screen()
            try:
                result = subprocess.run([sys.executable, str(file_path)])         # Run the selected app 
                if result.returncode != 0:
                    print("The app ended with an error.")
                    wait_for_enter()
            except OSError as error:
                print("Could not start the app:", error)
                wait_for_enter()
            except KeyboardInterrupt:
                print("\nApp interrupted.")
                wait_for_enter()
            else:
             
                if result.returncode == 0 and choice in ("16", "17", "18", "19", "100"):
                    wait_for_enter()
        else:
            print("File not found:", file_path)
            wait_for_enter()
    else:
        print("Invalid option. Please try again.\n")
        wait_for_enter()

print("Execution end...")
