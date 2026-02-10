'''Remove by blacklist

Given:

names = ["danny", "moshe", "suzi", "sharon", "avi"]
blacklist = ["moshe", "avi"]

Remove all blacklisted names from names
'''
names = ["danny", "moshe", "suzi", "sharon", "avi"]
blacklist = ["moshe", "avi"]
for name in blacklist:
    names.remove(name)
print(names)