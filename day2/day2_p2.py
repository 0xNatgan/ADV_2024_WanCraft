def is_safe(levels):
    direction = None
    for i in range(1, len(levels)):
        diff = levels[i] - levels[i-1]
        if abs(diff) < 1 or abs(diff) > 3:
            return False
        if direction is None:
            direction = 1 if diff > 0 else -1
        elif (diff > 0 and direction == -1) or (diff < 0 and direction == 1) or diff == 0:
            return False
    return True

file = open('list_day2.txt', 'r')
reports = []
for line in file.readlines():
    reports.append([int(x) for x in line.strip().split()])


lvl_safe = 0
for levels in reports:
    if is_safe(levels):
        lvl_safe += 1
    else:
        # Essayer de retirer chaque niveau
        for i in range(len(levels)):
            new_levels = levels[:i] + levels[i+1:]
            if is_safe(new_levels):
                lvl_safe += 1
                break
print(lvl_safe)