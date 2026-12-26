from input_helpers import get_integer, get_decimal

print("Wellcome to odd and even finder")

num = get_integer("Enter a number [intiger] now: ")

if num % 2 == 0 :
    print(num,"is a even number")
else:
    print(num,"is a odd number")

print("Done :)\n")

input("Press enter when youre done...")

