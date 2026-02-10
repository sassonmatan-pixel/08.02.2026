'''15 – Count strings that end with specific word
Given:
list1 = ["good morning", "morning sun", "happy morning", "good night"]
Count how many strings end with "morning"'''
from itertools import count

counter = 0
list1 = ["good morning", "morning sun", "happy morning", "good night"]
for sentence in list1:
    if sentence.endswith("morning"):
        counter += 1
print(counter)
