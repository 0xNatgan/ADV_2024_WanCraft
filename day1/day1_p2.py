file = open('list_day1.txt', 'r')
list1,list2 = [], []
for line in file.readlines():
    x, y = line.split()
    list1.append(int(x)), list2.append(int(y))

list1.sort()
list2.sort()
# 2.O(n log n)

list_final = []
prev_index = 0
prev_nb =0
for nb1 in list1:
    if nb1 == prev_nb: # saving complexity on same element in list 1 by adding the same value
        list_final.append(list_final[len(list_final) - 1])
    else:
        if prev_index < len(list2) and nb1 < list2[prev_index]:
            continue
        cpt = 0
        while(prev_index < len(list2) and nb1 > list2[prev_index]):
            prev_index += 1
        while(prev_index < len(list2) and nb1 == list2[prev_index]):
            prev_index += 1
            cpt += 1
        list_final.append(cpt*nb1)
        prev_nb = nb1

print(sum(list_final))


        