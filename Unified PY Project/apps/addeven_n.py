from input_helpers import get_integer, get_decimal
from save import save_output

def check_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

def calulate_sum(n):
    total = 0
    for i in range(1, n + 1, 1):
        if check_even(i) == True:
            total += i
    return total

n = int(input("Enter a number: "))
result = calulate_sum(n)
print("The sum of even numbers from 1 to", n, "is:", result)
save_output(f"The sum of even numbers from 1 to {n} is: {result}")

print("Done :)\n")

input("Press enter when youre done...")