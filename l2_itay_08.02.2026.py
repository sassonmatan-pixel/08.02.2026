something = "abcddcba"
for i in range(len(something) // 2):
    if something[i] != something[len(something) - (i + 1) ]:
        print("not palindrome")
        break
else:
    print("palindrome")
import numbers

list1 = [1, 3, 5, 1, 7, 9, 2, 2, 8, 5, 10, 5]
list2 = [1, 2, 5]

while 1 in list1:
    list1.remove(1)
while 2 in list1:
    list1.remove(2)
while 5 in list1:
    list1.remove(5)
print(list1)
'''
Remove all items from list1 that appear in list2
Print list1 at the end
'''


list1 = [1, 2, 9, 88, 0]
list2 = [3, 4, -3]
list3 = [5, 6, 55]


'''
Create list4 that contains all values from list1, list2, and list3
Use loops only (no +)
'''
list4 = []
while True:
    for i in list1:
        list4.append(i)
    for j in list2:
        list4.append(j)
    for k in list3:
        list4.append(k)
    break
print(list4)

'''
Create a new list that contains items from list1
that do NOT appear in list2
'''
list1 = [1, 2, 3, 4, 5]
list2 = [2, 4]
list3 = list1
for numbers in list3:
    if numbers in list2:
        list3.remove(numbers)
print(list3)

#Create a list with items that appear in both lists
#No duplicates in the result

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 6, 7]
list3 = list1
for numbers in list2:
    if numbers not in list1:
        list3.append(numbers)
print(list3)