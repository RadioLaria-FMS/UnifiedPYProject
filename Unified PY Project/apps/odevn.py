from input_helpers import get_integer, get_decimal
from save import save_output

print("Wellcome to odd and even finder")

num = get_integer("Enter a number [intiger] now: ")

if num % 2 == 0 :
    print(num,"is a even number")
else:
    print(num,"is a odd number")
save_output(f"{num} is a {'even' if num % 2 == 0 else 'odd'} number")

print("Done :)\n")

input("Press enter when youre done...")

