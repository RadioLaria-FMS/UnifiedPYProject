from save import save_output

word = input("Enter a word: ")

word_simple= word.replace(" ", "")
word_simplified = word_simple.lower()
word_inverse = word_simplified[::-1]

if word_simplified == word_inverse:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
save_output("It is a palindrome." if word_simplified == word_inverse else "It is not a palindrome.")
