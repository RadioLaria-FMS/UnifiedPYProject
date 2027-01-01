from input_helpers import get_integer, get_decimal
from save import save_output

print("Wellcome to leap year finder\n")

year = get_integer("Enter any year you want: ")

if (year%400==0) or ((year%4==0) and (year%100 !=0)):
    print("Your provided",year,"is a leap year.")

else:
    print("Your provided",year,"is not a leap year.")
save_output(f"Your provided {year} is {'a leap year' if (year % 400 == 0) or ((year % 4 == 0) and (year % 100 != 0)) else 'not a leap year'}.")

print()
print("Done :)")

input("Press enter when youre done...")

