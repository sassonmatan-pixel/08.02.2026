'''
5
list1 = [1, 2, 3, 4, 5, 6, 7]
list2 = [2, 4]
list3 = [5, 6]
Remove from list1 all items that appear in either list2 or list3
Print list1
'''
list1 = [1, 2, 3, 4, 5, 6, 7]
list2 = [2, 4]
list3 = [5, 6]
for num in list1:
    if num in list2:
        list1.remove(num)
for num in list1:
    if num in list3:
        list1.remove(num)
print(list1)