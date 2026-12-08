from math import isqrt
with open("./input.txt") as f:
    seed = next(f).strip().split()[1]
    pass_start = int(next(f).strip().split()[2])
    pass_length = int(next(f).strip().split()[2])

pass_start += 100000000000000

wanted_length = pass_length + pass_start
s = len(seed)

def get_char_from_pos(position: int):
    while position >= s: # while not in seed
        q = position - s
        n = (1 + isqrt(1 + 8 * q)) // 2 # step producing the char
        j =  q - n * (n-1) // 2 # pos inside the block
        position = 2 * n - 2 - j
    return seed[position]

print("".join(get_char_from_pos(i - 1) for i in range(pass_start, wanted_length)))
