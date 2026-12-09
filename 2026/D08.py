import math

import Examples.D08 as ex
from get_data import get_input_data

raw_data = get_input_data(8)
# raw_data = ex.P1

seed = raw_data[0].removeprefix("Seed: ")
p_start = int(raw_data[1].removeprefix("Password start: "))
p_length = int(raw_data[2].removeprefix("Password length: "))


def find_loop_count(t: int):
    # Use quadratic equation to get n
    # n^2 + n - 2t = 0
    return math.ceil((-1.0 + math.sqrt(1.0 + 8 * t)) / 2)


def get_password(seed: str, p_start: int, p_length: int):
    # Growth in size follows triangular numbers 1+2+3+4+...+N
    # Final size is seed + Tn where Tn = N(N+1)/2
    grug_loops = find_loop_count(p_start + p_length - len(seed))
    generated_head = list(seed)
    step = 0
    # Loop N will only use characters from N to 2N
    loops = find_loop_count(2 * grug_loops)
    while step < loops:
        step += 1
        # Must reverse after because of step 1 grabbing index 0 and slicing
        generated_head.extend(generated_head[step - 1 : 2 * step - 1][::-1])
    generated_tail = []
    # What loop would start generating the password
    p_step = find_loop_count(p_start - len(seed) - 1) - 1
    while p_step < grug_loops:
        p_step += 1
        generated_tail.extend(generated_head[p_step - 1 : 2 * p_step - 1][::-1])
    generated_grug_length = len(seed) + grug_loops * (grug_loops + 1) // 2
    password = "".join(
        generated_tail[-generated_grug_length + p_start - 1 : -generated_grug_length + p_start + p_length - 1]
    )
    return password


p1 = get_password(seed, p_start, p_length)
print(f"Part 1 Password: {p1}")

p2 = get_password(seed, p_start + 100000000000000, p_length)
print(f"Part 2 Password: {p2}")


### Claude's solution after I solved
from math import isqrt


def char_at(idx, seed):
    n = len(seed)
    while idx >= n:
        j = (isqrt(8 * (idx - n) + 1) - 1) // 2  # steps fully before idx
        idx = 2 * j - (idx - n - j * (j + 1) // 2)  # follow the reversed copy back
    return seed[idx]


def password(start):
    return "".join(char_at(start - 1 + k, seed) for k in range(p_length))


print("P1", password(p_start))
print("P2", password(p_start + 100_000_000_000_000))
