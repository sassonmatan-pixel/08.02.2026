''' Copy strings that start with a capital letter
list1 = ["Hello", "world", "Python", "java", "Code"]
Result:

["Hello", "Python", "Code"]'''

list1: list = ["Hello", "world", "Python", "java", "Code"]
list_capital: list = []
for word in list1:
    if word.istitle():
        list_capital.append(word.title())
print(list_capital)