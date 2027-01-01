from input_helpers import get_integer, get_decimal
from save import save_output

print("Welcome to prime number finder")

n = get_integer("Enter the number you want to check: ")

if n <= 1:
    print("Your provided", n, "is not a prime number")
    result = f"Your provided {n} is not a prime number"
else:
    is_prime = True
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break  
            
    if is_prime:
        print("Your provided", n, "is a prime number")
        result = f"Your provided {n} is a prime number"
    else:
        print("Your provided", n, "is not a prime number")
        result = f"Your provided {n} is not a prime number"

print()
print("Done:)")    
save_output(result)

input("Press enter when you're done...")

