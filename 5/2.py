from instructions import *

with open("./input.txt") as f:
    instruction_str = f.readline().strip()

instructions = create_instructions_list(instruction_str)

def execute_set(cur: set[int]) -> set[int]:
    res = cur.copy()
    for nb in cur:
        for inst in instructions:
            res.add(inst.execute(nb))
    return res

cur = {0}
next = set()

while True:
    next = execute_set(cur)
    if next == cur:
        break
    cur = next

print(sum(cur))
