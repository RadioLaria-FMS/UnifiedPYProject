from input_helpers import get_integer, get_decimal
from save import save_output

print("Welcome to large number finder [from range]")

count = get_integer("Enter how many numbers you want to input: ", 1)
max_val = get_integer("Enter the first number: ")

for i in range(count - 1):
    num = get_integer("Enter the next number: ")
    if num>max_val:
        max_val = num
print("Largest number entered: ",max_val)
save_output(f"Largest number entered: {max_val}")

print("Done :)\n")

input("Press enter when you're done...")

