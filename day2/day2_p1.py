file = open('list_day2.txt', 'r')
reports = []
for line in file.readlines():
    reports.append([int(x) for x in line.strip().split()])


lvl_safe = 0
for levels in reports:
    isSafe = True
    direction = None
    for i in range(1, len(levels)):
        diff = levels[i] - levels[i-1]
        if abs(diff) < 1 or abs(diff) > 3:
            isSafe = False
            break
        if direction is None:
            direction = 1 if diff > 0 else -1
        elif (diff > 0 and direction == -1) or (diff < 0 and direction == 1) or diff == 0:
            isSafe = False
            break
    if isSafe:
        lvl_safe += 1

print(lvl_safe)
