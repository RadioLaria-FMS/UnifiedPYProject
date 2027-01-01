from save import save_output

def get_valid_number():
    while True:
        try:
            number = int(input("How many times should the word repeat? "))
            if number > 0:
                return number
            print("Enter a number greater than 0.")
        except ValueError:
            print("Please enter a whole number.")


print("Advanced Word Multiplier")

while True:
    word = input("\nEnter a word or sentence: ").strip()
    if not word:
        print("Please enter some text.")
        continue

    count = get_valid_number()

    print("\nChoose text case")
    print("1. Keep original")
    print("2. Uppercase")
    print("3. Lowercase")
    print("4. Title case")
    case = input("Select (default 1): ").strip()

    if case == "2":
        word = word.upper()
    elif case == "3":
        word = word.lower()
    elif case == "4":
        word = word.title()

    print("\nChoose output layout")
    print("1. New line")
    print("2. Space")
    print("3. Comma")
    print("4. Custom separator")
    layout = input("Select (default 1): ").strip()

    if layout == "2":
        separator = " "
    elif layout == "3":
        separator = ", "
    elif layout == "4":
        separator = input("Enter a separator: ")
    else:
        separator = "\n"

    numbered = input("Add numbers? (y/n): ").strip().lower()

    items = []
    for number in range(1, count + 1):
        if numbered == "y":
            items.append(f"{number}. {word}")
        else:
            items.append(word)

    output = separator.join(items)
    print("\n" + output)
    print(f"Repetitions: {count}")
    print(f"Total characters: {len(output)}")

    again = input("\nMultiply another word? (y/n): ").strip().lower()
    if again != "y":
        break
save_output(output)

input("Press Enter when you're done...")
