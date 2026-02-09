'''5. Reverse only uppercase words
list1 = ["HELLO", "World", "PYTHON", "code"]
Result:

["OLLEH", "World", "NOHTYP", "code"]'''

list1 = ["HELLO", "World", "PYTHON", "code"]
new_list1 = []
for word in list1:
    if word.isupper():
        reversed_word = word[:: -1]
        new_list1.append(reversed_word)
    else:
        new_list1.append(word)
print(new_list1)