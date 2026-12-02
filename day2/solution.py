pattern = "roygbv"
program = "r" + input()

distance = 0
for i in range(len(program)-1):
    waypoint1 = pattern.index(program[i])
    waypoint2 = pattern.index(program[i+1])    
    if waypoint1 < waypoint2:
        distance += waypoint2 - waypoint1
    else:
        distance += 6 - (waypoint1 - waypoint2)
print("Distance Travelled ->", distance)

# --- Part 2 ---

priority = "rvbgyo"
program_sorted = sorted(program, key=lambda c: priority.index(c))
distance = 0
for i in range(len(program_sorted)-1):
    waypoint1 = pattern.index(program_sorted[i])
    waypoint2 = pattern.index(program_sorted[i+1])    
    if waypoint1 < waypoint2:
        distance += waypoint2 - waypoint1
    else:
        distance += 6 - (waypoint1 - waypoint2)
print("Distance Travelled (rearranged) ->", distance)
