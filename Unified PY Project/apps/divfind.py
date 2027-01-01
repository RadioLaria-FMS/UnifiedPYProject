from input_helpers import get_integer, get_decimal
from save import save_output

print("Welcome to the divisible number finder")

start = get_integer("Enter the starting number: ")
end = get_integer("Enter the ending number: ")
divisor = get_integer("Enter the divisor: ", 1)
count = 0

for i in range(start, end + 1):
    if i % divisor == 0:
        count += 1
print(count, "numbers are divisible by", divisor)
save_output(f"{count} numbers are divisible by {divisor}")

print("Done :)\n")

input("Press enter when you're done...")

