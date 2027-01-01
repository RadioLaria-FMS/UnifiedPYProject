from input_helpers import get_integer, get_decimal
from save import save_output

print("Wellcome to curcle area finder")

r = get_decimal("Please enter the radious [r]: ", 0)

area = 3.141592654*r*r

print("Your curcle area which area ", r,"is",area)
save_output(f"Your curcle area which area {r} is {area}")

print("Done :)\n")

input("Press enter when youre done...")

