from collections import Counter

with open("./input.txt", "r") as file:
    #Strips /n and converts string to int
    lines = [int(line.strip()) for line in file]

c = Counter(lines).most_common()[-3:]

x, y, z = c
result = x[0] * y[0] * z[0]

print("Result: ", result)
