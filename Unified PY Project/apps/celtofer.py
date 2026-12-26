from input_helpers import get_integer, get_decimal

print("Welcome to celcius to farenhiet converter")

cel = get_decimal("Please enter the celcius value now: ")

fer = cel * 9/5 + 32

print(cel,"celcious to farenhiet is =",fer)

print("Done :)\n")

input("Press enter when youre done...")

