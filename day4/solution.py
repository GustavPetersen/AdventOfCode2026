import sys

barcodes = sys.stdin.read().split()
instructions = 0

for barcode in barcodes:
    l = 1
    while True:
        seen: list[None | str] = [None] * l
        ok = True
        for i, c in enumerate(barcode):
            if c == '?':
                continue
            slot = i % l
            if seen[slot] is None:
                seen[slot] = c 
            elif seen[slot] != c:
                ok = False
                break
        if ok:
            break
        l += 1
    instructions += l

print("Number of instructions ->", instructions)

# --- Part 2 ---

giant_barcode = "".join(barcodes)
instructions = 1
while True:
    seen: list[None | str] = [None] * instructions
    ok = True
    for i, c in enumerate(giant_barcode):
        if c == '?':
            continue
        slot = i % instructions
        if seen[slot] is None:
            seen[slot] = c 
        elif seen[slot] != c:
            ok = False
            break
    if ok:
        break
    instructions += 1

print("Number of instructions (giant barcode) ->", instructions)