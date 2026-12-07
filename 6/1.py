class Connection:
    def __init__(self, c1: int, c2: int):
        self.c1 = c1
        self.c2 = c2

    def contains(self, c) -> bool:
        return self.c1 == c or self.c2 == c


lines = [l.strip() for l in open("./test.txt").readlines()]
numbers = set()
connections = set()
for l in lines:
    dash = l.split("-")
    c1 = int(dash[0])
    numbers.add(c1)
    commas = dash[1].split(",")
    for n in commas:
        c2 = int(n)
        numbers.add(c2)
        connections.add(Connection(c1, c2))

while len(numbers) > 1:
    n_to_remove = set()
    for n in numbers:
        conn = {c for c in connections if c.contains(n)}
        if len(conn) < 4:
            n_to_remove.add(n)
    for n in n_to_remove:
        numbers.remove(n)
        connections = {c for c in connections if not c.contains(n)}

print(numbers.pop())
