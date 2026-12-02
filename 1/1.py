from math import prod
d = dict()

with open("./input.txt") as f:
    for line in f:
        id = int(line)
        if id in d:
            d[id] += 1
        else:
            d[id] = 1

sorted = list(d.items())
sorted.sort(key=lambda x: x[1], reverse=True)



print(prod([x[0] for x in sorted[:3]]))
