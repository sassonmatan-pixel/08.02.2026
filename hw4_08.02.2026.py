'''4. Split sentences into words
sentences = [
    "Hello world",
    "Python is fun",
    "I love coding"
]
Result:

["Hello", "world", "Python", "is", "fun", "I", "love", "coding"]'''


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
