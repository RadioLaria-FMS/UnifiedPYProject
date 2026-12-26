def get_integer(prompt, minimum=None):
    while True:
        try:
            number = int(input(prompt))
            if minimum is not None and number < minimum:
                print("Please enter a number of at least", minimum)
                continue
            return number
        except ValueError:
            print("Please enter a whole number.")


def get_decimal(prompt, minimum=None):
    while True:
        try:
            number = float(input(prompt))
            if number != number or number == float("inf") or number == float("-inf"):
                print("Please enter a finite number.")
                continue
            if minimum is not None and number < minimum:
                print("Please enter a number of at least", minimum)
                continue
            return number
        except ValueError:
            print("Please enter a valid number.")

