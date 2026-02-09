'''
list_numbers: list[int] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
# use the ':' --> each print 1 line of code
# print the numbers from 3-9
# print from start-5
# print from 6-end
# print all even numbers (zuggim)
# print all odd numbers (ei-zugim)
# print all multiple 5 numbers (mahpela 5)
# print in reverse

print(list_numbers[3:10])
print(list_numbers[:6])
print(list_numbers[6:])
print(list_numbers[1::2])
print(list_numbers[::2])
print(list_numbers[::5])
print(list_numbers[::-1])
'''

list1: list[int] = []
while len(list1) < 10:
    grades: str = input("enter a grade: ")
    while not grades.isdigit():
        grades = input("enter a valid grade: ")
    grades: int = int(grades)
    if not (grades > 100 or grades < 0):
        list1.append(grades)
    else:
        print("invalid grade between 0 and 100")

sum = 0
for grade in list1:
    sum += grade
print(f'the sum is:{sum}')
print(f'the avg is:{sum/len(list1)}')
list1.pop(len(list1)-1)
print(list1)

min = None
max = None
for grade in list1:
    if min is None or grade < min:
        min = grade
    if max is None or grade > max:
        max = grade
print(f'the min is:{min}')
list1.remove(min)
print(f'the max is:{max}')
list1.insert(5,max)
list1.append(max)
print(list1)