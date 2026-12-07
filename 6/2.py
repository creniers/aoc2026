from collections import defaultdict
lines = [l.strip() for l in open("./input.txt").readlines()]

type Graph = dict[int, set[int]]

def get_graph(lines: list[str]) -> Graph:
    g = defaultdict(set)
    for l in lines:
        dash = l.split("-")
        c1 = int(dash[0])
        commas = dash[1].split(",")
        for n in commas:
            c2 = int(n)
            g[c2].add(c1)
            g[c1].add(c2)
    return g

def create_map(graph: Graph):
    corner = next(n for n in graph if len(graph[n]) == 2) # on prend un coin au hasard
    neighbour = next(n for n in graph[corner])

    seen = {corner, neighbour}
    row = [corner, neighbour]

    while len(graph[row[-1]]) > 2: # tant qu'on tape pas un corner
        next_node = min(graph[row[-1]] - seen, key=lambda n: len(graph[n]))
        seen.add(next_node)
        row.append(next_node)

    coords = {n: (i, 0) for i, n in enumerate(row)}

    for i in range(1, len(row)): # ça va que c'est un carré
        next_row = []
        for node in row:
            next_node = (graph[node] - seen).pop()
            seen.add(next_node)
            next_row.append(next_node)

        coords |= {n: (j, i) for j, n in enumerate(next_row)}
        row = next_row


    return coords

graph = get_graph(lines)
coords = create_map(graph)
print(len(coords))

# Là c'est la magie noire des maths
import numpy as np
target = np.array([[47, 29, 56], [30, 59, 35], [1, 1, 1]])
actual = np.array(
    [
        [coords[n][0] for n in [1, 2, 3]],
        [coords[n][1] for n in [1, 2, 3]],
        [1, 1, 1],
    ]
)

M = np.round(target @ np.linalg.inv(actual))
ans = M @ np.array([*coords[2026], 1])
print(f"{ans[0]},{ans[1]}")
