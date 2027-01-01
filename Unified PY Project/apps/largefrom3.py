from input_helpers import get_integer, get_decimal
from save import save_output

print("Welcome to large number finder [from 3]")

a = get_decimal("Please enter the first number now: ")
b = get_decimal("Please enter the second number now: ")
c = get_decimal("Please enter the third number now: ")

maximum = a

if b > maximum:
    maximum = b

if c > maximum:
    maximum = c

print("The largest number from", a, ",", b, "and", c, "is", maximum)
save_output(f"The largest number from {a}, {b} and {c} is {maximum}")

print("Done :)\n")

input("Press enter when you're done...")

