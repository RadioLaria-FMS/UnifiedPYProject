from save import save_output

text = input("Enter text: ")
character = input("Enter a character to count: ")

if len(character) != 1:
    print("Please enter exactly one character.")
else:
    count = text.count(character)
    result = f"{character}: {count}"
    print(result)
    save_output(result)