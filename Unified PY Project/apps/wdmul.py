from input_helpers import get_integer, get_decimal

print("Wellcome to word multiplier")

word = str(input("Enter the word(s) you want to multiply: \n"))
i = get_integer("Enter how much time you want to multiply: ")

for i in range(1,i+1,1):
    print(word)

print()
print("Done:)")

input("Press enter when youre done...")

