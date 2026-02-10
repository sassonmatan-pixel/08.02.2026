'''
3
list1 = [1, 2, 3, 4, 5]
list2 = [2, 4]
Create a new list that contains items from list1
that do NOT appear in list2
'''
list1 = [1, 2, 3, 4, 5]
list2 = [2, 4]
new_list = []
for num in list1:
    if not num in list2:
        new_list.append(num)
print(new_list)
