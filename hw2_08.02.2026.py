'''2. Copy only ALL-uppercase strings
list1 = ["HELLO", "World", "PYTHON", "code", "TEST"]
Result:

["HELLO", "PYTHON", "TEST"]'''

list1 = ["HELLO", "World", "PYTHON", "code", "TEST"]
list_upper = []
for text in list1:
    if text.isupper():
        list_upper.append(text)
print(list_upper)