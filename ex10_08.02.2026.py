'''Given:
list1 = ["HELLO", "World", "PYTHON", "code", "TEST"]
Create list2
Copy into list2 only strings that are ALL uppercase'''

list1 = ["HELLO", "World", "PYTHON", "code", "TEST"]
list2 =[]
for name in list1:
    if name.isupper():
        list2.append(name)
print(list2)