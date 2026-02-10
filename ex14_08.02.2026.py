'''14 – Replace letters in all strings
Given:
list1 = ["hello", "world", "python"]
Create list2 where:
all o letters are replaced with 0'''

list1 = ["hello", "world", "python"]
list2 = []
for word in list1:
    word = word.replace("o", "0")
    list2.append(word)
print(list2)
