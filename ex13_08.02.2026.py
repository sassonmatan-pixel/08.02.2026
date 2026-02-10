'''13
trip spaces and copy non-empty strings
Given:
list1 = ["  hello  ", "   ", "python", "  code ", ""]
Create list2 that contains:
stripped strings
ignore empty strings after strip
hint: use isspace'''
list1 = ["  hello  ", "   ", "python", "  code ", ""]
list2 =[]
for word in list1:
    word = word.strip()
    if word != "":
        list2.append(word)
print(list2)