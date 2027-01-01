from input_helpers import get_integer, get_decimal
from save import save_output

print("Wellcome to word multiplier")

word = str(input("Enter the word(s) you want to multiply: \n"))
i = get_integer("Enter how much time you want to multiply: ", 1)

count = i
output = "\n".join([word] * count)
print(output)
save_output(output)

print()
print("Done:)")

input("Press enter when youre done...")

