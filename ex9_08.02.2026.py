'''Given:

list1 = [1, 2, 3, 4, 5, 6, 7]

Create:

list_even → all even numbers

list_odd → all odd numbers
'''
list1 = [1, 2, 3, 4, 5, 6, 7]
list_even = []
list_odd = []
for num in list1:
    if num % 2 == 0:
        list_even.append(num)
    else:
        list_odd.append(num)
print(list_even)
print(list_odd)