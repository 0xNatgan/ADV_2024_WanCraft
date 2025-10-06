file = open('list_day1.txt', 'r')
list1,list2 = [], []
for line in file.readlines():
    x, y = line.split()
    list1.append(int(x)), list2.append(int(y))

list1.sort()
list2.sort()

dist = 0
for i in range(0, len(list1)):
    dist += abs(list1[i] - list2[i])

print(dist)