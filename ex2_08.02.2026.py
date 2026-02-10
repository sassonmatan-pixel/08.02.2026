'''
2
list1 = [1, 2, 9, 88, 0]
list2 = [3, 4, -3]
list3 = [5, 6, 55]
Create list4 that contains all values from list1, list2, and list3
Use loops only (no +)
'''

list1 = [1, 2, 9, 88, 0]
list2 = [3, 4, -3]
list3 = [5, 6, 55]
list4 = []
for num in list1:
    list4.append(num)
for num in list2:
    list4.append(num)
for num in list3:
    list4.append(num)
print(list4)