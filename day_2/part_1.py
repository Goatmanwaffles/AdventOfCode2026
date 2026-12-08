

with open("input.txt") as file:
    test_input = ['g', 'o', 'r', 'b', 'b']
    q_input = file.read() #Hopefully its ASCII
    indices = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    prev = 0
    distance = 0
    #for char in test_input:
    for char in q_input:
        curr = indices[char]
        if curr > prev:
            distance += curr - prev
        elif curr <= prev:
            distance += (len(indices)-prev)+curr
        prev = curr

    print(distance)