from save import save_output

def greet(name):
    print("Hello, " + name + "! Welcome to the application.")


name = str(input("What is your name? : "))
greet(name)
save_output(f"Hello, {name}! Welcome to the application.")


input("Press enter when youre done...")