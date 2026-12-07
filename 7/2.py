from abc import ABC, abstractmethod
lines = map(str.strip, open("input.txt").readlines())


class Indication(ABC):
    @abstractmethod
    def parse(self) -> Indication:
        pass

locations: dict[str, Indication] = {}

class Location(Indication):
    def __init__(self, x:int, y:int):
        self.x = x
        self.y = y

    def parse(self) -> Indication:
        return self

def is_solved(point: str) -> bool:
    return point in locations and isinstance(locations[point], Location)

class RelativeLocation(Indication):
    def __init__(self, point: str, dx:int, dy:int):
        self.point = point
        self.dx = dx
        self.dy = dy

    def parse(self) -> Indication:
        if is_solved(self.point):
            location: Location = locations[self.point]  # ty: ignore[invalid-assignment]
            return Location(location.x + self.dx, location.y + self.dy)
        else:
            return self

class Between(Indication):
    def __init__(self, pointA: str, pointB: str):
        self.pointA = pointA
        self.pointB = pointB

    def parse(self) -> Indication:
        if is_solved(self.pointA) and is_solved(self.pointB):
            locA: Location = locations[self.pointA]  # ty: ignore[invalid-assignment]
            locB: Location = locations[self.pointB]  # ty: ignore[invalid-assignment]
            return Location((locA.x + locB.x) // 2, (locA.y + locB.y) // 2)
        else:
            return self

for line in lines:
    parts = line.split(" ")
    point = parts[0]
    if parts[2] == "at":
        coords = parts[3]
        locations[point] = Location(*map(int, coords.split(",")))
    elif parts[3] == "from":
        coords = parts[2]
        other_point = parts[4]
        locations[point] = RelativeLocation(other_point, *map(int, coords.split(",")))
    elif parts[2] == "between":
        locations[point] = Between(parts[3], parts[5])
    else:
        raise ValueError(f"Unknown command: {line}")

print(sorted(locations.keys()))

# while not is_solved("SHOVEL"):
#     for point, location in locations.items():
#         locations[point] = location.parse()

# shovel_loc: Location = locations["SHOVEL"]
# print(shovel_loc.x, shovel_loc.y)
