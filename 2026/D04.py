from typing import LiteralString

from Examples import D04 as ex
from get_data import get_input_data

barcodes = get_input_data(4)
# barcodes = ex.P1

total_cost = 0


def get_first_instruction_index(barcode):
    for i, v in enumerate(barcode):
        if v != "?":
            return i
    return 0


def find_barcode_cost(barcode):
    uniques = set(barcode)
    uniques.discard("?")
    if len(uniques) < 2:
        # Only one letter needed
        return 1
    # Leading ? don't matter at all
    start = get_first_instruction_index(barcode)
    subcode = barcode[start:]
    for cost in range(len(uniques), len(subcode) + 1):
        instruction = subcode[:cost]
        instruction_valid = True
        i = 0
        # Move along subcode checking and building instruction
        while i < len(subcode) and instruction_valid:
            check = subcode[i : i + cost]
            if check != instruction[: len(check)]:
                # Check chunk and update instruction
                for j, v in enumerate(check):
                    if instruction[j] != v and v != "?":
                        if instruction[j] != "?":
                            # Genuine clash, instruction needs a higher cost
                            instruction_valid = False
                            break
                        else:
                            # Replace ? in instruction
                            instruction = instruction[:j] + v + instruction[j + 1 :]
            i += cost
        if instruction_valid:
            return cost
    return len(subcode)


for barcode in barcodes:
    total_cost += find_barcode_cost(barcode)

print(f"P1: Total of {total_cost} instructions needed")
# barcodes = ex.P2
big_barcode = "".join(barcodes)
p2_cost = find_barcode_cost(big_barcode)

print(f"P2: Long barcode needs {p2_cost} instructions")


### Claude suggestion after solved
def repeats_every(code, p):
    """Could code be one length-p instruction repeated over and over?"""
    for j in range(p):
        column = code[j::p]  # characters at j, j+p, j+2p, ...
        letters = set(column) - {"?"}
        if len(letters) > 1:  # two different letters in the same position
            return False
    return True


def find_barcode_cost_claude(barcode):
    code = barcode.lstrip("?")
    letters = set(code) - {"?"}
    if len(letters) < 2:
        return 1
    for p in range(len(letters), len(code) + 1):
        if repeats_every(code, p):
            return p
    return len(code)


print(f"P1: Total of {sum(map(find_barcode_cost_claude, barcodes))} instructions needed")
print(f"P2: Long barcode needs {find_barcode_cost_claude(''.join(barcodes))} instructions")
