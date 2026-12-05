from instructions import *

with open("./input.txt") as f:
    instruction_str = f.readline().strip()

instructions = create_instructions_list(instruction_str)

dep = 0
res = {0}
for i1 in instructions:
    cur1 = i1.execute(dep)
    res.add(cur1)
    for i2 in instructions:
        cur2 = i2.execute(cur1)
        res.add(cur2)
        for i3 in instructions:
            cur3 = i3.execute(cur2)
            res.add(cur3)
print(sum(res))
