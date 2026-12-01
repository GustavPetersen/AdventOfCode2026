solution: dict[int, int] = dict()

while True:
    try:
        x = int(input())
        if solution.get(x):
            solution[x] += 1
        else:
            solution[x] = 1
    except EOFError:
        break

solution = sorted(solution, key=solution.get, reverse=True)
print("------ Most Common: ------")
print("1.",solution[0])
print("2.",solution[1])
print("3.",solution[2])
print("Result:",solution[0]*solution[1]*solution[2])

print("------ Least Common: ------")
print("1.",solution[-1])
print("2.",solution[-2])
print("3.",solution[-3])
print("Result:",solution[-1]*solution[-2]*solution[-3])