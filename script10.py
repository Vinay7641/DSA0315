import re

sentence = "Vinay is running quickly"

words = sentence.split()
tags = []

for word in words:
    tag = "NN"   # default noun

    if re.match(r'.*ing$', word):
        tag = "VBG"
    elif re.match(r'.*ly$', word):
        tag = "RB"
    elif word[0].isupper():
        tag = "NNP"

    tags.append((word, tag))

print(tags)