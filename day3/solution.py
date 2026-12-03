import sys

m: list[str] = sys.stdin.read().split()
n: int = 0

for y in range(len(m)):
    for x in range(len(m)):
        if m[y][x] != "#":
            continue
        for i in range(x+1, len(m)):
            if m[y][i] != "#":
                continue
            if y+i-x >= len(m):
                continue
            if m[y+i-x][x] != "#" or m[y+i-x][i] != "#":
                continue
            n += 1      

print("Number of squares ->", n)

# --- Part 2 ---

for y1 in range(len(m)):
    for x1 in range(len(m)):
        if m[y1][x1] != "#":
            continue
        for y2 in range(y1, len(m)):
            for x2 in range(x1+1,len(m)):
                if m[y2][x2] != "#":
                    continue
                # Vector 1 and 2
                v1 = x2-x1
                v2 = y2-y1
                if (v1 == 0 or v2 == 0):
                    continue # We already counted those in part 1
                # Point 3
                y3 = y2+v1
                x3 = x2-v2
                # Point 4
                x4 = x3-v1
                y4 = y3-v2
                if (y3 >= len(m) or y3 < 0 or x3 >= len(m) or x3 < 0) or (y4 >= len(m) or y4 < 0 or x4 >= len(m) or x4 < 0):
                    continue # Out of bounds
                if m[y3][x3] != "#" or m[y4][x4] != "#":
                    continue # (x3, y3) or (x4, y4) is not #
                n += 1

print("Number of squares (including rotations) ->", n)