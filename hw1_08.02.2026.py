'''1. Separate even and odd numbers
list1 = [1, 2, 3, 4, 5, 6, 7]
Result:

list_even = [2, 4, 6]
list_odd = [1, 3, 5, 7]'''

list1 = [1, 2, 3, 4, 5, 6, 7]
list_even = []
list_odd = []

for number in list1:
    if number % 2 == 0:
        list_even.append(number)
    else:
        list_odd.append(number)
print(list_even)
print(list_odd)

text = "UPGRADED EXERCISE"
x = text.center(150, "*")
print("\n", x, "\n")



list1 = list(range(1,100 + 1))
list_even = []
list_odd = []

for number in list1:
    if number % 2 == 0:
        list_even.append(number)
    else:
        list_odd.append(number)
print(list_even)
print(list_odd)