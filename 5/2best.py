from collections import deque
from instructions import *

with open("./input.txt") as f:
    instruction_str = f.readline().strip()

instructions = create_instructions_list(instruction_str)

seen = {0}
queue = deque([0])
while queue:
    n = queue.popleft()
    for inst in instructions:
        m = inst.execute(n)
        if m not in seen:
            seen.add(m)
            queue.append(m)
print(sum(seen))
