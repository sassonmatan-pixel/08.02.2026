'''1
list1 = [1, 3, 5, 1, 7, 9, 2, 2, 8, 5, 10, 5]
list2 = [1, 2, 5]
Remove all items from list1 that appear in list2
Print list1 at the end
'''
list1 = [1, 3, 5, 1, 7, 9, 2, 2, 8, 5, 10, 5]
list2 = [1, 2, 5]
list3 = []
for num in list1:
    if num in list2:
        continue
    else:
        list3.append(num)
print(list3)