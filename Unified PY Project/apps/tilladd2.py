from input_helpers import get_integer, get_decimal
from save import save_output

print("Wellcome to Number Adder till Range (squared) \n")

num = get_integer("Enter the range till you want to add: ")

sum = 0
i = get_integer("Enter from where you want to start: ")
c = get_integer("Enter the increament you want: ", 1)

while(i<=num):

    sum = sum+ (i*i)
    i = i+c

print()
print("Here's your result: ",sum)
save_output(str(sum))

print()
print("Done :)\n")

input("Press enter when youre done...")

