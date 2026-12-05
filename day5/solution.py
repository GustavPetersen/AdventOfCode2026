import sys
from collections import deque

def to_octal(v):
    return int(oct(v)[2:])

def press(value: int, button: str, cap: bool = True) -> int:
    b = button.strip("[]")
    if b.startswith("/"):
        new = value // int(b[1:])
    elif b.startswith("*"):
        new = value * int(b[1:])
    elif "->" in b:
        a, c = b.split("->")
        new = int(str(value).replace(a, c))
    elif b == "bksp":
        s = str(value)[:-1]
        new = int(s) if s else 0
    elif b == "oct":
        new = to_octal(value)
    else: 
        new = int(b) if value == 0 else int(str(value) + b)
    if cap and new > 9999:
        return value  
    return new


buttons = sys.stdin.read().split()
seen = set()
frontier = {0}
for _ in range(3):
    frontier = {press(v, b) for v in frontier for b in buttons}
    seen |= frontier
print(sum(seen))

# --- Part 2 ---

reachable = {0}
q = deque([0])

while q:
    v = q.popleft()
    for b in buttons:
        n = press(v, b)
        if n not in reachable:
            reachable.add(n)
            q.append(n)
print(sum(reachable))