

with open("input.txt") as file:
    test_input = ['v', 'r', 'v', 'b', 'v', 'g']
    q_input = file.read() #Hopefully its ASCII
    values = {'r': 0, 'o': 5, 'y': 4, 'g': 3, 'b': 2, 'v': 1}
    indices = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    prev = 0
    distance = 0

    sortlist = sorted(q_input, key = lambda ele: values[ele])

    for char in sortlist:
            curr = indices[char]
            if curr > prev:
                distance += curr - prev
            elif curr <= prev:
                distance += (len(indices)-prev)+curr
            prev = curr

    print(distance)