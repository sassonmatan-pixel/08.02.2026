'''list1 = [1, 4, 6] -- sorted
list2 = [2, 5, 7] -- sorted
Create list3 that contains all numbers from both lists but keep them sorted'''
list1 = [1, 4, 6]
list2 = [2, 5, 7]
list3 = []
i = 0
j = 0
while i != len(list1) and j != len(list2):
    if list1[i] < list2[j]:
        list3.append(list1[i])
        i = i + 1
    else:
        list3.append(list2[j])
        j = j + 1
if i != len(list1):
    list3.append(list1[i])
else:
    list3.append(list2[j])
print(list3)

