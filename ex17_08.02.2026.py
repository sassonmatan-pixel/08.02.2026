'''17 – Reverse only uppercase words
Given:
list1 = ["HELLO", "World", "PYTHON", "code"]
Create list2:
if word is uppercase → reverse it
else → copy as is'''
list1 = ["HELLO", "World", "PYTHON", "code"]
list2 = []
for word in list1:
    if word.isupper():
        new_word = word[::-1]
        list2.append(new_word)
    else:
        list2.append(word)
print(list2)
