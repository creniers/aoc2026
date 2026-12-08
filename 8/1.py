with open("./input.txt") as f:
    seed = next(f).strip().split()[1]
    pass_start = int(next(f).strip().split()[2])
    pass_length = int(next(f).strip().split()[2])

# print(seed, pass_start, pass_length)

wanted_length = pass_length + pass_start
step = 1
password = seed
ptr = 0

while len(password) < wanted_length:
    sli = password[ptr: ptr + step]
    password += sli[::-1]
    ptr += 1
    step += 1

print(password[pass_start - 1: pass_start + pass_length - 1])
