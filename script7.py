import re

text = "Vinay is learning natural language processing"

words = text.split()

pos_tags = []

for word in words:

    if re.match(r'.*ing$', word):
        pos = "VBG"   # Verb (gerund)

    elif re.match(r'.*ed$', word):
        pos = "VBD"   # Past tense verb

    elif re.match(r'.*ly$', word):
        pos = "RB"    # Adverb

    elif word[0].isupper():
        pos = "NNP"   # Proper noun

    elif re.match(r'.*s$', word):
        pos = "NNS"   # Plural noun

    else:
        pos = "NN"    # Noun (default)

    pos_tags.append((word, pos))

print(pos_tags)