from input_helpers import get_integer, get_decimal
from save import save_output

start_number = get_integer("Enter the starting number: ")
end_number = get_integer("Enter the ending number: ")
start_multiplier = get_integer("Enter the starting multiplier: ")
end_multiplier = get_integer("Enter the ending multiplier: ")

output_lines = []
for n in range(start_number, end_number + 1):
    print("Multiplication Table of", n)
    output_lines.append(f"Multiplication Table of {n}")
    for i in range(start_multiplier, end_multiplier + 1):
        print(n, "x", i, "=", n * i)
        output_lines.append(f"{n} x {i} = {n * i}")

save_output("\n".join(output_lines))

