'''list1 = [1, 2, 3, 4, 5, 2, 2]
list2 = [2, 4]
Count how many items in list1 appear in list2
Print the count'''

list1 = [1, 2, 3, 4, 5, 2, 2]
list2 = [2, 4]
counter = 0
for num in list1:
    if num in list2:
        counter += 1
print(counter)