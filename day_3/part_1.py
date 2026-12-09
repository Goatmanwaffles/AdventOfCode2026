

with open('input.txt', "r") as file:
    data = []
    squares = 0
    lines = file.readlines()
    for line in lines:
        data.append(line.strip())


    for rowIndex, row in enumerate(data):
        for index, char in enumerate(row):
            if char == '#':
                for index2, char in enumerate(row):
                    if char == '#' and index2 > index:
                        distance = index2 - index
                        if rowIndex+distance < len(data):
                            if data[rowIndex+distance][index] == '#' and data[rowIndex+distance][index2] == '#':
                                squares += 1
    print("Squares: ", squares)