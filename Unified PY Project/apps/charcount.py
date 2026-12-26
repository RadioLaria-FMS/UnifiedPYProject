char = input("Enter a character: ")
count = {}

for c in char:
    if c in count:
        count[c] += 1
    else:
        count[c] = 1

print(count)