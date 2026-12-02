line = ""
with open("./input.txt") as f:
    line = f.__next__().strip()

d = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

d2 = {
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
    "r": 7,
}

line = "".join(sorted(line, key=d2.get, reverse=True))  # ty: ignore[no-matching-overload]
print(line)

cur = 1
res = 0
for char in line:
    acc = d[char] - cur
    if acc <= 0:
        acc += 6
    res += acc

    cur = d[char]

print(res)
