'''16– Separate numeric strings and text strings
Given:
list1 = ["123", "hello", "42", "F114", "python", "007", "A14"]
Create:
numbers → numeric strings only
texts → non-numeric strings
mixed -> both
'''
list1 = ["123", "hello", "42", "F114", "python", "007", "A14"]
numbers =[]
texts =[]
mixed =[]
for string in list1:
    if string.isdigit():
        numbers.append(string)
    elif string.isalpha():
        texts.append(string)
    else:
        mixed.append(string)
print(numbers)
print(texts)
print(mixed)