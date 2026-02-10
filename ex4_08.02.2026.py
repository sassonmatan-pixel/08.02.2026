'''
4
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 6, 7]
Create a list with items that appear in both lists
No duplicates in the result
'''

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 6, 7]
list3 = []
for num in list1:
    if num in list2:
        list3.append(num)
print(list3)