'''Copy strings that start with capital letter
Given:
list1 = ["Hello", "world", "Python", "java", "Code"]
Copy to list2 only words that start with uppercase
'''
list1 = ["Hello", "world", "Python", "java", "Code"]
list2 = []
for word in list1:
    if word.istitle():
        list2.append(word)
print(list2)