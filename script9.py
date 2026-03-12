import re

sentence = "Vinay is running quickly to school"

words = sentence.split()

for word in words:
    if re.match(r'.*ing$', word):
        print(word, "-> VBG (Verb)")
    elif re.match(r'.*ly$', word):
        print(word, "-> RB (Adverb)")
    elif re.match(r'.*s$', word):
        print(word, "-> NNS (Plural Noun)")
    elif word[0].isupper():
        print(word, "-> NNP (Proper Noun)")
    else:
        print(word, "-> NN (Noun)")