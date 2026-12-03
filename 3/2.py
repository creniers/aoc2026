len_j = 0
len_i = 0

# On crée la classe pour surcharger les ops
class Coords:
    def __init__(self, i: int, j: int):
        self.i = i
        self.j = j

    def __add__(self, other: Coords) -> Coords:
        return Coords(self.i + other.i, self.j + other.j)

    def __sub__(self, other: Coords) -> Coords:
        return Coords(self.i - other.i, self.j - other.j)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Coords):
            return False
        return self.i == other.i and self.j == other.j

    def turn(self) -> Coords:
        return Coords(self.j, -self.i)

    def valid(self) -> bool:
        return self.i >= 0 and self.i < len_i and self.j >= 0 and self.j < len_j

    def __repr__(self) -> str:
        return f"({self.i}, {self.j})"

    def __hash__(self) -> int:
        return hash((self.i, self.j))



hashes = set()

with open("./input.txt") as f:
    for j, line in enumerate(f):
        len_j = j + 1
        for i, cell in enumerate(line):
            len_i = i
            if cell == "#":
                hashes.add(Coords(i, j))

print(len_i)
print(len_j)

nb_squares = 0
for h1 in hashes:
    for h2 in hashes:
        if h1 == h2:
            continue

        # h1 et h2 sont différents, on essaie de trouver h3 & h4
        a = (h2 - h1).turn()
        h3 = h1 + a
        h4 = h2 + a
        if h3 in hashes and h4 in hashes:
            nb_squares += 1
            # print(f"h1 = {h1}, h2 = {h2}, a = {a}, h3 = {h3}, h4 = {h4}")


print(nb_squares / 4)
