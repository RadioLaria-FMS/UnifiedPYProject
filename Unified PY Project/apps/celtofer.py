from input_helpers import get_integer, get_decimal
from save import save_output

print("Welcome to celcius to farenhiet converter")

cel = get_decimal("Please enter the celcius value now: ")

fer = cel * 9/5 + 32

print(cel,"celcious to farenhiet is =",fer)
save_output(f"{cel} celcious to farenhiet is = {fer}")

print("Done :)\n")

input("Press enter when youre done...")

