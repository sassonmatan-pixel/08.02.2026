'''12 – Split sentence list into words
Given:
sentences = [
    "Hello world",
    "Python is fun",
    "I love coding"
]
Create words list that contains all words
Use split() and loops'''
from os.path import split

sentences = [
    "Hello world",
    "Python is fun",
    "I love coding"
]
new_sentences = []
for sentence in sentences:
    words = sentence.split()
    for word in words:
        new_sentences.append(word)
print(new_sentences)

