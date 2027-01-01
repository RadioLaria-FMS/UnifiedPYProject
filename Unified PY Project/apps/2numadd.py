from input_helpers import get_integer, get_decimal
from save import save_output

print("Wellcome to Adder")

a = get_decimal("Enter First Number: ")
b = get_decimal("Input Second Number: ")

sum = a+b

print(a,"plus",b,"=",sum)
save_output(f"{a} plus {b} = {sum}")

print("Done :)\n")

input("Press enter when youre done...")

